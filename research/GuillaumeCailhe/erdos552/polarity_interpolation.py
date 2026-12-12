"""Exact cut-capacity obstruction to bounded-repair polarity interpolation."""
from pathlib import Path
from math import isqrt
import json,random,time,ctypes
try:ctypes.windll.kernel32.SetPriorityClass(ctypes.c_void_p(-1),0x4000)
except Exception:pass
r=Path(__file__).parent
def L(d):return d*d-d+1
def reiman_edges(s):return 0 if s==0 else (s+isqrt(s*s*(4*s-3)))//4
def ceildiv(a,b):return -(-a//b)
def necessary_repair(q,d,n):
 N=q*q+q+1;s=N-n;t=q-d
 assert n>0 and 0<=s<=N
 return max(0,ceildiv(q*s-2*reiman_edges(s),n)-t-1)
def uniform_range_bound(q,t,C):
 d=q-t;N=q*q+q+1;target=L(d)+C*d;smax=N-L(d);smin=max(0,N-target)
 root=isqrt(smax);root+=root*root<smax
 coefficient=max(0,q-root-1)
 return max(0,ceildiv(smin*coefficient,target)-t-1)
def polarity(q):
 pts=[(1,a,b) for a in range(q) for b in range(q)]+[(0,1,a) for a in range(q)]+[(0,0,1)]
 adj=[set() for _ in pts]
 for i,p in enumerate(pts):
  for j in range(i+1,len(pts)):
   if sum(x*y for x,y in zip(p,pts[j]))%q==0:adj[i].add(j);adj[j].add(i)
 assert len(pts)==q*q+q+1 and all(len(x) in [q,q+1] for x in adj)
 check_c4(adj,set(range(len(pts))))
 return adj
def check_c4(adj,vertices):
 pairs={}
 for u in vertices:
  neighbors=sorted(adj[u]&vertices)
  for i,v in enumerate(neighbors):
   for w in neighbors[i+1:]:
    key=(v,w);assert key not in pairs; pairs[key]=u
def trial(q,adj,deleted,budget,rng):
 N=len(adj);S=set(deleted);T=set(range(N))-S;n=len(T)
 H=[set(adj[u]&T) if u in T else set() for u in range(N)];added=[0]*N
 # Optional bounded repairs, accepted only if the actual resulting graph stays C4-free.
 attempts=0;vertices=list(T)
 if budget:
  for _ in range(80):
   u,v=rng.sample(vertices,2);attempts+=1
   if v in H[u] or added[u]>=budget or added[v]>=budget:continue
   if any(H[a]&H[v] for a in H[u]):continue
   H[u].add(v);H[v].add(u);added[u]+=1;added[v]+=1
 check_c4(H,T)
 d=min(len(H[u]) for u in T);d=min(d,q);t=q-d;a=max(added)
 if d>=1:assert n>=L(d)
 eS=sum(len(adj[u]&S) for u in S)//2;cut=sum(len(adj[u]&T) for u in S)
 assert eS<=reiman_edges(len(S))
 assert cut==sum(len(adj[u]) for u in S)-2*eS
 assert q*len(S)-2*reiman_edges(len(S))<=cut<=(t+a+1)*n
 assert a>=necessary_repair(q,d,n)
 return {'q':q,'d':d,'deleted':len(S),'remaining':n,'repair_budget':budget,'actual_added_degree':a,'necessary_added_degree':necessary_repair(q,d,n),'edges_inside_deleted':eS,'cut':cut,'C4free':True}
if __name__=='__main__':
 start=time.monotonic();rng=random.Random(5522026);tests=[]
 for q in [3,5,7,11,13,17]:
  adj=polarity(q);N=len(adj)
  for i in range(80):
   s=rng.randrange(0,min(N-2,5*q)+1);S=rng.sample(range(N),s);tests.append(trial(q,adj,S,i%3,rng))
 asym=[]
 for q in [1009,10007,100003,1000003,10000019,100000007]:
  t=isqrt(q);C=10;d=q-t;n=L(d)+C*d
  asym.append({'q_parameter':q,'d':d,'t':t,'C':C,'target_order':n,'necessary_repair_at_target':necessary_repair(q,d,n),'uniform_repair_lower_bound_all_target_orders':uniform_range_bound(q,t,C),'scope':'Exact integer necessary condition; does not claim q is prime or construct this large graph.'})
 out={'trials':len(tests),'all_passed':True,'tests':tests,'asymptotic_examples':asym,'seconds':round(time.monotonic()-start,3),'source':'All trial graphs constructed directly from projective orthogonality over the listed prime fields.','scope':'Barrier for deletion plus bounded-degree edge repairs of polarity seeds, not a bound for all C4-free graphs.'}
 (r/'interpolation-results.json').write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps({'trials':len(tests),'all_passed':True,'seconds':out['seconds'],'asymptotic_examples':asym},indent=2))
