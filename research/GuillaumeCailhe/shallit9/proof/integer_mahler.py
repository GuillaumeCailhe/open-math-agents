"""Exact coefficient regression for integer scalar Mahler identities.
The proof is elimination from the four indicator decimations, in README.
"""
from pathlib import Path
import json
N=8192;a=[1];im={1:(1,2),2:(2,3),3:(1,4),4:(3,2)}
while len(a)<N:a=[y for x in a for y in im[x]]
y=[int(x==2) for x in a];lhs=[0]*N;rhs=[0]*N;out=[0]*N

def add(target,source,stride,shift,coef):
 for j,x in enumerate(source):
  k=stride*j+shift
  if k>=N:break
  target[k]+=coef*x
add(lhs,y,1,0,1);add(lhs,y,2,0,-1);add(lhs,y,2,1,1)
add(lhs,y,4,1,-1);add(lhs,y,4,3,1);add(lhs,y,8,1,1);add(lhs,y,8,5,-1)
for k in range(N):rhs[k]=int(k%8 in (1,3,7))
assert lhs==rhs
for k in range(N):out[k]=(1,4,3,4)[k%4]
add(out,y,1,0,-2);add(out,y,2,0,1);add(out,y,2,1,-1)
add(out,y,4,0,2);add(out,y,4,2,-2)
assert out==a
assert 2*a[4]-a[5]-a[6]==0
assert 2*a[8]-a[10]-a[12]==2
assert all(a[j+2]-a[j]==0 for j in (2,3))
assert all(a[j+4]-a[j]==0 for j in range(4,8))
assert a[12]-a[8]==-1
root=Path(__file__).parent
res={'coefficient_check':N,'Y':'sum1[a_n=2]z^n','mahler':'Y(z)-(1-z)Y(z²)-z(1-z²)Y(z⁴)+z(1-z⁴)Y(z⁸)=(z+z³+z⁷)/(1-z⁸)','A':'(1+4z+3z²+4z³)/(1-z⁴)-2Y(z)+(1-z)Y(z²)+2(1-z²)Y(z⁴)','scope':'Integer identities proved by indicator elimination; finite coefficient check only a regression.'}
(root/'integer-mahler.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,ensure_ascii=True))
