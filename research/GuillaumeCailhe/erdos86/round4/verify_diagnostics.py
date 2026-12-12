"""Independent stdlib exact verification of upper86 diagnostic witnesses."""
from fractions import Fraction as Q
from pathlib import Path
import json,math
ROOT=Path(__file__).parent

def cube(n):
    E=[(x,x^(1<<i)) for x in range(1<<n) for i in range(n) if not (x>>i)&1]
    ix={frozenset(e):j for j,e in enumerate(E)}
    faces=[]
    for i in range(n):
        for j in range(i+1,n):
            for x in range(1<<n):
                if x&((1<<i)|(1<<j)): continue
                a=x^(1<<i); b=x^(1<<j); c=a^(1<<j)
                faces.append(tuple(ix[frozenset(e)] for e in ((x,a),(a,c),(c,b),(b,x))))
    return E,faces

def stats(n,mask):
    E,F=cube(n); d=[0]*(1<<n); a0=opp=0
    for i,(a,b) in enumerate(E):
        if mask>>i&1: d[a]+=1;d[b]+=1
    for face in F:
        pattern=sum(((mask>>e)&1)<<j for j,e in enumerate(face))
        assert pattern!=15
        a0+=pattern==0;opp+=pattern in (5,10)
    assert sum(x*x for x in d)==2*n*mask.bit_count()-2*len(F)+2*(a0-opp)
    return E,F,d,a0,opp

rows=json.loads((ROOT/'D-lemma-results.json').read_text())
for r in rows:
    E,F=cube(r['n']); wanted={frozenset(e) for e in r['kept_edges']}
    mask=sum((frozenset(e) in wanted)<<i for i,e in enumerate(E))
    assert len(wanted)==r['edges']==mask.bit_count()
    E,F,d,a0,opp=stats(r['n'],mask)
    assert a0==r['empty'] and opp==r['opposite'] and a0-opp==r['D']>0
    assert mask.bit_count()>len(E)/2
    for i in range(len(E)):
        if not mask>>i&1:
            assert any(all((mask|(1<<i))>>j&1 for j in f) for f in F)
    print('Exact maximal D>0 witness:',r['n'],mask.bit_count(),a0-opp)
    for v,degree in enumerate(d):
        if 2*degree<r['n']:
            incident=sum((v in e)<<i for i,e in enumerate(E))
            switched=mask^incident
            assert any(all(switched>>j&1 for j in f) for f in F)
    print('All improving single-vertex switches are blocked.')

mix=[(31,Q(32,125)),(212,Q(17,125)),(490,Q(4,125)),(2029,Q(72,125))]
acc=[Q(0)]*4
for mask,w in mix:
    E,F,d,a0,opp=stats(3,mask)
    m=[Q(1),Q(mask.bit_count(),12),Q(sum(math.comb(x,2) for x in d),24),Q(sum(x==3 for x in d),8)]
    acc=[a+w*b for a,b in zip(acc,m)]
assert acc==[Q(1),Q(3,5),Q(9,25),Q(27,125)]
print('Exact Q3 moment mixture:',*[str(x) for x in acc])

S=2**46;D=14*12*10*S; B=69853532380292814
t=Q(819616459129440,819616459129441);s=-64043983856809;I=86291393953281818071958295771
q=(B+t*Q(I,32*S))/(D-t*s)
assert abs(Q(B,D)-Q(3693,6250))<Q(1,10**16)
assert q==Q(1343679757496581533352481684378126094658341227,2274015964536436467441097889738480438361456640)
assert q<Q(59088405,10**8)
print('Primary certificate final arithmetic:',float(Q(B,D)),float(q),'charge increment',float(q-Q(B,D)))
print('PASS: exact witnesses and arithmetic. Upstream certificate NOT replayed.')

