"""Exact regression checks for sparse-indicator Hankel factorizations."""
from pathlib import Path
import json
im={1:(1,2),2:(2,3),3:(1,4),4:(3,2)};a=[1]
while len(a)<256:a=[y for x in a for y in im[x]]
y=[int(x==2) for x in a];z=[int(x==3) for x in a];w=[int(x==4) for x in a]

def det(seq,k,n):
 if n==0:return 1
 m=[seq[k+i:k+i+n] for i in range(n)];prev=1;sign=1
 for j in range(n-1):
  pivot=next((i for i in range(j,n) if m[i][j]),None)
  if pivot is None:return 0
  if pivot!=j:m[pivot],m[j]=m[j],m[pivot];sign=-sign
  p=m[j][j]
  for r in range(j+1,n):
   for c in range(j+1,n):
    q,t=divmod(p*m[r][c]-m[r][j]*m[j][c],prev);assert t==0;m[r][c]=q
   m[r][j]=0
  prev=p
 return sign*m[-1][-1]
count=0
for k in range(16):
 for m in range(7):
  assert det(w,2*k,2*m)==(-1)**m*det(z,k,m)**2
  assert det(w,2*k,2*m+1)==0
  assert det(w,2*k+1,2*m)==det(z,k,m)*det(z,k+1,m)
  assert det(w,2*k+1,2*m+1)==det(z,k,m+1)*det(z,k+1,m)
  count+=4
assert all(a[2*n+1]==a[n]+1-3*w[n] for n in range(128))
assert all(a[2*n]==a[n]-2*z[n]-w[n] for n in range(128))
print('PASS exact sparse Hankel square/product checks:',count)
