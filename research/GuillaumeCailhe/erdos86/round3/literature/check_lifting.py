"""Check the slice-gluing bridge on small examples, independently of source code."""
import itertools,random,json
from fractions import Fraction
from pathlib import Path

def cube(n):
 return {(x,x^(1<<i)) for x in range(1<<n) for i in range(n) if not x>>i&1}
def squarefree(n,es):
 return all(not all(tuple(sorted(e)) in es for e in [(x,x^(1<<i)),(x,x^(1<<j)),(x^(1<<i),x^(1<<i)^(1<<j)),(x^(1<<j),x^(1<<i)^(1<<j))]) for i in range(n) for j in range(i+1,n) for x in range(1<<n) if not x>>i&1 and not x>>j&1)
def independent(n,edges):
 left=[v for v in range(1<<n) if v.bit_count()%2==0]
 adj={v:[] for v in left}
 for a,b in edges:
  if a not in adj:a,b=b,a
  adj[a].append(b)
 match={}
 def aug(v,seen):
  for w in adj[v]:
   if w in seen:continue
   seen.add(w)
   if w not in match or aug(match[w],seen):match[w]=v;return True
  return False
 for v in left:aug(v,set())
 rev={v:w for w,v in match.items()};zl=set(left)-set(rev);zr=set();todo=list(zl)
 while todo:
  v=todo.pop()
  for w in adj[v]:
   if rev.get(v)==w or w in zr:continue
   zr.add(w)
   if w in match and match[w] not in zl:zl.add(match[w]);todo.append(match[w])
 cover=(set(left)-zl)|zr
 ans=set(range(1<<n))-cover
 assert len(ans)==2**n-len(match)
 assert all(not {a,b}<=ans for a,b in edges)
 return ans
def main():
 rng=random.Random(8612122026);checks=0
 for n in range(2,7):
  for _ in range(20):
   edges=list(cube(n));rng.shuffle(edges);g=set()
   for e in edges:
    g.add(e)
    if not squarefree(n,g):g.remove(e)
   perm=list(range(n));rng.shuffle(perm);flip=rng.randrange(1<<n)
   def auto(v):return flip^sum(((v>>i)&1)<<perm[i] for i in range(n))
   h={tuple(sorted((auto(a),auto(b)))) for a,b in g}
   ind=independent(n,g&h)
   lift=g|{(a+2**n,b+2**n) for a,b in h}|{(v,v+2**n) for v in ind}
   assert squarefree(n+1,lift)
   assert len(lift)==2*len(g)+len(ind)
   # Maximum I is essential: this checks the new-coordinate reflection lemma.
   reflected={tuple(sorted((a^(1<<n),b^(1<<n)))) for a,b in lift}
   reflection_intersection=lift&reflected
   assert len(independent(n+1,reflection_intersection))==1<<n
   assert len(independent(n+1,lift))==1<<n
   before=Fraction(len(g),2**(n-1))-Fraction(n,2)
   after=Fraction(len(lift),2**n)-Fraction(n+1,2)
   assert after-before==Fraction(len(ind),2**n)-Fraction(1,2)
   checks+=1
 # Cartesian-product obstruction, every Q2 subgraph pair.
 edges=list(cube(2));gs=[{e for i,e in enumerate(edges) if mask>>i&1} for mask in range(15)]
 product_checks=0
 for g,h in itertools.product(gs,repeat=2):
  prod={(a+4*y,b+4*y) for a,b in g for y in range(4)}|{(x+4*a,x+4*b) for a,b in h for x in range(4)}
  assert squarefree(4,prod)==(not g or not h)
  product_checks+=1
 out={'slice_gluings':checks,'new_coordinate_reflection_perfect_matching_checks':checks,'lift_perfect_matching_checks':checks,'product_obstruction_checks':product_checks,'exact_fraction_identities':'pass','seed':8612122026}
 p=Path(__file__).with_name('checks.json');p.write_text(json.dumps(out,indent=2));print(p.read_text())
if __name__=='__main__':main()
