"""Small exact regressions for the analytic proofs; no search campaign.
Standard library, no file writes, one CPU at BelowNormal on Windows.
"""
from itertools import combinations
import json,os,ctypes,time
if os.name=='nt':
    from ctypes import wintypes
    api=ctypes.WinDLL('kernel32');api.GetCurrentProcess.restype=wintypes.HANDLE;handle=api.GetCurrentProcess()
    api.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];assert api.SetPriorityClass(handle,0x4000)
    pm=ctypes.c_size_t();sm=ctypes.c_size_t();api.GetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.POINTER(ctypes.c_size_t),ctypes.POINTER(ctypes.c_size_t)]
    assert api.GetProcessAffinityMask(handle,ctypes.byref(pm),ctypes.byref(sm));api.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t];assert api.SetProcessAffinityMask(handle,pm.value&-pm.value)

def cube(n):
    N=1<<n;edges=[(v,v^(1<<i)) for v in range(N) for i in range(n) if not v>>i&1]
    index={frozenset(e):i for i,e in enumerate(edges)};faces=[]
    for i,j in combinations(range(n),2):
        for v in range(N):
            if v&((1<<i)|(1<<j)):continue
            x=v^(1<<i);y=v^(1<<j);z=x^(1<<j)
            ids=[index[frozenset(e)] for e in [(v,x),(x,z),(z,y),(y,v)]]
            faces.append((sum(1<<e for e in ids),sum(1<<ids[t] for t in (0,2)),sum(1<<ids[t] for t in (1,3))))
    return edges,index,faces

def data(n,edges,faces,mask):
    degree=[0]*(1<<n)
    for i,(u,v) in enumerate(edges):
        if mask>>i&1:degree[u]+=1;degree[v]+=1
    D=full=0
    for f,a,b in faces:
        p=mask&f;D+=int(p==0)-int(p in (a,b));full+=int(p==f)
    assert sum(d*d for d in degree)%2==0
    phi=sum(d*d for d in degree)//2-n*mask.bit_count()+len(faces)
    assert phi==D+full
    return degree,D,full,phi

start=time.monotonic();n=3;edges,index,faces=cube(n)
missing={frozenset(e) for e in [(0,4),(2,3),(5,7)]}
base=sum(1<<i for i,e in enumerate(edges) if frozenset(e) not in missing)
assert base.bit_count()==9 and all((base&f).bit_count()==3 for f,a,b in faces)
# A^2=3I implies (4E-24)^2<=192. Every E>=10 violates this;
# the explicit all-odd E9 graph therefore proves its orbit optimum M=9.
A=[[0]*8 for _ in range(8)]
for i,(u,v) in enumerate(edges):A[u][v]=A[v][u]=1-2*((base>>i)&1)
assert all(sum(A[i][k]*A[k][j] for k in range(8))==(3 if i==j else 0) for i in range(8) for j in range(8))
assert all((4*E-24)**2>192 for E in range(10,13));M=9
stars=[sum((v in e)<<i for i,e in enumerate(edges)) for v in range(8)]
def cut(vertices):
    mask=0
    for v in vertices:mask^=stars[v]
    return mask

expansions=legal_bounds=0
for vertices in [(),(0,),(1,2),(0,3,5)]:
    H=base^cut(vertices);degree,D,full,phi=data(3,edges,faces,H)
    assert D==full==phi==0 and all((H&f).bit_count()%2 for f,a,b in faces)
    delta=M-H.bit_count();assert delta>=0
    for k in range(4):
        for T in combinations(range(12),k):
            additions=[e for e in T if not H>>e&1];removals=[e for e in T if H>>e&1]
            a=len(additions);r=len(removals);G=H^sum(1<<e for e in T)
            dg,Dg,fullg,phig=data(3,edges,faces,G)
            single=0
            for e in T:
                u,v=edges[e];expected=(degree[u]+degree[v]-2) if e in additions else (4-degree[u]-degree[v])
                assert data(3,edges,faces,H^(1<<e))[3]==expected
                if e in removals:
                    assert expected<=delta//2
                    gain=(H^cut([u,v])).bit_count()-H.bit_count();assert gain==2*expected and gain<=delta
                single+=expected
            interaction=0
            for e,f in combinations(T,2):
                if set(edges[e])&set(edges[f]):interaction+=(1 if e in additions else -1)*(1 if f in additions else -1)
            assert phig==single+interaction;expansions+=1
            if fullg:continue
            for e in additions:
                b=sum(1 for f,x,y in faces if f>>e&1 and (H&f).bit_count()==3)
                assert b<=r
            upper=r*(delta//2)+a*r+a*(a-1)//2+r*(r-1)//2
            assert Dg<=upper;legal_bounds+=1

# Tiny regression of the analytic one-edge theorem, not a new large search.
e=index[frozenset((0,1))];best=-1;maxDs=[]
for s in range(128):
    G=base^cut([v for v in range(1,8) if s>>(v-1)&1])^(1<<e)
    _,D,full,_=data(3,edges,faces,G)
    if full:continue
    E=G.bit_count()
    if E>best:best=E;maxDs=[D]
    elif E==best:maxDs.append(D)
assert best in (M-1,M) and max(maxDs)<=0

hamming=[]
for m in (2,3):
    n=(1<<m)-1;N=1<<n;edges,index,faces=cube(n)
    def syndrome(v):
        out=0
        for j in range(1,n+1):
            if v>>(j-1)&1:out^=j
        return out
    C={v for v in range(N) if syndrome(v)==0};assert len(C)==N//(n+1)
    H=sum(1<<i for i,(u,v) in enumerate(edges) if (u in C)^(v in C))
    degrees,D,full,phi=data(n,edges,faces,H)
    assert not full and H.bit_count()==n*N//(n+1)
    assert all(degrees[v]==(n if v in C else 1) for v in range(N))
    assert D==n*(n-1)*(n-3)*N//(8*(n+1))
    certificate_count=0;example=None
    for v in range(N):
        if v in C:continue
        i=syndrome(v);assert v^(1<<(i-1)) in C
        used=set();local=[]
        for j in range(1,n+1):
            k=i^j
            if j==i or j>=k:continue
            x=v^(1<<(j-1));z=v^(1<<(k-1));w=x^(1<<(k-1))
            assert w in C and x not in C and z not in C
            others={x,w,z};assert len(others)==3 and not used&others;used|=others
            ids=[index[frozenset(e)] for e in [(v,x),(x,w),(w,z),(z,v)]]
            assert [(H>>e)&1 for e in ids]==[0,1,1,0]
            local.append([v,x,w,z]);certificate_count+=1
        assert len(local)==(n-1)//2
        if example is None:example={'leaf':v,'syndrome':i,'disjoint_blocking_squares':local}
    for size in range(1,(n+1)//2):
        selected=set(sorted(C)[:size]);switched=H
        for i,(u,v) in enumerate(edges):
            if (u in selected)^(v in selected):switched^=1<<i
        assert switched.bit_count()==H.bit_count()-n*size
    hamming.append({'m':m,'dimension':n,'vertices':N,'centers':len(C),'edges':H.bit_count(),'D':D,
                    'strict_local_radius':(n-1)//2,'blocking_square_certificates':certificate_count,'example':example})

out={'status':'pass','multi_defect_quadratic_expansions':expansions,'legal_deficit_bounds_checked':legal_bounds,
     'old_Q3_optimum_proved':M,'single_defect_Q3_regression':{'maximum':best,'minD':min(maxDs),'maxD':max(maxDs)},
     'hamming_examples':hamming,'seconds':round(time.monotonic()-start,3),
     'scope':'Regression of analytic identities/proofs only; no general Erdos86 solution.'}
print(json.dumps(out,indent=2))
