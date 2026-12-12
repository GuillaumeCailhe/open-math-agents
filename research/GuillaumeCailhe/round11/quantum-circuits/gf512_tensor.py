"""Standalone exact, ancilla-free GF(512) multiply-accumulate candidate.

No competition submission or official verifier acceptance is implied.
Python standard library only. Registers are little endian and disjoint.
"""
import json
from pathlib import Path
from collections import Counter
from functools import reduce
from operator import xor
import time

HERE = Path(__file__).resolve().parent
P = 0x211  # x^9 + x^4 + 1; checked below, not assumed to be task modulus.

def pmul(a, b, p=P):
    z = 0
    n = p.bit_length()-1
    while b:
        if b & 1: z ^= a
        b >>= 1
        a <<= 1
        if a >> n: a ^= p
    return z

def power(a, n, mul):
    r = 1
    while n:
        if n & 1: r = mul(r, a)
        a = mul(a, a)
        n >>= 1
    return r

def f(a, b): return pmul(a, b, 0b1011)
def sx(values): return reduce(xor, values, 0)

def inverse_matrix(mat):
    n = len(mat)
    a = [row[:] + [int(i == j) for j in range(n)] for i,row in enumerate(mat)]
    for c in range(n):
        pivot = next(i for i in range(c,n) if a[i][c])
        a[c], a[pivot] = a[pivot], a[c]
        scale = power(a[c][c],6,f)
        a[c] = [f(v,scale) for v in a[c]]
        for i in range(n):
            if i != c:
                scale = a[i][c]
                a[i] = [v ^ f(scale,w) for v,w in zip(a[i],a[c])]
    return [row[n:] for row in a]

def build():
    # A cubic over a field is irreducible iff it has no root.
    c0,c1 = next((u,v) for u in range(1,8) for v in range(8)
                 if all(f(f(x,x),x) ^ f(v,x) ^ u for x in range(8)))
    def tower_mul(a,b):
        aa=[(a>>(3*i))&7 for i in range(3)]
        bb=[(b>>(3*i))&7 for i in range(3)]
        z=[sx(f(aa[i],bb[k-i]) for i in range(3) if 0<=k-i<3) for k in range(5)]
        for k in (4,3):
            z[k-3] ^= f(z[k],c0)
            z[k-2] ^= f(z[k],c1)
        return sum(z[i]<<(3*i) for i in range(3))
    def peval(a):
        r = 1
        out = 0
        for i in range(10):
            if P>>i&1: out ^= r
            r = tower_mul(r,a)
        return out
    theta=next(a for a in range(2,512) if peval(a)==0)
    cols=[power(theta,i,tower_mul) for i in range(9)]
    forward=[sx(cols[i] for i in range(9) if a>>i&1) for a in range(512)]
    assert len(set(forward)) == 512
    backward={b:a for a,b in enumerate(forward)}
    assert all(power(2,511//d,lambda a,b:pmul(a,b))!=1 for d in (7,73))
    assert power(2,511,lambda a,b:pmul(a,b))==1
    points=list(range(5))
    vand=[[power(x,k,f) for k in range(5)] for x in points]
    inv=inverse_matrix(vand)
    def evaluate(a,x):
        a=forward[a]
        return sx(f((a>>(3*i))&7,power(x,i,f)) for i in range(3))
    def output_at(j,value):
        z=[f(row[j],value) for row in inv]
        for k in (4,3):
            z[k-3] ^= f(z[k],c0)
            z[k-2] ^= f(z[k],c1)
        return backward[sum(z[i]<<(3*i) for i in range(3))]
    small=[]
    for i in range(3):
        weight=power(2,2*i,f)^sx(power(2,i+j,f) for j in range(3) if j!=i)
        small.append((1<<i,weight))
    for i in range(3):
        for j in range(i+1,3): small.append(((1<<i)|(1<<j),power(2,i+j,f)))
    terms={}
    for j,x in enumerate(points):
        for mask,weight in small:
            lin=sum(((evaluate(1<<i,x)&mask).bit_count()&1)<<i for i in range(9))
            out=output_at(j,weight)
            terms[lin]=terms.get(lin,0)^out
    terms=[(a,a,w) for a,w in terms.items() if w]
    gates=[]
    for left,right,out in terms:
        p=(left&-left).bit_length()-1
        q=(right&-right).bit_length()-1+9
        r=(out&-out).bit_length()-1+18
        before=[]
        for i in range(9):
            if left>>i&1 and i!=p: before.append(('CX',i,p))
            if right>>i&1 and i+9!=q: before.append(('CX',i+9,q))
            if out>>i&1 and i+18!=r: before.append(('CX',r,i+18))
        gates.extend(before)
        gates.append(('CCX',p,q,r))
        gates.extend(reversed(before))
    return terms,gates,{'tower_c0':c0,'tower_c1':c1,'theta':theta,'modulus':P,
                        'evaluation_points':points,'basis_columns':cols}

def verify(terms,gates):
    # Independent ordinary polynomial arithmetic; all 512^2 input pairs.
    size=512*512
    packed=[bytearray(size//8) for _ in range(36)]
    for a in range(512):
        lm=sum(((a&l).bit_count()&1)<<j for j,(l,_,_) in enumerate(terms))
        for b in range(512):
            expected=pmul(a,b)
            actual=sx(w for j,(_,r,w) in enumerate(terms) if lm>>j&1 and (b&r).bit_count()&1)
            assert actual==expected,(a,b,actual,expected)
            k=a*512+b
            byte,bit=k>>3,1<<(k&7)
            for i in range(9):
                if a>>i&1: packed[i][byte]|=bit
                if b>>i&1: packed[i+9][byte]|=bit
                if expected>>i&1: packed[i+27][byte]|=bit
    inputs=[int.from_bytes(x,'little') for x in packed[:18]]
    expected=[int.from_bytes(x,'little') for x in packed[27:]]
    allones=(1<<size)-1
    # All a,b simultaneously for c=0 and c=511; arbitrary c follows from
    # termwise conjugation identity proved in README, no c-controlled gate.
    for initial in (0,511):
        wires=inputs+[allones if initial>>i&1 else 0 for i in range(9)]
        for g in gates:
            if g[0]=='CX': wires[g[2]] ^= wires[g[1]]
            else: wires[g[3]] ^= wires[g[1]] & wires[g[2]]
        assert wires[:18]==inputs
        assert all(wires[i+18] == (expected[i]^(allones if initial>>i&1 else 0)) for i in range(9))
    return {'tensor_pairs':size,'packed_circuit_trajectories':2*size,'failures':0,
            'arbitrary_accumulator':'termwise exact conjugation proof; exhaustive c=0,511',
            'input_restoration':True,'nonzero_phase_gates':0}

if __name__=='__main__':
    started=time.perf_counter()
    terms,gates,meta=build()
    checks=verify(terms,gates)
    result={**meta,'register_qubits':27,'scratch_qubits':0,'gates':dict(Counter(g[0] for g in gates)),
            'baseline_karatsuba_ccx':43,'checks':checks,'seconds':time.perf_counter()-started,
            'official_verifier_run':False,'competition_eligibility':'unverified',
            'full_benchmark_improvement':'not measured'}
    (HERE/'tensor.json').write_text(json.dumps({'metadata':meta,'terms':terms},indent=2)+'\n')
    (HERE/'circuit.json').write_text(json.dumps({'registers':{'a':list(range(9)),'b':list(range(9,18)),'c':list(range(18,27))},'gates':gates},indent=2)+'\n')
    (HERE/'checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))
