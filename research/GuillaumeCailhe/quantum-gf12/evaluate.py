"""Official kickmix primitive acceptance, tiny integration, two gate iterations."""
from pathlib import Path
import sys,json,random,time,hashlib
from bootstrap import limit_cpu
CPU_LIMIT=limit_cpu()
BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE/'official-wheel'))
import kickmix as km
R11=BASE/'reference'
P=0x1053

def mul(a,b):
    z=0
    for _ in range(12):
        if b&1:z^=a
        b>>=1;a<<=1
        if a&4096:a^=P
    return z

def matrix(gates,n=36):
    rows=[1<<i for i in range(n)]
    for op,a,b in gates:
        assert op=='CX' and a!=b
        rows[b]^=rows[a]
    return rows

def synth(rows,order):
    n=len(rows)
    a=[sum(((rows[order[i]]>>order[j])&1)<<j for j in range(n)) for i in range(n)]
    gates=[]
    for c in range(n):
        if not a[c]>>c&1:
            p=next(r for r in range(c+1,n) if a[r]>>c&1)
            for x,y in ((p,c),(c,p),(p,c)):
                a[y]^=a[x];gates.append(('CX',order[x],order[y]))
        for r in range(n):
            if r!=c and a[r]>>c&1:
                a[r]^=a[c];gates.append(('CX',order[c],order[r]))
    assert a==[1<<i for i in range(n)]
    return list(reversed(gates))

def optimize(gates):
    out=[];block=[];evidence=[]
    def flush():
        nonlocal block
        if not block:return
        target=matrix(block)
        choices=[block]
        for order in (list(range(36)),list(reversed(range(36))),
                      list(range(0,36,2))+list(range(1,36,2))):
            choices.append(synth(target,order))
        best=min(choices,key=len)
        assert matrix(best)==target
        evidence.append({'before':len(block),'after':len(best),'matrix_equal':True})
        out.extend(best);block=[]
    for g in gates:
        if g[0]=='CX':block.append(g)
        else:flush();out.append(g)
    flush()
    return out,evidence

def emit(b,gates,regs):
    wires=sum((list(x) for x in regs),[])
    for g in gates:
        if g[0]=='CX':b.cx(wires[g[1]],wires[g[2]])
        else:b.ccx(wires[g[1]],wires[g[2]],wires[g[3]])

def build(gates=None,controlled=False,cleanup=False):
    b=km.CircuitBuilder()
    a=b.create_quantum_register(12,name='a');d=b.create_quantum_register(12,name='b')
    c=b.create_quantum_register(12,name='c')
    field=km.GF2Field(12,modulus=P)
    flag=b.create_quantum_register(1,name='flag') if controlled else None
    if gates is None:b.ixor_gf2_mul(a,d,target=c,field=field,control=flag[0] if controlled else True)
    elif controlled:
        temp=b.create_quantum_register(12,name='temp')
        b.reset(temp)
        emit(b,gates,[a,d,temp])
        b.gf2_iadd(temp,target=c,field=field,control=flag[0])
        b.del_gf2_mul(a,d,target=temp,field=field)
    else:emit(b,gates,[a,d,c])
    if cleanup:b.del_gf2_mul(a,d,target=c,field=field)
    return b.finish_circuit()

def stat(c):
    s=c.operation_statistics()
    return {'qubits':c.num_qubits,'bits':c.num_bits,'instructions':s.num_instructions,
            'toffoli_like':s.num_toffoli_like,'non_clifford':s.num_non_clifford,
            'counts':{str(k):v for k,v in s.items()}}

def check(c,cases,controlled=False,cleanup=False):
    sim=km.Simulator(batch_size=len(cases),seed=123,debug_print=False)
    sim.use_same_registers_as(c)
    for i,(a,b,z,f) in enumerate(cases):
        sim.write_within_shot('a',i,a);sim.write_within_shot('b',i,b)
        sim.write_within_shot('c',i,0 if cleanup else z)
        if controlled:sim.write_within_shot('flag',i,f)
    start=time.perf_counter();sim.do(c);elapsed=time.perf_counter()-start
    for i,(a,b,z,f) in enumerate(cases):
        assert sim.read_within_shot('a',i,out=int)==a
        assert sim.read_within_shot('b',i,out=int)==b
        expect=0 if cleanup else z^(mul(a,b) if not controlled or f else 0)
        assert sim.read_within_shot('c',i,out=int)==expect,(i,a,b,z,expect)
        if controlled:
            assert sim.read_within_shot('flag',i,out=int)==f
            if 'temp' in c.register_data:assert sim.read_within_shot('temp',i,out=int)==0
    assert sim.read_phase_flipped_across_shots(out=int)==0
    # Exact phase is also checked rather than only its nearest sign.
    assert all(sim.read_shot_phase(i)==0 for i in range(len(cases)))
    return {'cases':len(cases),'failures':0,'phase_exact_zero':True,
            'input_restoration':True,'simulation_seconds':elapsed}

if __name__=='__main__':
    gates=json.loads((R11/'circuit12.json').read_text())['gates']
    gates=[tuple(g) for g in gates]
    optimized,blocks=optimize(gates)
    rng=random.Random(20261212)
    cases=[(1<<i,1<<j,rng.randrange(4096),(i+j)&1) for i in range(12) for j in range(12)]
    cases += [(rng.randrange(4096),rng.randrange(4096),rng.randrange(4096),rng.randrange(2)) for _ in range(1024)]
    cases += [(a,b,z,f) for a in (0,1,4095) for b in (0,1,4095) for z in (0,1,4095) for f in (0,1)]
    circuits={'official_baseline':build(),'candidate_v1':build(gates),
              'candidate_v2_cx_synth':build(optimized),'official_controlled':build(controlled=True),
              'candidate_controlled':build(optimized,controlled=True),
              'candidate_then_official_uncompute':build(optimized,cleanup=True)}
    result={'package_distribution_version':'1.0.0','runtime___version__':km.__version__,'cpu_limit':CPU_LIMIT,
            'field':{'degree':12,'modulus':P},'cx_block_proofs':blocks,'variants':{}}
    for name,c in circuits.items():
        # Official serialization/parser acceptance, including KMB round trip.
        c.to_file(BASE/(name+'.kmx'),format='kmx')
        c.to_file(BASE/(name+'.kmb'),format='kmb')
        assert km.Circuit.from_file(BASE/(name+'.kmx'))==c
        assert km.Circuit.from_file(BASE/(name+'.kmb'))==c
        checks=check(c,cases,controlled='controlled' in name,cleanup='uncompute' in name)
        result['variants'][name]={'statistics':stat(c),'kmx_and_kmb_roundtrip':True,'checks':checks}
    # Parse the independently exported cycle11 KMX too, not just builder output.
    old=km.Circuit.from_file(R11/'circuit12.kmx')
    result['cycle11_export']={'statistics':stat(old),'checks':check(old,cases)}
    (BASE/'measurements.json').write_text(json.dumps(result,indent=2)+'\n')
    (BASE/'optimized-gates.json').write_text(json.dumps(optimized)+'\n')
    for name,v in result['variants'].items():print(name,json.dumps(v))
    print('cycle11_export',json.dumps(result['cycle11_export']))
