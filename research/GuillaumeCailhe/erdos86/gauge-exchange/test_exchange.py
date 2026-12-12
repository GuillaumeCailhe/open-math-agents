"""Exact symmetric-exchange test for anchored admissible gauges of Q3."""
from pathlib import Path
from itertools import combinations
import json,time
R=Path(__file__).parent;n=3;V=1<<n
edges=[(v,v^(1<<i)) for v in range(V) for i in range(n) if not v>>i&1]
index={frozenset(e):i for i,e in enumerate(edges)}
faces=[]
for i,j in combinations(range(n),2):
    for v in range(V):
        if v&((1<<i)|(1<<j)):continue
        x=v^(1<<i);y=v^(1<<j);z=x^(1<<j)
        vertices=[v,x,z,y]
        mask=sum(1<<index[frozenset(e)] for e in [(v,x),(x,z),(z,y),(y,v)])
        faces.append((mask,vertices))
stars=[sum((v in e)<<i for i,e in enumerate(edges)) for v in range(V)]
cuts=[0]*128
for s in range(1,128):
    bit=s&-s;cuts[s]=cuts[s^bit]^stars[bit.bit_length()]
tree={index[frozenset((v,v^(v&-v)))] for v in range(1,V)}
non_tree=[i for i in range(12) if i not in tree]
def decode(s):return sum(((s>>j)&1)<<i for j,i in enumerate(non_tree))
def vertices(s):return [v for v in range(1,V) if s>>(v-1)&1]
def blocking(seed,gauge):
    mask=seed^cuts[gauge]
    return [vs for face,vs in faces if mask&face==face]
start=time.monotonic();witness=None;tested=0;triples=0
for key in range(32):
    seed=decode(key)
    legal=[not blocking(seed,s) for s in range(128)]
    feasible=[s for s in range(128) if legal[s]];tested+=1
    for x in feasible:
        if witness:break
        for y in feasible:
            diff=x^y
            for e in range(7):
                if not diff>>e&1:continue
                triples+=1;attempts=[];found=False
                for f in range(7):
                    if not diff>>f&1:continue
                    toggle=(1<<e) if e==f else ((1<<e)|(1<<f))
                    nxt=x^toggle
                    if legal[nxt]:found=True;break
                    attempts.append({'f_vertex':f+1,'result_vertices':vertices(nxt),'blocking_squares':blocking(seed,nxt)})
                if not found:
                    witness={'orbit_number':key,'canonical_edge_mask':seed,
                        'retained_edges':[[u,v] for i,(u,v) in enumerate(edges) if seed>>i&1],
                        'X_vertices':vertices(x),'Y_vertices':vertices(y),'e_vertex':e+1,
                        'symmetric_difference_vertices':vertices(diff),'X_edge_mask':seed^cuts[x],'Y_edge_mask':seed^cuts[y],
                        'X_C4free':True,'Y_C4free':True,'all_allowed_f_fail':attempts,
                        'feasible_gauges_in_this_orbit':len(feasible)}
                    break
            if witness:break
    if witness:break
out={'property':'symmetric exchange / delta-matroid axiom for anchored admissible gauges',
     'dimension':3,'ground_vertices':list(range(1,8)),'anchor_vertex':0,
     'orbits_tested_before_stop':tested,'triples_tested_before_stop':triples,
     'counterexample':witness,'seconds':round(time.monotonic()-start,3),
     'scope':'One finite counterexample suffices to refute this exchange mechanism; no claim about Erdős86.'}
(R/'exchange-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
