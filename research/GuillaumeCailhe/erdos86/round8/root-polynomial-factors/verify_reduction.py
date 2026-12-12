"""Bounded exact regression for control-color orientation and fibre identities."""
from pathlib import Path
import ctypes,itertools,json,os,random
if os.name=='nt':
 from ctypes import wintypes
 w=ctypes.WinDLL('kernel32');w.GetCurrentProcess.restype=wintypes.HANDLE;h=w.GetCurrentProcess()
 w.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];assert w.SetPriorityClass(h,0x4000)
 w.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t];assert w.SetProcessAffinityMask(h,1)
rng=random.Random(860008);n=6;m=4;r=3;identities=0;degree_checks=0
def parity(x):return x.bit_count()&1
def peval(poly,x):return sum(x&mask==mask for mask in poly)&1
def degree(table):
 c=list(table);d=(len(c)-1).bit_length()
 for i in range(d):
  for x in range(len(c)):
   if x>>i&1:c[x]^=c[x^(1<<i)]
 return max((x.bit_count() for x,v in enumerate(c) if v),default=0)
for a,b in itertools.product(range(1<<r),repeat=2):
 factors=[]
 for i in range(m):
  mons=[s for s in range(1<<n) if s.bit_count()<=2 and not s>>i&1]
  quads=[[s for s in mons if rng.randrange(2)] for _ in range(r)]
  controls=[]
  for j in range(r):
   mask=(((1<<i)-1) if b>>j&1 else 0)^((((1<<m)-1)^((1<<(i+1))-1)) if a>>j&1 else 0)
   mask^=rng.randrange(4)<<m
   controls.append((mask,rng.randrange(2)))
  truth=rng.randrange(1<<(1<<r));factors.append((quads,controls,truth))
 for outside in range(1<<(n-m)):
  for i,(quads,controls,truth) in enumerate(factors):
   constants=[parity(mask&(outside<<m))^c for mask,c in controls]
   At=[];Bt=[];Dt=[]
   for z in range(1<<m):
    x=z|(outside<<m);P=parity(z&((1<<i)-1));S=parity(z&(((1<<m)-1)^((1<<(i+1))-1)))
    vals=[peval(Q,x) for Q in quads]
    cidx=sum((constants[j]^((b>>j&1)*P)^((a>>j&1)*S))<<j for j in range(r))
    cv=[parity(mask&x)^c for mask,c in controls];assert cidx==sum(v<<j for j,v in enumerate(cv))
    original=(sum(cv[j]*vals[j] for j in range(r))&1)^((truth>>cidx)&1)
    A=(sum(constants[j]*vals[j] for j in range(r))&1)^((truth>>cidx)&1)
    B=sum((b>>j&1)*vals[j] for j in range(r))&1
    D=sum((a>>j&1)*vals[j] for j in range(r))&1
    assert original==A^(P*B)^(S*D)
    At.append(A);Bt.append(B);Dt.append(D);identities+=1
   for table in (At,Bt,Dt):
    assert degree(table)<=2
    assert all(table[z]==table[z^(1<<i)] for z in range(1<<m));degree_checks+=1
out={'status':'PASS','cross_vector_patterns':64,'fibre_identities':identities,'quadratic_degree_and_own_invariance_checks':degree_checks,'scope':'Exact algebraic restriction checks; no C4-free two-gate half-density claim.'}
Path(__file__).with_name('reduction-checks.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
print(json.dumps(out))
