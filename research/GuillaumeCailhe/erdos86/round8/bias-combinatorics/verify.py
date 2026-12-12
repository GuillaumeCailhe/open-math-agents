"""Small exact checks for the gated-quadratic theorem and fixed-bias graph obstruction."""
import ctypes,itertools,json,os,random
from fractions import Fraction as F
from pathlib import Path
BASE=Path(__file__).resolve().parent
if os.name=='nt':
    from ctypes import wintypes
    w=ctypes.WinDLL('kernel32');w.GetCurrentProcess.restype=wintypes.HANDLE;h=w.GetCurrentProcess()
    w.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];assert w.SetPriorityClass(h,0x4000)
    w.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t];assert w.SetProcessAffinityMask(h,1)
counts={'gate_assignments':0,'admissible_gate_assignments':0,'prescribed_functions':0,'graph_family_cases':0,'affine_offset_cases':0,'unate_functions':0}
def faces_ok(edge,n):
    for i,j in itertools.combinations(range(n),2):
        for x in range(1<<n):
            if x>>i&1 or x>>j&1:continue
            if edge[i][x] and edge[i][x^(1<<j)] and edge[j][x] and edge[j][x^(1<<i)]:return False
    return True
def degree(table):
    c=list(table);n=(len(c)-1).bit_length()
    for i in range(n):
        for x in range(1<<n):
            if x>>i&1:c[x]^=c[x^(1<<i)]
    return max((x.bit_count() for x,v in enumerate(c) if v),default=0)
def relevant(table,n):return [i for i in range(n) if any(table[x]!=table[x^(1<<i)] for x in range(1<<n))]
def unate(table,n):
    for i in range(n):
        signs={table[x^(1<<i)]-table[x] for x in range(1<<n) if not x>>i&1}-{0}
        if len(signs)>1:return False
    return True
# All arbitrary additions on the bad-gate edges for all constants, n=3.
n=3
for typ in ('both','prefix','suffix'):
    for constants in itertools.product((0,1),repeat=n):
        masks=[((1<<n)-1)^(1<<i) if typ=='both' else ((1<<i)-1 if typ=='prefix' else ((1<<n)-1)^((1<<(i+1))-1)) for i in range(n)]
        gates=[[((x&masks[i]).bit_count()&1)^constants[i] for x in range(1<<n)] for i in range(n)]
        bad=[(i,x) for i in range(n) for x in range(1<<n) if not x>>i&1 and gates[i][x]]
        for bits in range(1<<len(bad)):
            edges=[[int(not gates[i][x]) for x in range(1<<n)] for i in range(n)]
            for j,(i,x) in enumerate(bad):
                if bits>>j&1:edges[i][x]=edges[i][x^(1<<i)]=1
            counts['gate_assignments']+=1
            if not faces_ok(edges,n):continue
            counts['admissible_gate_assignments']+=1
            sump=F(sum(map(sum,edges)),1<<n)
            bound=F(n,2)+(1 if typ=='both' else F(3,2)-F(1,2**(n-1)))
            assert sump<=bound
# Every function on three remaining bits can be prescribed on one direction.
def gauged(n,P,flip_u=False):
    def R(x):return (x&1)*P(x>>1)
    phases=[]
    for i in range(n):
        phases.append([((x&((1<<i)-1)).bit_count()&1)^R(x)^R(x^(1<<i))^int(flip_u and i==2) for x in range(1<<n)])
    for i,j in itertools.combinations(range(n),2):
        for x in range(1<<n):
            assert phases[i][x]^phases[i][x^(1<<j)]^phases[j][x]^phases[j][x^(1<<i)]==1
    assert all(phases[i][x]==phases[i][x^(1<<i)] for i in range(n) for x in range(1<<n))
    return phases
for truth in range(256):
    P=lambda x,t=truth:(t>>x)&1
    ph=gauged(4,P)
    assert all(ph[0][x]==P(x>>1) for x in range(16))
    assert all(degree(q)<=3 for q in ph)
    counts['prescribed_functions']+=1
family=[]
for r in range(1,5):
    n=2*r+2
    def P(w):
        z=w&1;Q=0
        for j in range(r):Q^=((w>>(2*j+1))&1)*((w>>(2*j+2))&1)
        return z*Q
    ph=gauged(n,P,True)
    mu=[F(sum(1-2*v for v in q),1<<n) for q in ph]
    want=[F(1,2)+F(1,2**(r+1)),F(1,2)-F(1,2**(r+1)),F(1,4),F(1,4)]+[F(0)]*(n-4)
    assert mu==want
    assert relevant(ph[0],n)==list(range(1,n))
    walsh=[1-2*P(w) for w in range(1<<(n-1))]
    step=1
    while step<len(walsh):
        for start in range(0,len(walsh),2*step):
            for j in range(step):
                u,v=walsh[start+j],walsh[start+j+step]
                walsh[start+j],walsh[start+j+step]=u+v,u-v
        step*=2
    pivots={}
    for freq,value in enumerate(walsh):
        if not value:continue
        while freq:
            top=freq.bit_length()-1
            if top in pivots:freq^=pivots[top]
            else:pivots[top]=freq;break
    assert len(pivots)==n-1
    assert all(degree(q)<=3 for q in ph)
    assert F(1,2)+sum(mu)/(2*n)==F(1,2)+F(3,4*n)
    family.append({'r':r,'n':n,'biases':list(map(str,mu)),'density':str(F(1,2)+F(3,4*n)),'first_relevant':n-1,'first_Walsh_span_dimension':len(pivots)})
    counts['graph_family_cases']+=1
# Exhaustive affine-offset branch trichotomy in n=3.
n=3;quadmons=[mask for mask in range(1<<n) if mask.bit_count()<=2]
quadratics=[]
for bits in range(1<<len(quadmons)):
    quadratics.append([sum(((bits>>j)&1) for j,m in enumerate(quadmons) if x&m==m)%2 for x in range(1<<n)])
affines=[[((x&a).bit_count()&1)^c for x in range(1<<n)] for a in range(1<<n) for c in (0,1)]
for L in affines:
    if len(set(L))<2:continue
    for ell in affines:
        branch={ell[x] for x in range(1<<n) if L[x]==0}
        for Q in quadratics:
            q=[L[x]*Q[x]^ell[x] for x in range(1<<n)];mu=F(sum(1-2*z for z in q),1<<n)
            if branch=={1}:assert mu<=0
            elif branch=={0}:assert ell==[0]*len(ell) or ell==L
            else:
                mu0=F(sum(1-2*q[x] for x in range(1<<n) if not L[x]),1<<(n-1))
                mu1=F(sum(1-2*q[x] for x in range(1<<n) if L[x]),1<<(n-1))
                assert mu0==0 and mu1==2*mu
            counts['affine_offset_cases']+=1
# Elementary influence identity for every unate function on three bits.
for truth in range(256):
    f=[(truth>>x)&1 for x in range(8)]
    if not unate(f,3):continue
    s=[1-2*z for z in f];I=[]
    for i in range(3):
        influence=F(sum(f[x]!=f[x^(1<<i)] for x in range(8)),8)
        first=F(sum(s[x]*(-1 if x>>i&1 else 1) for x in range(8)),8)
        assert influence==abs(first);I.append(influence)
    assert sum(v*v for v in I)<=1
    D=degree(f);k=len(relevant(f,3))
    if D:assert k<=4**(D-1)
    counts['unate_functions']+=1
out={'status':'PASS','counts':counts,'fixed_bias_graph_family':family,
     'scope':'Small exact regressions supporting the written all-dimension proof; no global extremal or novelty claim.'}
(BASE/'checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
