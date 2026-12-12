"""Small official-runtime adapter integration; no benchmark data required."""
from evaluate import km,BASE,mul,stat,limit_cpu
from gf12_adapter import ixor_gf12_mul
import json,random
limit_cpu()
if __name__=='__main__':
    rng=random.Random(813)
    results={}
    for mode in ('true','false','classical','quantum','uncompute'):
        b=km.CircuitBuilder()
        a=b.create_quantum_register(12,name='a')
        d=b.create_quantum_register(12,name='b')
        c=b.create_quantum_register(12,name='c')
        if mode=='quantum':flag=b.create_quantum_register(1,name='flag')[0]
        elif mode=='classical':flag=b.create_classical_register(1,name='flag')[0]
        else:flag=mode!='false'
        ixor_gf12_mul(b,a,d,target=c,field=km.GF2Field(12,modulus=0x1053),control=flag)
        if mode=='uncompute':b.del_gf2_mul(a,d,target=c,field=km.GF2Field(12,modulus=0x1053))
        circuit=b.finish_circuit()
        sim=km.Simulator(batch_size=512,seed=414,debug_print=False)
        sim.use_same_registers_as(circuit)
        cases=[(rng.randrange(4096),rng.randrange(4096),rng.randrange(4096),i%2) for i in range(512)]
        for i,(x,y,z,f) in enumerate(cases):
            sim.write_within_shot('a',i,x);sim.write_within_shot('b',i,y)
            sim.write_within_shot('c',i,0 if mode=='uncompute' else z)
            if mode in ('classical','quantum'):sim.write_within_shot('flag',i,f)
        sim.do(circuit)
        for i,(x,y,z,f) in enumerate(cases):
            assert sim.read_within_shot('a',i,out=int)==x
            assert sim.read_within_shot('b',i,out=int)==y
            active=mode!='false' and (mode not in ('classical','quantum') or f)
            expected=0 if mode=='uncompute' else z^(mul(x,y) if active else 0)
            assert sim.read_within_shot('c',i,out=int)==expected
            if mode in ('classical','quantum'):assert sim.read_within_shot('flag',i,out=int)==f
            assert sim.read_shot_phase(i)==0
            # All wires above the public inputs/control are scratch and must be clean.
            for q in range(37 if mode=='quantum' else 36,circuit.num_qubits):
                assert not sim.read_within_shot(km.q(q),i,out=int)
        results[mode]={'cases':512,'failures':0,'exact_phase_zero':True,'statistics':stat(circuit)}
    b=km.CircuitBuilder();a=b.create_quantum_register(9,name='a');d=b.create_quantum_register(9,name='b');c=b.create_quantum_register(9,name='c')
    ixor_gf12_mul(b,a,d,target=c,field=km.GF2Field(9,modulus=0x211))
    assert b.finish_circuit().operation_statistics().num_toffoli_like==43
    results['other_field_fallback']={'degree':9,'toffoli_like':43,'official_generator':True}
    (BASE/'adapter-checks.json').write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results))
