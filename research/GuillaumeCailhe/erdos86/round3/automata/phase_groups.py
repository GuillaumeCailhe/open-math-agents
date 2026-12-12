"""Final bounded change of hypothesis: explicit ambient-length phase tags."""
from search_monoids import trial,root
import json,time
start=time.monotonic();rows=[]
for k in (2,3):
    g0=(1,0,2)+tuple(3+(i+1)%k for i in range(k))
    g1=(1,2,0)+tuple(3+(i+1)%k for i in range(k))
    row=trial(f'S3-times-length-C{k}',g0,g1,10)
    rows.append(row)
    (root/'phase-results.json').write_text(json.dumps({'trials':rows,'elapsed':time.monotonic()-start},indent=2)+'\n')
    print(json.dumps({k:row[k] for k in ('name','monoid_size','period','seconds')})+
          ' densities='+str([x.get('exact_density') for x in row['attempts']]),flush=True)
