"""Independent verification of external 48-vertex witness, not its SAT theorem.

Source: https://hexagonmath.org/pdf/2611.00091v1, section 6.
Only the explicit Cayley generators are used. No claims about f(49) imported.
"""
from itertools import product
from pathlib import Path
from collections import Counter
import json

def mul(u,v):
    i,j,k=u; a,b,c=v
    return ((i+(3 if j else 1)*a)%8,(j+b)%2,(k+c)%3)

pts=list(product(range(8),range(2),range(3)));idx={v:i for i,v in enumerate(pts)}
one=(0,0,0)
inv={u:next(v for v in pts if mul(u,v)==one and mul(v,u)==one) for u in pts}
S=[(0,1,0),(1,0,0),(7,0,0),(1,1,1),(5,1,2),(6,1,1),(6,1,2)]
assert one not in S and set(map(inv.get,S))==set(S)
ratios=[mul(s,inv[t]) for s in S for t in S if s!=t]
assert len(set(ratios))==42
G=[{idx[mul(u,s)] for s in S} for u in pts]
assert all(len(a)==7 for a in G)
assert all((u in G[v])==(v in G[u]) for u in range(48) for v in range(48))
D=[set() for _ in G]
for u in range(48):
    for v in range(u+1,48):
        c=len(G[u]&G[v]);assert c<=1
        if c==0:D[u].add(v);D[v].add(u)
assert all(len(a)==5 for a in D)
unseen=set(range(48));components=[]
while unseen:
    root=unseen.pop();C={root};stack=[root]
    while stack:
        for v in D[stack.pop()]:
            if v in unseen:unseen.remove(v);C.add(v);stack.append(v)
    components.append(sorted(C))
out={'source':'https://hexagonmath.org/pdf/2611.00091v1, section 6',
     'scope':'Independent check of explicit witness only, no validation of external SAT claim.',
     'order':48,'degree':7,'edges':168,'C4free':True,'normalized_excess':'5/7',
     'deficiency_degree':5,'deficiency_component_sizes':list(map(len,components)),
     'deficiency_is_union_of_cliques':all(len(D[v])==len(C)-1 for C in components for v in C),
     'triangles_per_vertex_distribution':dict(Counter(sum(v in G[w] for v in G[u] for w in G[u])//2 for u in range(48))),
     'generators':S,'adjacency':list(map(sorted,G)),'deficiency_adjacency':list(map(sorted,D))}
p=Path(__file__).with_name('cayley48-results.json');p.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if 'adjacency' not in k},indent=2))
