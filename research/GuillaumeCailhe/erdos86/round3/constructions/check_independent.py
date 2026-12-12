"""Independent combinatorial checks; does not import either constructor/evaluator."""
from pathlib import Path
from collections import Counter
from math import comb
from fractions import Fraction
import itertools,json,time
r=Path(__file__).parent;start=time.monotonic();source=json.loads((r/'block-evaluation.json').read_text());gadget={tuple(e) for e in source['gadget_edges']};rows=[]
for n in [3,4,5,6,7,9,12]:
 adj=[set() for _ in range(1<<n)]
 for x in range(1<<n):
  for j in range(n):
   if x>>j&1:continue
   offset=3*(j//3);word=(x>>offset)&7
   retained=(word,j%3) in gadget if offset==0 else ((x.bit_count()-word.bit_count())%2==word.bit_count()%2)
   if retained:y=x+(1<<j);adj[x].add(y);adj[y].add(x)
 pairs=Counter()
 for neighbors in adj:
  for a,b in itertools.combinations(sorted(neighbors),2):pairs[(a,b)]+=1
 assert max(pairs.values(),default=0)<=1
 E=sum(map(len,adj))//2;rho=Fraction(E,n*(1<<(n-1)));assert rho==Fraction(1,2)+Fraction(3,4*n)
 rows.append({'n':n,'edges':E,'density':str(rho),'max_common_neighbors':max(pairs.values(),default=0),'C4free':True})
cycle_inequalities=0
for m in range(2,13):
 for mask in range(1<<m):
  a=mask.bit_count();b=sum((mask>>k&1)*(mask>>((k+1)%m)&1) for k in range(m));assert 2*a<=m+b and a<=m//2+b;cycle_inequalities+=1
binomial_checks=0
for N in range(1,13):
 for m in range(2,7):
  direct=Counter(x.bit_count()%m for x in range(1<<N));computed=[sum(comb(N,j) for j in range(s,N+1,m)) for s in range(m)]
  assert all(direct[s]==computed[s] for s in range(m));binomial_checks+=1
witnesses=[]
for n,radius,m,i,j in [(8,1,3,1,6),(13,2,4,2,10)]:
 A=[k for k in range(max(0,i-radius),min(n,i+radius+1)) if k!=i];B=[k for k in range(max(0,j-radius),min(n,j+radius+1)) if k!=j]
 assert set(A).isdisjoint(B) and i not in B and j not in A
 for k in range(m):
  for pa in range(1<<len(A)):
   for pb in range(1<<len(B)):
    x=sum(((pa>>z)&1)<<a for z,a in enumerate(A))+sum(((pb>>z)&1)<<b for z,b in enumerate(B));free=[v for v in range(n) if v not in set(A+B+[i,j])]
    t=next(t for t in range(len(free)+1) if (x.bit_count()+t)%m==k)
    x+=sum(1<<v for v in free[:t]);assert x.bit_count()%m==k and not(x>>i&1) and not(x>>j&1)
    # Build precisely the two double-phase patterns and test the four actual edges.
    def edge(y,direction):
     local=A if direction==i else B;pattern=pa if direction==i else pb
     return sum(((y>>a)&1)<<z for z,a in enumerate(local))==pattern and y.bit_count()%m in [k,(k+1)%m]
    assert edge(x,i) and edge(x^(1<<j),i) and edge(x,j) and edge(x^(1<<i),j)
    if pa==0 and pb==0:witnesses.append({'n':n,'r':radius,'m':m,'phase':k,'cycle':[x,x^(1<<i),x^(1<<i)^(1<<j),x^(1<<j)]})
out={'block_checks':rows,'cyclic_binary_inequalities_checked':cycle_inequalities,'binomial_residue_checks':binomial_checks,'remote_pattern_witnesses':witnesses,'seconds':round(time.monotonic()-start,3),'scope':'Finite exact checks supporting restricted-family proofs; no proof of general Erdos86.'}
(r/'independent-check.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='remote_pattern_witnesses'},indent=2))
