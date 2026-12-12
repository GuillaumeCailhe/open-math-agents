"""Integer checks of the C4-free defect identities; no external packages."""
import ctypes,itertools,json,os,random,time
from pathlib import Path
BASE=Path(__file__).resolve().parent
if os.name=='nt':
    from ctypes import wintypes
    w=ctypes.WinDLL('kernel32');w.GetCurrentProcess.restype=wintypes.HANDLE
    h=w.GetCurrentProcess();w.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD]
    assert w.SetPriorityClass(h,0x4000)
    w.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t]
    assert w.SetProcessAffinityMask(h,1)
counts={'graphs_examined':0,'c4free_min_degree2':0,'identity_vertices':0,'commutator_entries':0,'regularity_regime':0}
def check(adj):
    n=len(adj);counts['graphs_examined']+=1
    if any((adj[u]&adj[v]).bit_count()>1 for u in range(n) for v in range(u)):return
    deg=[a.bit_count() for a in adj];d=min(deg)
    if d<2:return
    counts['c4free_min_degree2']+=1
    L=d*d-d+1;e=n-L;assert e>=0
    x=[v-d for v in deg]
    B=[[int(u!=v and not(adj[u]&adj[v])) for v in range(n)] for u in range(n)]
    bdeg=list(map(sum,B))
    for v in range(n):
        assert bdeg[v]==e-(d-1)*x[v]-sum(x[u] for u in range(n) if adj[v]>>u&1)
        assert x[v]<=e//(d-1)
        counts['identity_vertices']+=1
    assert sum(bdeg)==n*e-(2*d-1)*sum(x)-sum(z*z for z in x)
    if e<d-1:
        assert all(z==0 for z in x) and all(z==e for z in bdeg)
        counts['regularity_regime']+=1
    if n<2*L:
        reached=1
        while True:
            new=reached
            for v in range(n):
                if reached>>v&1:new|=adj[v]
            if new==reached:break
            reached=new
        assert reached.bit_count()==n
    for u in range(n):
        for v in range(n):
            comm=sum(B[z][v] for z in range(n) if adj[u]>>z&1)-sum(B[u][z] for z in range(n) if adj[v]>>z&1)
            assert comm==(x[u]-x[v])*(1-((adj[u]>>v)&1))
            counts['commutator_entries']+=1

start=time.perf_counter()
for n in range(3,7):
    edges=list(itertools.combinations(range(n),2))
    for mask in range(1<<len(edges)):
        adj=[0]*n
        for j,(u,v) in enumerate(edges):
            if mask>>j&1:adj[u]|=1<<v;adj[v]|=1<<u
        check(adj)
rng=random.Random(552)
for repeat in range(100):
    n=rng.randrange(10,41);adj=[0]*n;edges=list(itertools.combinations(range(n),2));rng.shuffle(edges)
    for u,v in edges:
        adj[u]|=1<<v;adj[v]|=1<<u
        if any((adj[a]&adj[b]).bit_count()>1 for a in range(n) for b in range(a)):
            adj[u]^=1<<v;adj[v]^=1<<u
    check(adj)
for q in (3,5,7,11):
    pts=[(1,a,b) for a in range(q) for b in range(q)]+[(0,1,a) for a in range(q)]+[(0,0,1)]
    adj=[0]*len(pts)
    for u,v in itertools.combinations(range(len(pts)),2):
        if sum(a*b for a,b in zip(pts[u],pts[v]))%q==0:adj[u]|=1<<v;adj[v]|=1<<u
    check(adj)
# The line graph of Petersen: d=4, N=15, e=2<d-1 is a nontrivial
# regularity-regime example rather than only the triangle.
pe=[(i,(i+1)%5) for i in range(5)]+[(5+i,5+(i+2)%5) for i in range(5)]+[(i,5+i) for i in range(5)]
adj=[0]*15
for u,v in itertools.combinations(range(15),2):
    if set(pe[u])&set(pe[v]):adj[u]|=1<<v;adj[v]|=1<<u
check(adj)
out={'status':'PASS','counts':counts,'elapsed_seconds':time.perf_counter()-start,
     'scope':'Finite checks support the independently written proof; no prize resolution or novelty claim.'}
(BASE/'defect-checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
