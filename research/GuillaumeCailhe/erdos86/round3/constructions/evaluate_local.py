"""Exact cube evaluator for lower-endpoint weight-phase plus local rules."""
from fractions import Fraction
from math import comb
from pathlib import Path
import json,itertools,time
ROOT=Path(__file__).parent

def residue_tv(N,m):
 counts=[0]*m
 for j in range(N+1):counts[j%m]+=comb(N,j)
 return Fraction(sum(abs(m*c-(1<<N)) for c in counts),2*m*(1<<N))

def evaluate(n,r,m,tables):
 """Tables[i][local_pattern*m+weight_residue], never consults C4 criteria."""
 neighborhoods=[[j for j in range(max(0,i-r),min(n,i+r+1)) if j!=i] for i in range(n)]
 edges=set()
 for i in range(n):
  for x in range(1<<n):
   if (x>>i)&1:continue
   pattern=sum(((x>>j)&1)<<k for k,j in enumerate(neighborhoods[i]))
   if tables[i][pattern*m+x.bit_count()%m]:edges.add((x,i))
 squares=0;first=None
 for i in range(n):
  for j in range(i+1,n):
   for x in range(1<<n):
    if ((x>>i)|(x>>j))&1:continue
    if {(x,i),(x^(1<<j),i),(x,j),(x^(1<<i),j)}<=edges:
     squares+=1
     if first is None:first=[x,x^(1<<i),x^(1<<i)^(1<<j),x^(1<<j)]
 return {'n':n,'r':r,'m':m,'edges':len(edges),'cube_edges':n*(1<<(n-1)),
         'density':str(Fraction(len(edges),n*(1<<(n-1)))),'C4_count':squares,'first_C4':first}

def r0_tables(masks,n):return [[bool(mask>>k&1) for k in range(2)] for mask in masks]

if __name__=='__main__':
 start=time.monotonic();examples=[]
 for n in [3,4,6,8]:
  tables=r0_tables([3]+[1]*(n-1),n);row=evaluate(n,0,2,tables)
  assert row['C4_count']==0 and Fraction(row['density'])==Fraction(n+1,2*n)
  examples.append({'kind':'one_exception_exact_bound',**row})
  tables=r0_tables([3]+[1]*(n-2)+[3],n);row=evaluate(n,0,2,tables)
  assert row['C4_count']>0;examples.append({'kind':'two_remote_double_directions_invalid',**row})
 # Exhaustive small rule families, using only direct graph tests for acceptance.
 exhaustive=[]
 for n in range(2,6):
  best=Fraction(0);valid=0;arg=None
  for masks in itertools.product(range(4),repeat=n):
   row=evaluate(n,0,2,r0_tables(masks,n))
   if not row['C4_count']:
    valid+=1
    if Fraction(row['density'])>best:best=Fraction(row['density']);arg=masks
  assert best==Fraction(n+1,2*n)
  exhaustive.append({'n':n,'rules':4**n,'valid':valid,'best_density':str(best),'best_masks':arg})
 bounds=[]
 for r,m,n in [(0,2,100),(1,2,100),(2,3,100),(4,4,100),(4,4,1000),(2,5,1000)]:
  assert n>=4*r+m+1
  delta=residue_tv(n-1-2*r,m);bound=Fraction(1,2)+Fraction(2*r+1,2*n)+delta
  bounds.append({'n':n,'r':r,'m':m,'exact_TV':str(delta),'bound':str(bound),'bound_decimal_for_display':float(bound)})
 result={'examples':examples,'exhaustive_r0':exhaustive,'finite_n_bounds':bounds,'seconds':round(time.monotonic()-start,3),'scope':'Direct C4 tests and exact rational finite-n bounds; no general conjecture solved.'}
 (ROOT/'local-evaluation.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
