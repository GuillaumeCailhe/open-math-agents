"""Primary structural identity: algebraic generating series modulo two.
All polynomial operations below are exact truncated bit polynomials over F2.
"""
from pathlib import Path
import json
root=Path(__file__).parent
N=4096;s=[1];im={1:(1,2),2:(2,3),3:(1,4),4:(3,2)}
while len(s)<N:s=[y for x in s for y in im[x]]
g=sum((x&1)<<i for i,x in enumerate(s));mask=(1<<N)-1

def mul(a,b):
 out=0
 while b:
  t=b&-b;out^=a<<(t.bit_length()-1);b-=t
 return out&mask

def square(a):
 out=0
 for i in range((N+1)//2):
  if a>>i&1:out|=1<<(2*i)
 return out

g2=square(g);g4=square(g2);g8=square(g4)
# z²(1+z)^3(G^8+G^4)+(1+z)^3G²+(1+z)²G+z=0
res=mul(0b111100,g8^g4)^mul(0b1111,g2)^mul(0b101,g)^0b10
assert res==0
f2=sum((x==2)<<i for i,x in enumerate(s))
eta=(1^f2^(f2<<1))&mask
assert square(eta)==((g^(g<<1)^((mask>>1)<<1))&mask)
derivative=sum(((eta>>i)&1)<<(i-1) for i in range(1,N,2))
assert mul(0b110,derivative)==(square(eta)^eta)
print('Square transform and Riccati identity: coefficient regression PASS')
out={'field':'F2','equation':'z^2(1+z)^3*(G^8+G^4)+(1+z)^3*G^2+(1+z)^2*G+z=0','G':'sum (a_n mod2) z^n','G_constant':1,'truncated_coefficient_check':N,'scope':'Identity proved by indicator decimation in README; finite check is regression, not proof of all Hankel nonvanishing.'}
(root/'algebraic-parity.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
