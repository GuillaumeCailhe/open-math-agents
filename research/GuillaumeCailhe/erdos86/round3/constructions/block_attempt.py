"""Exact finite-gadget construction and direct C4 tests; no ILP solver."""
from pathlib import Path
from fractions import Fraction
import itertools,json,time
r=Path(__file__).parent;start=time.monotonic()
local_edges=[(x,i) for i in range(3) for x in range(8) if not (x>>i)&1]
index={e:j for j,e in enumerate(local_edges)}
faces=[]
for i in range(3):
 for j in range(i+1,3):
  for x in range(8):
   if ((x>>i)|(x>>j))&1:continue
   faces.append(sum(1<<index[e] for e in [(x,i),(x^1<<j,i),(x,j),(x^1<<i,j)]))
best=[];best_size=0;valid=0
for mask in range(1<<12):
 if all(mask&face!=face for face in faces):
  valid+=1
  if mask.bit_count()>best_size:best_size=mask.bit_count();best=[mask]
  elif mask.bit_count()==best_size:best.append(mask)
assert best_size==9
gadget={e for j,e in enumerate(local_edges) if best[0]>>j&1}
def keep(x,i,n):
 block=i//3;offset=3*block;local=(x>>offset)&7;direction=i%3
 if block==0:return (local,direction) in gadget
 outside_parity=(x.bit_count()-local.bit_count())&1
 # Partition local cube edges by the parity of their lower endpoint's weight.
 return (local.bit_count()&1)==outside_parity
rows=[]
for n in [3,4,5,6,7,9,12]:
 edges={(x,i) for i in range(n) for x in range(1<<n) if not (x>>i)&1 and keep(x,i,n)}
 count=0
 for i in range(n):
  for j in range(i+1,n):
   for x in range(1<<n):
    if ((x>>i)|(x>>j))&1:continue
    if {(x,i),(x^1<<j,i),(x,j),(x^1<<i,j)}<=edges:count+=1
 density=Fraction(len(edges),n*(1<<(n-1)))
 assert count==0 and density==Fraction(1,2)+Fraction(3,4*n)
 rows.append({'n':n,'edges':len(edges),'cube_edges':n*(1<<(n-1)),'density':str(density),'excess_above_half':str(density-Fraction(1,2)),'C4_count':count})
out={'Q3_rules_examined':1<<12,'Q3_C4free_graphs':valid,'Q3_max_edges':best_size,'Q3_maximizers':len(best),'gadget_edges':sorted(gadget),'family':'One exceptional 3-bit block retaining fixed Q3 gadget; all other directions retain even lower-endpoint weight','all_n_formula':'1/2+3/(4n), every n>=3','direct_checks':rows,'seconds':round(time.monotonic()-start,3),'counterexample_to_Erdos86':False,'reason':'Excess tends to zero; fixed positive epsilon not achieved.'}
(r/'block-evaluation.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
