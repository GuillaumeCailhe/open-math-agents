import json,time
from fractions import Fraction
from search_monoids import trial,root

cases=[
    ('A4',(1,2,0,3),(1,3,2,0)),
    ('S4-aperiodic',(1,2,0,3),(1,2,3,0)),
    ('S4-period-two',(1,0,2,3),(1,2,3,0)),
]
for k in (8,10,12):
    cases.append((f'D{k}',tuple((i+1)%k for i in range(k)),tuple((-i)%k for i in range(k))))
cases.extend([
    ('A5',(1,2,0,3,4),(1,2,3,4,0)),
    ('S5',(1,0,2,3,4),(1,2,3,4,0)),
])
start=time.monotonic();rows=[]
for name,a,b in cases:
    if time.monotonic()-start>450:break
    row=trial(name,a,b,12)
    rows.append(row)
    (root/'extended-results.json').write_text(json.dumps({'trials':rows,'elapsed':time.monotonic()-start},indent=2)+'\n')
    print(json.dumps({k:row[k] for k in ('name','monoid_size','support_variables','period','seconds')})+
          ' densities='+str([x.get('exact_density') for x in row['attempts']]),flush=True)
    if any(Fraction(x['exact_density'])>Fraction(1,2) for x in row['attempts'] if 'exact_density' in x):
        print('POSITIVE GAP: stop for independent review',flush=True);break
