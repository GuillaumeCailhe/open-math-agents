"""Exact GF(2^12) multiply-accumulate using seven GF(8) evaluations.

Depends only on sibling gf512_tensor.py (own standard-library arithmetic).
Exhaustive bit-sliced circuit test covers every pair of 12-bit operands.
"""
from gf512_tensor import f, sx, power, inverse_matrix, pmul
from pathlib import Path
from collections import Counter
import json, time

HERE=Path(__file__).resolve().parent
P=0x1053  # x^12+x^6+x^4+x+1, paper's DQI polynomial basis.

def rem(poly,den):
    poly=poly[:]
    for k in range(len(poly)-1,len(den)-2,-1):
        v=poly[k]
        for j,d in enumerate(den): poly[k-len(den)+1+j] ^= f(v,d)
    return poly[:len(den)-1]

def build():
    # Exhaust all degree-one and monic degree-two divisors of each quartic.
    # A reducible degree-four polynomial has a factor of degree at most two.
    divisors=[[v,1] for v in range(8)]+[[u,v,1] for u in range(8) for v in range(8)]
    coeff=next([u,v,w,z] for u in range(1,8) for v in range(8)
               for w in range(8) for z in range(8)
               if all(any(rem([u,v,w,z,1],d)) for d in divisors))
    def reduce_poly(z):
        z=z[:]
        for k in range(len(z)-1,3,-1):
            for j,c in enumerate(coeff): z[k-4+j] ^= f(z[k],c)
        return sum(z[i]<<(3*i) for i in range(4))
    def tower_mul(a,b):
        aa=[(a>>(3*i))&7 for i in range(4)]
        bb=[(b>>(3*i))&7 for i in range(4)]
        return reduce_poly([sx(f(aa[i],bb[k-i]) for i in range(4) if 0<=k-i<4) for k in range(7)])
    def peval(a):
        return sx(power(a,i,tower_mul) for i in range(13) if P>>i&1)
    theta=next(a for a in range(2,4096) if peval(a)==0)
    cols=[power(theta,i,tower_mul) for i in range(12)]
    forward=[sx(cols[i] for i in range(12) if a>>i&1) for a in range(4096)]
    assert len(set(forward))==4096
    backward={v:k for k,v in enumerate(forward)}
    points=list(range(7))
    inv=inverse_matrix([[power(x,k,f) for k in range(7)] for x in points])
    def evaluate(a,x):
        a=forward[a]
        return sx(f((a>>(3*i))&7,power(x,i,f)) for i in range(4))
    def output_at(j,value):
        return backward[reduce_poly([f(row[j],value) for row in inv])]
    small=[]
    for i in range(3):
        small.append((1<<i,power(2,2*i,f)^sx(power(2,i+j,f) for j in range(3) if j!=i)))
    for i in range(3):
        for j in range(i+1,3): small.append(((1<<i)|(1<<j),power(2,i+j,f)))
    terms={}
    for j,x in enumerate(points):
        for mask,weight in small:
            lin=sum(((evaluate(1<<i,x)&mask).bit_count()&1)<<i for i in range(12))
            terms[lin]=terms.get(lin,0)^output_at(j,weight)
    terms=[(a,a,w) for a,w in terms.items() if w]
    gates=[]
    for left,right,out in terms:
        p=(left&-left).bit_length()-1
        q=(right&-right).bit_length()-1+12
        r=(out&-out).bit_length()-1+24
        before=[]
        for i in range(12):
            if left>>i&1 and i!=p: before.append(('CX',i,p))
            if right>>i&1 and i+12!=q: before.append(('CX',i+12,q))
            if out>>i&1 and i+24!=r: before.append(('CX',r,i+24))
        gates.extend(before)
        gates.append(('CCX',p,q,r))
        gates.extend(reversed(before))
    return terms,gates,{'modulus':P,'tower_coefficients':coeff,'theta':theta,'basis_columns':cols,'evaluation_points':points}

def verify(terms,gates):
    # Multiplication and candidate tensor are bilinear: 144 basis pairs
    # already certify all pairs, independently of the packed circuit test.
    for i in range(12):
        for j in range(12):
            actual=sx(w for l,r,w in terms if l>>i&1 and r>>j&1)
            assert actual==pmul(1<<i,1<<j,P),(i,j)
    # Lane k=a*4096+b. Exact simulation of ALL 16,777,216 (a,b).
    lanes=1<<24
    full=(1<<lanes)-1
    def variable(i):
        run=1<<i
        pattern=((1<<run)-1)<<run
        # Repeat block without an O(lanes)-iteration Python loop.
        width=run*2
        while width<lanes:
            pattern |= pattern<<width
            width*=2
        return pattern
    aa=[variable(i+12) for i in range(12)]
    bb=[variable(i) for i in range(12)]
    product=[0]*23
    for i in range(12):
        for j in range(12): product[i+j] ^= aa[i]&bb[j]
    for k in range(22,11,-1):
        for i in range(12):
            if P>>i&1: product[k-12+i] ^= product[k]
    expected=product[:12]
    for initial in (0,4095):
        inputs=aa+bb
        wires=inputs+[full if initial>>i&1 else 0 for i in range(12)]
        for gate in gates:
            if gate[0]=='CX': wires[gate[2]] ^= wires[gate[1]]
            else: wires[gate[3]] ^= wires[gate[1]]&wires[gate[2]]
        assert wires[:24]==inputs
        assert all(wires[i+24]==(expected[i]^(full if initial>>i&1 else 0)) for i in range(12))
    return {'independent_bilinear_basis_pairs':144,'packed_operand_pairs':lanes,
            'packed_circuit_trajectories':2*lanes,'accumulator_initials':[0,4095],
            'failures':0,'input_restoration':True,
            'arbitrary_accumulator':'exact termwise conjugation proof',
            'quantum_phases':'X/CX/CCX only, exact phase-free permutation'}

if __name__=='__main__':
    t=time.perf_counter()
    terms,gates,meta=build()
    checks=verify(terms,gates)
    result={**meta,'register_qubits':36,'scratch_qubits':0,
            'gates':dict(Counter(g[0] for g in gates)),
            'generic_library_karatsuba_ccx':63,'paper_reported_gf12_multiplier_ccx':51,
            'checks':checks,'seconds':time.perf_counter()-t,
            'official_verifier_run':False,'competition_eligibility':'unverified',
            'full_benchmark_improvement':'not measured'}
    for name,data in [('tensor12',{'metadata':meta,'terms':terms}),
                      ('circuit12',{'qubits':36,'gates':gates}),('checks12',result)]:
        (HERE/(name+'.json')).write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(result))
