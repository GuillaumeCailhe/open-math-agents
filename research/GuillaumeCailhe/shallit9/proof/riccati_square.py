"""Square extraction after Riccati normalization; test simple coding closure."""
from pathlib import Path
import json
N=4096;a=[1];im={1:(1,2),2:(2,3),3:(1,4),4:(3,2)}
while len(a)<N+16:a=[y for x in a for y in im[x]]
f2=sum((x==2)<<i for i,x in enumerate(a[:N]));mask=(1<<N)-1
eta=(1^f2^(f2<<1))&mask

def mul(a,b,m):
 out=0
 while b:
  t=b&-b;out^=a<<(t.bit_length()-1);b-=t
 return out&((1<<m)-1)
def square(a,m):
 out=0
 for i in range((m+1)//2):
  if a>>i&1:out|=1<<(2*i)
 return out
u=1;m=1
while m<N:
 m=min(2*m,N);u=mul(eta,square(u,m),m)
assert mul(eta,u,N)==1
c=((u^1)^((u^1)<<1))>>1
assert all(not(c>>i&1) for i in range(1,N-1,2))
s=[(c>>(2*i))&1 for i in range((N-2)//2)]
closure=[]
for ell in range(1,13):
 for phase in (1,2,4,8):
  coding={};bad=None
  for n,x in enumerate(s):
   key=(n%phase,*a[n:n+ell])
   if key in coding and coding[key]!=x:bad=n;break
   coding[key]=x
  closure.append({'window':ell,'phase':phase,'consistent':bad is None,'first_conflict':bad,'states_seen':len(coding)})
out={'coefficients':len(s),'first_128':s[:128],'simple_coding_tests':closure,'scope':'Finite fit diagnostic only; a successful fit would still require algebraic proof.'}
root=Path(__file__).parent;(root/'riccati-square-series.json').write_text(json.dumps(out,indent=2)+'\n');print([x for x in closure if x['consistent']]);print('max conflict',max(x['first_conflict'] or 0 for x in closure))
