"""Exact bounded tests for factor elimination, affine terms and rank loss."""
from pathlib import Path
import ctypes,hashlib,itertools,json,os,random
from fractions import Fraction as F
if os.name=='nt':
 from ctypes import wintypes
 w=ctypes.WinDLL('kernel32');w.GetCurrentProcess.restype=wintypes.HANDLE;h=w.GetCurrentProcess()
 w.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];assert w.SetPriorityClass(h,0x4000)
 w.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t];assert w.SetProcessAffinityMask(h,1)
def rank(vs):
 piv={}
 for x in vs:
  while x:
   p=x.bit_length()-1
   if p in piv:x^=piv[p]
   else:piv[p]=x;break
 return len(piv)
def basis(vs):
 out=[]
 for v in vs:
  if rank(out+[v])>len(out):out.append(v)
 return out
def pr(v,x):return (v&x).bit_count()&1
def polar(table):
 n=(len(table)-1).bit_length()
 return rank([sum((table[(1<<i)^(1<<j)]^table[1<<i]^table[1<<j]^table[0])<<j for j in range(n)) for i in range(n)])
def affine_points(points):
 origin=points[0];bs=basis([x^origin for x in points]);ordered=[]
 for mask in range(1<<len(bs)):
  x=origin
  for j,b in enumerate(bs):
   if mask>>j&1:x^=b
  ordered.append(x)
 assert set(ordered)==set(points)
 return ordered
rng=random.Random(860009);n=6;k=3;r=2;own=5
mons=[s for s in range(1<<n) if s.bit_count()<=2 and not s>>own&1]
def quadratic():
 terms=[s for s in mons if rng.randrange(2)]
 return [sum((x&s)==s for s in terms)&1 for x in range(1<<n)]
assignments=0;restrictions=0;balanced=0;constant_cases=0
for trial in range(256):
 Q=[quadratic() for _ in range(k)]
 if trial<4:Q[0]=[trial&1]*(1<<n);Q[1]=Q[2][:]
 lam=rng.randrange(1,1<<k)
 if trial<4:lam=1
 p=next(a for a in range(k) if lam>>a&1)
 low=[sum(Q[a][x] for a in range(k) if lam>>a&1)&1 for x in range(1<<n)]
 s=polar(low);R=s+1
 mu=F(sum(1-2*v for v in low),1<<n)
 assert mu==0 or mu*mu==F(1,1<<s)
 balanced+=mu==0;constant_cases+=len(set(low))==1
 supp=[a for a in range(1<<n) if sum((1-2*low[x])*(-1 if pr(a,x) else 1) for x in range(1<<n))]
 W=basis(supp);assert len(W)<=s+1 and all(not v>>own&1 for v in W)
 truth={}
 for x in range(1<<n):
  key=sum(pr(v,x)<<j for j,v in enumerate(W));assert key not in truth or truth[key]==low[x];truth[key]=low[x]
 C=[rng.randrange(1<<own) for _ in range(r)];G=[rng.randrange(2) for _ in range(1<<r)]
 H=[(rng.randrange(1<<r),rng.randrange(2)) for _ in range(k)]
 for x in range(1<<n):
  c=sum(pr(v,x)<<j for j,v in enumerate(C));hv=[pr(a,c)^b for a,b in H]
  old=G[c]^(sum(hv[a]*Q[a][x] for a in range(k))&1)
  new=G[c]^(hv[p]*low[x])^(sum((hv[a]^((lam>>a&1)*hv[p]))*Q[a][x] for a in range(k) if a!=p)&1)
  assert old==new;assignments+=1
 # Current-cube conditioning only: at most two independent linear queries.
 L=basis([rng.randrange(1<<n),rng.randrange(1<<n)])
 for bits in range(1<<len(L)):
  pts=[x for x in range(1<<n) if sum(pr(v,x)<<j for j,v in enumerate(L))==bits]
  ordered=affine_points(pts);res=[low[x] for x in ordered];s_res=polar(res)
  assert s_res>=s-2*len(L)
  mu_res=F(sum(1-2*v for v in res),len(res));assert mu_res==0 or mu_res*mu_res==F(1,1<<s_res)
  restrictions+=1
out={'status':'PASS','factor_eliminations':256,'pointwise_factor_identities':assignments,'rank_loss_and_Gauss_fibres':restrictions,'balanced_low_combinations':balanced,'constant_low_combinations':constant_cases,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'scope':'Bounded algebraic regressions; written proof and imported theorems carry infinite conclusion.'}
Path(__file__).with_name('checks.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
print(json.dumps(out))
