"""Exact characteristic-two family and completion witness; no asymptotic claim beyond formulas."""
from pathlib import Path
from collections import Counter
import json,time,ctypes
try:ctypes.windll.kernel32.SetPriorityClass(ctypes.c_void_p(-1),0x4000)
except Exception:pass
r=Path(__file__).parent
def field(k):
 q=1<<k;poly={1:3,2:7,3:11,4:19}[k]
 def mul(a,b):
  z=0
  while b:
   if b&1:z^=a
   b>>=1;a<<=1
   if a&q:a^=poly
  return z
 def power(a,e):
  z=1
  while e:
   if e&1:z=mul(z,a)
   a=mul(a,a);e>>=1
  return z
 assert all(power(a,q-1)==1 for a in range(1,q))
 return q,mul
def components(adj):
 unseen=set(range(len(adj)));out=[]
 while unseen:
  root=unseen.pop();comp={root};stack=[root]
  while stack:
   u=stack.pop()
   for v in adj[u]:
    if v in unseen:unseen.remove(v);comp.add(v);stack.append(v)
  out.append(sorted(comp))
 return out
def calculate(k):
 q,mul=field(k);pts=[(1,a,b) for a in range(q) for b in range(q)]+[(0,1,a) for a in range(q)]+[(0,0,1)]
 def dot(a,b):
  z=0
  for u,v in zip(a,b):z^=mul(u,v)
  return z
 adj=[set() for _ in pts]
 for i,p in enumerate(pts):
  for j in range(i+1,len(pts)):
   if dot(p,pts[j])==0:adj[i].add(j);adj[j].add(i)
 absolute={i for i,p in enumerate(pts) if dot(p,p)==0};pole=pts.index((1,1,1));assert len(absolute)==q+1 and adj[pole]==absolute and pole not in absolute
 live=[i for i in range(len(pts)) if i not in absolute|{pole}];idx={v:i for i,v in enumerate(live)}
 G=[{idx[w] for w in adj[v] if w in idx} for v in live];n=len(G);assert n==q*q-1 and all(len(a)==q for a in G)
 masks=[sum(1<<v for v in a) for a in G];D=[set() for _ in G]
 for u in range(n):
  for v in range(u+1,n):
   common=(masks[u]&masks[v]).bit_count();assert common<=1
   if common==0:D[u].add(v);D[v].add(u)
 groups=components(D);assert len(groups)==q+1 and all(len(a)==q-1 for a in groups)
 assert all(set(D[v])==set(group)-{v} for group in groups for v in group)
 assert all(len(G[v]&set(group))==(0 if v in group else 1) for v in range(n) for group in groups)
 # Complete using one new point per group and one pole, with loops on the group points.
 N=n+q+2;B=[set(x) for x in G]+[set() for _ in range(q+2)];z=N-1
 for i,group in enumerate(groups):
  a=n+i;B[a]=set(group)|{a,z};B[z].add(a)
  for v in group:B[v].add(a)
 bm=[sum(1<<v for v in a) for a in B]
 assert all(len(a)==q+1 for a in B)
 assert all((u in B[v])==(v in B[u]) for u in range(N) for v in range(N))
 assert all((bm[u]&bm[v]).bit_count()==1 for u in range(N) for v in range(u+1,N))
 return {'q':q,'order':n,'degree':q,'edges':n*q//2,'normalized_excess':f'{q-2}/{q}',
         'deficiency_components':len(groups),'deficiency_clique_size':q-1,'completion_order':N,'completion_row_size':q+1,'completion_distinct_row_intersection':1,'absolute_points':q+1,'C4free':True}
if __name__=='__main__':
 start=time.monotonic();rows=[calculate(k) for k in [1,2,3,4]]
 out={'char2_family':rows,'seconds':round(time.monotonic()-start,3),'scope':'Known-type polarity construction rededuced exactly; no novelty claimed. Shows bounded excess along powers of2, not all degrees.'}
 (r/'deficiency-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
