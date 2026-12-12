"""Standalone exact certificates for Shallit9 structural diagnostics.
No proof of all-orders nonvanishing, no third-party modules, no file writes.
"""
from fractions import Fraction
import time,hashlib
im={1:(1,2),2:(2,3),3:(1,4),4:(3,2)};a=[1]
while len(a)<1024:a=[y for x in a for y in im[x]]
v2=[[0]*1025];units=[[1]*1025];dets=[None];prev=[1]*1025;cur=a
for n in range(1,257):
 vals=[];us=[]
 for d in cur:
  assert d!=0
  v=(abs(d)&-abs(d)).bit_length()-1;vals.append(v);us.append((d>>v)%8)
 v2.append(vals);units.append(us);dets.append(cur)
 if n<256:
  nxt=[]
  for k in range(len(cur)-2):
   q,r=divmod(cur[k]*cur[k+2]-cur[k+1]**2,prev[k+2]);assert r==0;nxt.append(q)
  prev,cur=cur,nxt

def rank2(k,n):
 basis={}
 for i in range(n):
  row=sum((a[k+i+j]&1)<<j for j in range(n))
  while row:
   j=row.bit_length()-1
   if j in basis:row^=basis[j]
   else:basis[j]=row;break
 return len(basis)
assert v2[128][128]==63 and rank2(128,128)==119
assert v2[256][256]==128 and rank2(256,256)==237
assert all(dets[n][417]%3==0 for n in range(100,110))
assert all(dets[n][639]%7==0 for n in range(166,172))
print('Exact high-corank and odd-prime zero-run witnesses: PASS')
P=1000003
assert all(P%d for d in range(2,1001))
def rank(rows):
 basis={}
 for a in rows:
  a=[x%P for x in a]
  for i,b in sorted(basis.items()):
   if a[i]:
    q=a[i];a=[(x-q*y)%P for x,y in zip(a,b)]
  j=next((i for i,x in enumerate(a) if x),None)
  if j is not None:
   u=pow(a[j],P-2,P);basis[j]=[x*u%P for x in a]
 return len(basis)
for lab,tab in [('v2',v2),('unit8',units)]:
 for coords in ('shift','center'):
  rows=[]
  for e in range(6):
   t=2**e
   for r in range(t):
    for s in range(t):
     rows.append([tab[t*n+s][t*k+r if coords=='shift' else t*k+r-s+1] for n in range(1,8) for k in range(1,16)])
   if e==3:assert len(rows)==rank(rows)==85
  assert len(set(map(tuple,rows)))==1365
  print(lab,coords,': 85 independent restrictions, 1365 distinct kernel restrictions.')
print('PASS. Finite diagnostics only; Shallit9 remains unproved.')
