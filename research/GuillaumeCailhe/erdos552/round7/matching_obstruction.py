"""Actual infinite-family mechanism; finite exact instances validate the formula.
Classical characteristic-two polarity seed is prior art, not a new construction.
"""
import ctypes,json,os
from pathlib import Path
BASE=Path(__file__).resolve().parent
if os.name=='nt':
    from ctypes import wintypes
    w=ctypes.WinDLL('kernel32');w.GetCurrentProcess.restype=wintypes.HANDLE;h=w.GetCurrentProcess()
    w.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];assert w.SetPriorityClass(h,0x4000)
    w.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t];assert w.SetProcessAffinityMask(h,1)
def seed(k):
    q=1<<k;poly={2:7,3:11,4:19}[k]
    def mul(a,b):
        out=0
        while b:
            if b&1:out^=a
            b>>=1;a<<=1
            if a&q:a^=poly
        return out
    def dot(a,b):
        out=0
        for x,y in zip(a,b):out^=mul(x,y)
        return out
    pts=[(1,a,b) for a in range(q) for b in range(q)]+[(0,1,a) for a in range(q)]+[(0,0,1)]
    absolute={i for i,p in enumerate(pts) if dot(p,p)==0};pole=pts.index((1,1,1))
    live=[i for i in range(len(pts)) if i not in absolute|{pole}]
    pts=[pts[i] for i in live];G=[set() for _ in pts]
    for u in range(len(pts)):
        for v in range(u):
            if dot(pts[u],pts[v])==0:G[u].add(v);G[v].add(u)
    assert len(G)==q*q-1 and all(len(S)==q for S in G)
    return q,pts,G
out=[]
for k in (2,3,4):
    q,pts,G=seed(k);N=len(G);v=0
    assert all(len(G[a]&G[b])<=1 for a in range(N) for b in range(a))
    x=next(x for x in range(N) if x!=v and x not in G[v] and len(G[x]&G[v])==1)
    z=next(iter(G[x]&G[v]));deleted=[]
    for u in G[x]-{z}:
        parents=G[u]&G[v];assert len(parents)<=1
        if parents:deleted.append((u,next(iter(parents))))
    ends=[a for edge in deleted for a in edge];assert len(set(ends))==len(ends)
    assert v not in ends and x not in ends
    H=list(map(set,G))
    for a,b in deleted:H[a].remove(b);H[b].remove(a)
    d=min(map(len,H));assert d==q-1
    assert H[v]==G[v] and H[x]==G[x] and H[v]&H[x]=={z}
    closed=H[v]|{v};blocks=[H[u]-closed for u in sorted(H[v])]
    X=set().union(*blocks);F=set(range(N))-closed-X
    assert x in X and x in H[z]-closed
    assert H[x]-{z}<=F
    assert all(not(H[x]&S) for S in blocks)
    assert len(blocks)==q and len(H[x]&F)==q-1
    assert N-(d*d-d+1)==3*d-1
    assert all(len(H[a]&H[b])<=1 for a in range(N) for b in range(a))
    out.append({'q':q,'d':d,'N':N,'e':3*d-1,'v':v,'x':x,'z':z,
                'point_v':pts[v],'point_x':pts[x],'point_z':pts[z],
                'deleted_matching':deleted,'matching_size':len(deleted),
                'far_size':len(F),'x_far_neighbors':len(H[x]&F),
                'x_missed_blocks':q,'C4free':True,'min_degree':d})
result={'status':'PASS','cases':out,
        'theorem_scope':'Classical q=2^k seeds plus matching deletion yield all q>=4; finite instances q4,8,16 checked. This refutes a pointwise bounded-missing-block shortcut, not Ramsey552.'}
(BASE/'matching-obstruction-checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
