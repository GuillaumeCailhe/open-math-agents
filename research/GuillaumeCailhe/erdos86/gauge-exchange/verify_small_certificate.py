"""Independent direct-graph proof checks; no edge masks or search imports."""
from itertools import combinations
from pathlib import Path
import json
R=Path(__file__).parent
vertices=set(range(8));edges={frozenset((u,v)) for u,v in combinations(vertices,2) if (u^v).bit_count()==1}
def cut(S):return {e for e in edges if len(e&S)==1}
def c4free(G):
    neighbors={v:{next(iter(e-{v})) for e in G if v in e} for v in vertices}
    return all(len(neighbors[u]&neighbors[v])<2 for u,v in combinations(vertices,2))
def is_forest(G):
    parent=list(range(8))
    def root(v):
        while parent[v]!=v:v=parent[v]
        return v
    for e in G:
        u,v=map(root,e)
        if u==v:return False
        parent[u]=v
    return True
def cycle_present(G,cycle):return all(frozenset((u,v)) in G for u,v in zip(cycle,cycle[1:]+cycle[:1]))
X={1,2,3};Y={4};e=4
assert c4free(cut(X)) and c4free(cut(Y)) and is_forest(cut(X)) and is_forest(cut(Y))
bad={1:[0,2,6,4],2:[0,1,5,4],3:[0,1,3,2],4:[0,1,5,4]}
exchange=[]
for f in sorted(X^Y):
    switched=X^{e,f} # when e=f the literal set has one element, as required
    assert cycle_present(cut(switched),bad[f]) and not c4free(cut(switched))
    exchange.append({'f':f,'switched_vertices':sorted(switched),'full_cycle':bad[f]})

# Anchored lopsided/ample obstruction: T is shattered but not strongly shattered.
T={1,3,5};shatter=[]
for bits in range(8):
    P={v for j,v in enumerate(sorted(T)) if bits>>j&1}
    a=int(1 in P);b=int(3 in P);c=int(5 in P)
    seven=(1-a) if b==c==1-a else 0
    S=P|({7} if seven else set())
    assert S&T==P and c4free(cut(S))
    shatter.append({'restriction_to_T':sorted(P),'feasible_gauge':sorted(S)})
outside=sorted(vertices-({0}|T));nostrong=[]
for bits in range(1<<len(outside)):
    B={v for j,v in enumerate(outside) if bits>>j&1}
    P={1} if 7 in B else {3,5}
    S=B|P;assert cycle_present(cut(S),[1,3,7,5])
    nostrong.append({'outside_vertices':sorted(B),'bad_T_completion':sorted(P),'full_cycle':[1,3,7,5]})
F=[{v for v in range(1,8) if mask>>(v-1)&1} for mask in range(128)]
assert sum(c4free(cut(S)) for S in F)==68
out={'status':'pass','orbit':'empty graph of Q3; gauge S retains the cut delta(S)',
     'X':sorted(X),'Y':sorted(Y),'e':e,'X_cut_edges':sorted([sorted(x) for x in cut(X)]),
     'Y_cut_edges':sorted([sorted(x) for x in cut(Y)]),'both_initial_cuts_are_forests':True,
     'all_symmetric_exchange_attempts_fail':exchange,'anchored_feasible_gauges':68,
     'shattered_but_not_strongly_shattered_coordinates':sorted(T),
     'shattering_witnesses':shatter,'outside_assignments_with_a_bad_completion':nostrong,
     'scope':'Refutes delta-matroid and ample/lopsided structure of the whole admissible gauge family. Does not address the D<=0 maximizer hypothesis.'}
(R/'small-certificates.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('shattering_witnesses','outside_assignments_with_a_bad_completion')},indent=2))
