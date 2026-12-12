"""Exact rational regression checks for the separate all-dimensional proof."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations,product
import json,random,os,ctypes,time,hashlib
if os.name=='nt':
 from ctypes import wintypes
 w=ctypes.WinDLL('kernel32');w.GetCurrentProcess.restype=wintypes.HANDLE;h=w.GetCurrentProcess()
 w.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];assert w.SetPriorityClass(h,0x4000)
 w.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t];assert w.SetProcessAffinityMask(h,1)
R=Path(__file__).parent;start=time.monotonic()
def span(vectors):
 s={0}
 for v in vectors:s|={x^v for x in s}
 return frozenset(s)
def dim(v):return len(v).bit_length()-1
def spaces(n):
 out=[frozenset({0})];seen=set(out)
 for s in out:
  for a in range(1<<n):
   v=span(set(s)|{a})
   if v not in seen:seen.add(v);out.append(v)
 return out
def dot(a,x):return (a&x).bit_count()%2
def project_round(signs,V):
 groups={}
 for x in range(len(signs)):groups.setdefault(tuple(dot(a,x) for a in sorted(V)),[]).append(x)
 rounded=[0]*len(signs);loss=F(0)
 for xs in groups.values():
  mean=F(sum(signs[x] for x in xs),len(xs));loss+=F(len(xs),len(signs))*(1-mean*mean)
  for x in xs:rounded[x]=1 if mean>=0 else -1
 error=F(sum(a!=b for a,b in zip(signs,rounded)),len(signs))
 assert error<=loss/2
 return rounded,error,loss
entropy_checks=0
for n in range(4):
 N=1<<n
 for code in range(1<<N):
  h=[1 if code>>x&1 else -1 for x in range(N)]
  coeff=[sum(v*(-1 if dot(a,x) else 1) for x,v in enumerate(h)) for a in range(N)]
  weights=[F(c*c,N*N) for c in coeff];assert sum(weights)==1
  C=F(0)
  for p in weights:
   if p:
    k=0
    while (1<<k)*p<1:k+=1
    C+=p*k # exact upper entropy, avoids numerical logarithms
  for k in range(1,7):
   heavy=[a for a,p in enumerate(weights) if p>=F(1,1<<k)]
   V=span(heavy);tail=sum((p for p in weights if p<F(1,1<<k)),F(0))
   assert len(heavy)<=1<<k and tail<=C/k
   g,error,loss=project_round(h,V)
   assert loss<=tail and error<=tail/2
   entropy_checks+=1
# Direct graphs and approximate parity factors in Q3.
n=3;N=8;edges=[(i,x) for i in range(n) for x in range(N) if not x>>i&1]
index={e:j for j,e in enumerate(edges)};squares=[]
for i,j in combinations(range(n),2):
 for x in range(N):
  if x&((1<<i)|(1<<j)):continue
  squares.append(sum(1<<index[e] for e in [(i,x),(i,x^(1<<j)),(j,x),(j,x^(1<<i))]))
legal=[m for m in range(1<<len(edges)) if all(m&s!=s for s in squares)];assert len(legal)==2902
rng=random.Random(86061);extremal=next(mask for mask in legal if mask.bit_count()==9)
chosen=[0,extremal]+rng.sample([mask for mask in legal if mask not in (0,extremal)],62)
allV=spaces(n);allowed={i:[v for v in allV if all(not a>>i&1 for a in v)] for i in range(n)}
robust=pairchecks=0
for mask in chosen:
 fs=[[int(bool(mask>>index[i,x&~(1<<i)]&1)) for x in range(N)] for i in range(n)]
 options={}
 for i in range(n):
  options[i]=[]
  for V in allowed[i]:
   g,error,_=project_round([2*v-1 for v in fs[i]],V)
   gs=[int(x==1) for x in g];assert all(gs[x]==gs[x^(1<<i)] for x in range(N))
   options[i].append((V,gs,error))
 for m in (2,3):
  for inds in combinations(range(n),m):
   for selected in product(*(options[i] for i in inds)):
    Vs=[v[0] for v in selected];U=frozenset.intersection(*Vs)
    total=span(a for V in Vs for a in V)
    if dim(total)!=dim(U)+sum(dim(V)-dim(U) for V in Vs):continue
    assert all(not a&sum(1<<i for i in inds) for a in U)
    groups={}
    for x in range(N):groups.setdefault(tuple(dot(a,x) for a in sorted(U)),[]).append(x)
    errors=[v[2] for v in selected];eta=max(errors);t=F(0);aa={pair:F(0) for pair in combinations(range(m),2)}
    for xs in groups.values():
     ai=[max(F(0),2*F(sum(v[1][x] for x in xs),len(xs))-1) for v in selected]
     t+=F(len(xs),N)*sum(ai)
     for a,b in combinations(range(m),2):
      gi,gj=selected[a][1],selected[b][1];i,j=inds[a],inds[b]
      A={x for x in xs if gi[x] and gi[x^(1<<j)]};B={x for x in xs if gj[x] and gj[x^(1<<i)]}
      assert len(A&B)*len(xs)==len(A)*len(B)
      aa[a,b]+=F(len(xs),N)*ai[a]*ai[b]
    for a,b in combinations(range(m),2):assert aa[a,b]<=2*(errors[a]+errors[b]);pairchecks+=1
    assert t*t<=t+4*(m-1)*sum(errors)
    density=F(sum(sum(fs[i]) for i in inds),m*N)
    remainder=density-F(1,2)-F(1,2*m)-eta
    if remainder>0:assert remainder*remainder<=eta
    robust+=1
witnesses=[]
for n in range(3,8):
 N=1<<n;rho=n-1 if n%2 else n-2
 def vertex_phase(x):
  k=x.bit_count();return k*(k-1)*(k-2)//6%2
 hs=[];retained=0
 for i in range(n):
  h=[1-2*(((x&((1<<i)-1)).bit_count()%2)^vertex_phase(x)^vertex_phase(x^(1<<i))) for x in range(N)]
  assert all(h[x]==h[x^(1<<i)] for x in range(N))
  coeff=[sum(v*(-1 if dot(a,x) else 1) for x,v in enumerate(h)) for a in range(N)]
  nz=[c for c in coeff if c]
  assert len(nz)==1<<rho and all(c*c*(1<<rho)==N*N for c in nz)
  retained+=sum(v==1 for v in h)//2;hs.append(h)
 for i,j in combinations(range(n),2):
  assert all(hs[i][x]*hs[i][x^(1<<j)]*hs[j][x]*hs[j][x^(1<<i)]==-1 for x in range(N))
 total=n*N//2;assert (2*retained-total)**2*(1<<rho)<=total*total
 witnesses.append({'n':n,'edge_fourier_entropy':rho,'retained_edges':retained,'all_square_curvatures':-1})
out={'status':'PASS','q3_c4free_catalogue':len(legal),'selected_graphs':len(chosen),
 'entropy_projection_checks':entropy_checks,'robust_sunflower_checks':robust,
 'pair_error_bounds':pairchecks,'high_entropy_admissible_gauges':witnesses,'seconds':time.monotonic()-start,
 'source_raw_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'scope':'Small exact regression; no unrestricted entropy hypothesis or proof of Erdős86.'}
(R/'checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
