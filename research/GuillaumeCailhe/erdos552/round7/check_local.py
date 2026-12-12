"""Exact subset and rooted-block checks, no search for new Ramsey values."""
import ctypes,itertools,json,os,random
from fractions import Fraction as F
from pathlib import Path
BASE=Path(__file__).resolve().parent
if os.name=='nt':
    from ctypes import wintypes
    w=ctypes.WinDLL('kernel32');w.GetCurrentProcess.restype=wintypes.HANDLE;h=w.GetCurrentProcess()
    w.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];assert w.SetPriorityClass(h,0x4000)
    w.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t];assert w.SetProcessAffinityMask(h,1)
rng=random.Random(55207);counts={'graphs':0,'subsets':0,'roots':0,'block_vertices':0}
def verify(G,label):
    G=list(map(set,G));N=len(G);deg=list(map(len,G));d=min(deg);Delta=max(deg);e=N-(d*d-d+1)
    assert d>=2 and e>=0 and Delta<=d+e//(d-1)
    B=[set() for _ in G]
    for u,v in itertools.combinations(range(N),2):
        c=len(G[u]&G[v]);assert c<=1
        if not c:B[u].add(v);B[v].add(u)
    samples=[set(),set(range(N))]+[set(rng.sample(range(N),rng.randrange(N+1))) for _ in range(100)]
    for S in samples:
        f=len(S);t=[len(a&S) for a in G];M=sum(deg[v] for v in S);mu=F(M,N)
        EB=sum(len(B[v]&S) for v in S)//2
        assert sum(z*(z-1)//2 for z in t)==f*(f-1)//2-EB
        var=sum((F(z)-mu)**2 for z in t)/N
        assert var==F(f*(f-1)-2*EB,N)+mu-mu*mu
        upper=F(f*(Delta-1),N)+F(f*f*(N-d*d),N*N)
        assert var<=upper
        if f:assert sum(z>0 for z in t)>=F(d*d*f,f+d-1)
        if 2*d*f>=N:
            assert 2*EB<=f*(f-1)+d*f-F(d*d*f*f,N)
        counts['subsets']+=1
    summary=[]
    for v in range(N):
        neighbors=sorted(G[v]);r=len(neighbors);closed=G[v]|{v}
        blocks=[G[u]-closed for u in neighbors]
        assert sum(map(len,blocks))==len(set().union(*blocks))
        X=set().union(*blocks);far=set(range(N))-closed-X
        assert len(far)<=e
        owner={x:i for i,S in enumerate(blocks) for x in S}
        for i,u in enumerate(neighbors):assert len(blocks[i])==deg[u]-1-len(G[u]&G[v])
        missed=[]
        for x in X:
            assert G[x]&G[v]=={neighbors[owner[x]]}
            occupied=[j for j,S in enumerate(blocks) if G[x]&S]
            assert all(len(G[x]&S)<=1 for S in blocks)
            a=len(G[x]&far);m=r-len(occupied)
            assert len(occupied)==deg[x]-1-a
            assert m==r-deg[x]+1+a
            assert m<=e//(d-1)+1+a
            missed.append(m);counts['block_vertices']+=1
        for i,j in itertools.combinations(range(r),2):
            if neighbors[j] in G[neighbors[i]]:
                assert not any(G[x]&blocks[j] for x in blocks[i])
        summary.append({'root':v,'far':len(far),'max_missed_blocks':max(missed,default=0)})
        counts['roots']+=1
    counts['graphs']+=1
    return {'label':label,'N':N,'d':d,'Delta':Delta,'e':e,'root_summary':summary}
graphs=[]
old=json.loads((BASE.parents[1]/'prize-round4'/'ramsey552'/'cayley48-results.json').read_text())
graphs.append(verify(old['adjacency'],'external SD16 x C3 witness; all roots; not clique-defect'))
for q in (3,5,7,11,17):
    pts=[(1,a,b) for a in range(q) for b in range(q)]+[(0,1,a) for a in range(q)]+[(0,0,1)]
    G=[set() for _ in pts]
    for u,v in itertools.combinations(range(len(pts)),2):
        if sum(a*b for a,b in zip(pts[u],pts[v]))%q==0:G[u].add(v);G[v].add(u)
    graphs.append(verify(G,f'prime polarity q={q}, irregular'))
    if q>=5:
        live=list(range(1,len(G)));idx={v:i for i,v in enumerate(live)}
        graphs.append(verify([{idx[w] for w in G[v] if w in idx} for v in live],f'polarity q={q} minus one vertex'))
out={'status':'PASS','counts':counts,'graphs':graphs,
     'scope':'Finite exact checks of universal local lemmas, not asymptotic proof or new witness.'}
(BASE/'local-checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':out['status'],'counts':counts},indent=2))
