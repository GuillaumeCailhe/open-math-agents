"""Falsify a stronger even-alphabet-parameter lemma; no original counterclaim."""
from sparse_hankel import det
from pathlib import Path
import json,time
im={1:(1,2),2:(2,3),3:(1,4),4:(3,2)};a=[1]
while len(a)<512:a=[y for x in a for y in im[x]]
result=[];start=time.monotonic()
for t in (4,6,8,10,-2,-4):
 seq=[1+int(x in (2,4))+t*int(x in (3,4)) for x in a];found=None
 for n in range(2,17):
  for k in range(256):
   if det(seq,k,n)==0:found={'parameter':t,'k':k,'n':n,'word':a[k:k+2*n-1]};break
  if found:break
 result.append(found or {'parameter':t,'none_in_domain':True});print(result[-1],flush=True)
(root:=Path(__file__).parent/'even-parameter-probe.json').write_text(json.dumps({'results':result,'seconds':time.monotonic()-start,'scope':'Counterchecks of stronger relabelling lemma only, t=2 original not re-scanned.'},indent=2)+'\n')
