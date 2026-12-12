"""Exact all-vertex-subset switching orbit of the Q4 counterexample."""
from pathlib import Path
import json,itertools,time
root=Path(__file__).parent
n=4;edges=[(x,x^(1<<i)) for x in range(16) for i in range(4) if not x>>i&1]
ix={frozenset(e):j for j,e in enumerate(edges)};faces=[]
for i,j in itertools.combinations(range(n),2):
 for x in range(16):
  if x&((1<<i)|(1<<j)):continue
  a=x^(1<<i);b=x^(1<<j);c=a^(1<<j)
  f=[ix[frozenset(e)] for e in ((x,a),(a,c),(c,b),(b,x))]
  faces.append((sum(1<<e for e in f),sum(1<<f[k] for k in (0,2)),sum(1<<f[k] for k in (1,3))))
r=json.loads((root/'D-lemma-results.json').read_text())[0];kept=set(map(frozenset,r['kept_edges']))
original=sum((frozenset(e) in kept)<<i for i,e in enumerate(edges));incident=[sum((v in e)<<i for i,e in enumerate(edges)) for v in range(16)]
best=-1;witnesses=[];valid=0;start=time.monotonic()
# Anchor gauge at vertex0; complementing all signs gives the same cut.
for s in range(1<<15):
 cut=0
 for v in range(1,16):
  if s>>(v-1)&1:cut^=incident[v]
 mask=original^cut
 if any(mask&f==f for f,a,b in faces):continue
 valid+=1;e=mask.bit_count()
 if e>best:best=e;witnesses=[]
 if e==best:
  D=sum((mask&f==0)-(mask&f in (a,b)) for f,a,b in faces)
  witnesses.append((s,mask,D))
result={'all_cuts_checked':1<<15,'legal_gauges':valid,'exact_maximum_edges_in_orbit':best,'maximizer_D_values':sorted(set(w[2] for w in witnesses)), 'first_maximizer':witnesses[0],'seconds':time.monotonic()-start,'scope':'All cuts in one finite Q4 graph orbit only; not a general bound.'}
(root/'switch-orbit-results.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
