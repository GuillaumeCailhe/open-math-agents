"""All 4096 Q3 graphs grouped by exact anchored gauge orbit."""
from itertools import combinations
from pathlib import Path
import json,time
start=time.monotonic();n=3;V=1<<n
edges=[(v,v^(1<<i)) for v in range(V) for i in range(n) if not v>>i&1]
ix={frozenset(e):i for i,e in enumerate(edges)}
faces=[]
for i,j in combinations(range(n),2):
    for v in range(V):
        if v&((1<<i)|(1<<j)):continue
        x=v^(1<<i);y=v^(1<<j);z=x^(1<<j)
        ids=[ix[frozenset(e)] for e in [(v,x),(x,z),(z,y),(y,v)]]
        faces.append((sum(1<<e for e in ids),sum(1<<ids[s] for s in (0,2)),sum(1<<ids[s] for s in (1,3))))
incident=[sum((v in e)<<i for i,e in enumerate(edges)) for v in range(V)]
def canonical(mask):
    gauge=[0]*V
    for v in range(1,V):
        p=v^(v&-v);edge=ix[frozenset((p,v))]
        gauge[v]=gauge[p]^((mask>>edge)&1)
    cut=0
    for v in range(V):
        if gauge[v]:cut^=incident[v]
    return mask^cut
orbits={}
for mask in range(1<<len(edges)):
    key=canonical(mask);r=orbits.setdefault(key,{'canonical_mask':key,'graphs':0,'legal':0,'max_edges':-1,'min_D_at_max':None,'max_D_at_max':None,'maximizers':[]})
    r['graphs']+=1
    if any(mask&f==f for f,a,b in faces):continue
    r['legal']+=1;e=mask.bit_count();D=sum((mask&f==0)-(mask&f in (a,b)) for f,a,b in faces)
    if e>r['max_edges']:r.update(max_edges=e,min_D_at_max=D,max_D_at_max=D,maximizers=[mask])
    elif e==r['max_edges']:
        r['min_D_at_max']=min(r['min_D_at_max'],D);r['max_D_at_max']=max(r['max_D_at_max'],D);r['maximizers'].append(mask)
assert len(orbits)==32 and all(r['graphs']==128 for r in orbits.values())
counter=[r for r in orbits.values() if r['legal'] and r['min_D_at_max']>0]
out={'all_graphs':4096,'orbits':32,'gauges_per_orbit':128,'C4free_graphs':sum(r['legal'] for r in orbits.values()),
     'counterexample_orbits':counter,'largest_minimum_D_among_maximizers':max(r['min_D_at_max'] for r in orbits.values()),
     'seconds':round(time.monotonic()-start,3),'data':list(orbits.values()),
     'scope':'Complete Q3 test of existence of D<=0 at orbit-maximum edge count; no general theorem.'}
Path(__file__).with_name('q3-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='data'},indent=2))
