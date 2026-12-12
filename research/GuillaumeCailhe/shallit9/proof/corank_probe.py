"""Exact coranks over small prime fields at high-valuation cells."""
from pathlib import Path
import numpy as np,json
root=Path(__file__).parent;v=np.load(root/'adic-wall.npz')['valuation']
s=[1];images={1:(1,2),2:(2,3),3:(1,4),4:(3,2)}
while len(s)<2048:s=[y for x in s for y in images[x]]
def rank2(k,n):
 rows=[sum((s[k+i+j]&1)<<j for j in range(n)) for i in range(n)];basis={}
 for x in rows:
  while x:
   j=x.bit_length()-1
   if j in basis:x^=basis[j]
   else:basis[j]=x;break
 return len(basis)
out=[]
for n in (2,4,8,16,32,64,96,128,192,256):
 k=int(np.argmax(v[n]));r=rank2(k,n)
 row={'k':k,'n':n,'v2det':int(v[n,k]),'rank_mod2':r,'corank_mod2':n-r};out.append(row);print(row,flush=True)
(root/'corank-probe.json').write_text(json.dumps(out,indent=2)+'\n')
