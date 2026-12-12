"""Independent direct finite checks of the hexagon deletion barrier."""
from pathlib import Path
from itertools import combinations
from collections import Counter
from fractions import Fraction
import json,random,os,ctypes
if os.name=='nt':
 from ctypes import wintypes
 w=ctypes.WinDLL('kernel32');w.GetCurrentProcess.restype=wintypes.HANDLE;h=w.GetCurrentProcess()
 w.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];assert w.SetPriorityClass(h,0x4000)
 w.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t];assert w.SetProcessAffinityMask(h,1)
R=Path(__file__).parent
rng=random.Random(86);results=[]
for n in range(4,10):
 N=1<<n
 edges=[(v,v^(1<<i),i) for v in range(N) for i in range(n) if not (v>>i)&1]
 ix={frozenset((u,v)):j for j,(u,v,i) in enumerate(edges)}
 g=sum(1<<j for j,(u,v,i) in enumerate(edges) if u.bit_count()%2==0)
 assert g.bit_count()==n*(1<<(n-2))
 faces=[]
 for i,j in combinations(range(n),2):
  for v in range(N):
   if v&((1<<i)|(1<<j)):continue
   cycle=(v,v^(1<<i),v^(1<<i)^(1<<j),v^(1<<j))
   ids=[ix[frozenset((cycle[k],cycle[(k+1)%4]))] for k in range(4)]
   mask=sum(1<<z for z in ids);assert (g&mask).bit_count()==2
   assert any((g>>ids[k])&1 and (g>>ids[(k+1)%4])&1 for k in range(4))
   faces.append(mask)
 counts=Counter();hexagons=[]
 for coords in combinations(range(n),3):
  free=sum(1<<i for i in coords)
  for v in range(N):
   if v&free or v.bit_count()%2==0:continue
   vertices=[v^(1<<i) for i in coords]+[v^(1<<i)^(1<<j) for i,j in combinations(coords,2)]
   ids=[ix[frozenset((u,w))] for u,w in combinations(vertices,2) if (u^w).bit_count()==1]
   assert len(ids)==6 and all((g>>z)&1 for z in ids)
   mask=sum(1<<z for z in ids);hexagons.append(mask);counts.update(ids)
 assert len(hexagons)==n*(n-1)*(n-2)//6*(1<<(n-4))
 for z,(u,v,i) in enumerate(edges):
  if (g>>z)&1:
   k=u.bit_count();assert counts[z]==k*(n-1-k)
 maxload=(n-1)**2//4;assert max(counts.values())<=maxload
 bound=(len(hexagons)+maxload-1)//maxload
 assert Fraction(len(hexagons),maxload*len(edges))>=Fraction(1,16)
 # Canonical odd-square signing, negative edges retained; gauge by vertex cuts.
 initial=sum(1<<j for j,(u,v,i) in enumerate(edges) if (u&((1<<i)-1)).bit_count()%2)
 assert all((initial&f).bit_count()%2==1 for f in faces)
 incidents=[sum(1<<j for j,(u,v,i) in enumerate(edges) if a in (u,v)) for a in range(N)]
 tested=0;minimum=len(edges)
 if n==4:
  hmask=initial
  for z in range(1<<(N-1)):
   if z:hmask^=incidents[(z&-z).bit_length()]
   missing=(g&~hmask).bit_count();assert missing>=bound
   assert all((hmask&c).bit_count()%2==1 for c in hexagons)
   minimum=min(minimum,missing);tested+=1
 else:
  for repeat in range(32):
   hmask=initial
   for a in range(1,N):
    if rng.getrandbits(1):hmask^=incidents[a]
   missing=(g&~hmask).bit_count();assert missing>=bound
   assert all((hmask&c).bit_count()%2==1 for c in hexagons)
   minimum=min(minimum,missing);tested+=1
 results.append({'n':n,'cube_edges':len(edges),'G_edges':g.bit_count(),'middle_hexagons':len(hexagons),
  'maximum_edge_load':max(counts.values()),'load_bound':maxload,'deletion_lower_bound':bound,
  'gauges_tested':tested,'all_gauges':n==4,'minimum_missing_observed':minimum})
(R/'checks.json').write_text(json.dumps({'passed':True,'dimensions':results,'scope':'Finite verification of a separately proved all-dimensional barrier; no unrestricted bound.'},indent=2)+'\n')
print(json.dumps(results))
