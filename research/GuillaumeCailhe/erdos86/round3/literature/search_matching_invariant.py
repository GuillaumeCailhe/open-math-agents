"""Bounded pure-lift experiments; finite results do not certify a limiting gain."""
import random,json,time
from fractions import Fraction as F
from pathlib import Path
from check_lifting import cube,squarefree,independent

def prior_classes(n, g):
 flags={};parities=[]
 for a,b in cube(n):
  i=(a^b).bit_length()-1
  key=((a&((1<<i)-1)).bit_count(),(a>>(i+1)).bit_count())
  flags.setdefault(key,set()).add(int((a,b) in g))
 for i in range(n):
  for j in range(i+1,n):
   vals=set()
   for x in range(1<<n):
    if x>>i&1 or x>>j&1:continue
    es=[(x,x^(1<<i)),(x,x^(1<<j)),(x^(1<<j),x^(1<<j)^(1<<i)),(x^(1<<i),x^(1<<i)^(1<<j))]
    vals.add(sum(tuple(sorted(e)) in g for e in es)%2)
   parities.append(len(vals)==1)
 return all(parities),all(len(v)==1 for v in flags.values())

def gaugeable(n,g):
 adj={v:[] for v in range(1<<n)}
 for a,b in g:
  i=(a^b).bit_length()-1;s=(-1)**((a&((1<<i)-1)).bit_count()%2)
  adj[a].append((b,s));adj[b].append((a,s))
 val={}
 for v in adj:
  if v in val:continue
  val[v]=1;todo=[v]
  for x in todo:
   for y,s in adj[x]:
    if y in val:
     if val[y]!=s*val[x]:return False
    else:val[y]=s*val[x];todo.append(y)
 return True

def maps(n,rng):
 ident=list(range(n));perms=[ident,list(reversed(ident)),ident[1:]+ident[:1]]
 out=[]
 for p in perms:
  for flip in [0,(1<<n)-1]+[1<<i for i in range(n)]:out.append((p,flip))
 for _ in range(8):
  p=ident.copy();rng.shuffle(p);out.append((p,rng.randrange(1<<n)))
 return out

def main():
 rng=random.Random(8612122027);rows=[];start=time.monotonic()
 for trial in range(3):
  # Require direct witnesses outside BOTH earlier excluded rule classes.
  candidates=[]
  for _ in range(30):
   es=list(cube(4));rng.shuffle(es);g=set()
   for e in es:
    g.add(e)
    if not squarefree(4,g):g.remove(e)
   if not gaugeable(4,g) and prior_classes(4,g)==(False,False):candidates.append(g)
  assert candidates
  g=max(candidates,key=len)
  seed_edges=sorted(g)
  for n in range(4,11):
   best=None;searched=0
   for p,flip in maps(n,rng):
    def auto(v):return flip^sum(((v>>i)&1)<<p[i] for i in range(n))
    h={tuple(sorted((auto(a),auto(b)))) for a,b in g}
    inter=g&h;I=independent(n,inter);searched+=1
    if best is None or len(I)>len(best[0]):best=(I,h,inter,p,flip)
   I,h,inter,p,flip=best;V=1<<n
   deg=[0]*V
   for a,b in inter:deg[a]+=1;deg[b]+=1
   mean=F(2*len(inter),V);delta=F(len(I),V)-F(1,2)
   bound=F(sum(abs(F(d)-mean) for d in deg),2*V*mean) if mean else F(1,2)
   assert delta<=bound
   before=F(len(g),n*(1<<(n-1)))
   lift=g|{(a+V,b+V) for a,b in h}|{(v,v+V) for v in I}
   assert squarefree(n+1,lift)
   assert not gaugeable(n+1,lift), 'A non-gaugeable slice remains in the lift'
   reflected={tuple(sorted((a^V,b^V))) for a,b in lift}
   assert len(independent(n+1,lift&reflected))==V
   rows.append({'trial':trial,'n':n,'seed_Q4_edges':seed_edges if n==4 else None,'seed_outside_both_prior_classes':True,'edges_before':len(g),'density_before':str(before),'automorphisms':searched,'best_alpha':len(I),'delta':str(delta),'intersection_mean_degree':str(mean),'intersection_degree_L1_bound':str(bound),'best_permutation':p,'best_flip':flip,'edges_after':len(lift),'density_after':str(F(len(lift),(n+1)*V))})
   g=lift
 out={'seed':8612122027,'rows':rows,'seconds':time.monotonic()-start,'scope':'Three finite chains only, no limit or invariant proved'}
 pth=Path(__file__).with_name('matching-experiments.json');pth.write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
if __name__=='__main__':main()
