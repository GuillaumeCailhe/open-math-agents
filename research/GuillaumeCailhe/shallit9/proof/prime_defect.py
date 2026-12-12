from pathlib import Path
import numpy as np,json
root=Path(__file__).parent;data=np.load(root/'adic-wall.npz');out={}
for label in ['valuation','v3','v5','v7']:
 tab=data[label];best=(0,0,0)
 for k in range(1024):
  run=0
  for n in range(1,257):
   run=run+1 if tab[n,k]>0 else 0
   if run>best[0]:best=(run,k,n-run+1)
 out[label]={'max_consecutive_zero_orders':best[0],'shift':best[1],'first_order':best[2],'bounded_grid_only':True}
print(out);(root/'prime-defect-probe.json').write_text(json.dumps(out,indent=2)+'\n')
