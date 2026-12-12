"""Continued fractions in F2((1/t)) from exact rational truncations.
Only convergents with cumulative degree <=N/2 are retained, where the
prefix determines them. Degree/polynomial patterns are diagnostic only.
"""
from pathlib import Path
import json
root=Path(__file__).parent;N=16384;s=[1];im={1:(1,2),2:(2,3),3:(1,4),4:(3,2)}
while len(s)<N:s=[y for x in s for y in im[x]]
# Laurent series theta=sum a_j t^(-j-1), denominator t^N.
p=sum((x&1)<<(N-1-j) for j,x in enumerate(s));q=1<<N

def divmod2(a,b):
 out=0;d=b.bit_length()-1
 while a and a.bit_length()-1>=d:
  k=a.bit_length()-1-d;out^=1<<k;a^=b<<k
 return out,a
polys=[];degrees=[];cum=0
while p:
 quotient,r=divmod2(q,p);deg=quotient.bit_length()-1
 if cum+deg>N//2:break
 polys.append(quotient);degrees.append(deg);cum+=deg;q,p=p,r
out={'N':N,'retained_quotients':len(polys),'cumulative_degree':cum,'maximum_partial_quotient_degree':max(degrees),'first_degrees':degrees[:100],'first_polynomial_bitmasks':polys[:100],'distinct_polynomial_count':len(set(polys)),'record_degree_positions':[(i,d) for i,d in enumerate(degrees) if d>max([0]+degrees[:i])],'scope':'Exact finite-field continued-fraction prefix; no all-orders or integer determinant conclusion.'}
(root/'continued-fraction-parity.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
