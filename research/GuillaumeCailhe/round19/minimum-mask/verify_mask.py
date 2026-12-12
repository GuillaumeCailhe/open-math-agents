"""Independent exact verifier for least-letter-mask forward schemes."""
from pathlib import Path
from fractions import Fraction
from itertools import product
import json,hashlib,os
from windows_priority import configure
scheduling=configure()
p=Path(__file__).parent

def inspect(table,w,n,q):
 assert len(table)==2**(n-1)
 assert set(table)<=set(range(w))
 assert table[1<<(n-2)]==0 and table[1]==w-1
 seen=set();count=bound=mass=orbits=0
 for mask in range(1,1<<n):
  if mask in seen:continue
  cycle=[];v=mask
  while v not in seen:
   seen.add(v);cycle.append(v)
   v=((v<<1)&((1<<n)-1))|(v>>(n-1))
  assert v==mask
  weight=sum(t**(n-mask.bit_count()) for t in range(q))
  charges=0
  for v in cycle:
   left=table[v>>1];right=table[v&((1<<(n-1))-1)]
   assert left<=right+1
   charges+=left!=right+1
  count+=weight*charges;bound+=weight*((len(cycle)+w-1)//w)
  mass+=weight*len(cycle);orbits+=1
 assert mass==q**n
 return {'charges':count,'density':str(Fraction(count,q**n)),
         'mask_class_lower_count':bound,'mask_class_lower_density':str(Fraction(bound,q**n)),
         'represented_contexts':mass,'nonempty_mask_orbits':orbits}

def direct(table,w,n,q):
 count=0
 for t in product(range(q),repeat=n):
  values=[]
  for u in (t[:-1],t[1:]):
   least=min(u);v=0
   for c in u:v=2*v+(c==least)
   values.append(table[v])
  assert values[0]<=values[1]+1
  count+=values[0]!=values[1]+1
 return count

tests=[]
for n in (4,7,10):
 w=3
 # first marked position modulo3 gives singleton endpoints0,2 exactly when n=1 mod3
 table=bytes(((n-2)-(u.bit_length()-1))%w if u else 0 for u in range(1<<(n-1)))
 for q in (2,3):
  if q**n>100000:continue
  a=inspect(table,w,n,q)['charges'];b=direct(table,w,n,q);assert a==b
  tests.append({'n':n,'alphabet':q,'compressed':a,'direct':b})
if __name__=='__main__':
 result={'scheduling':scheduling,'method':'rotation-orbit aggregation; no search code imported','direct_crosschecks':tests,'tables':{}}
 for name in ('baseline','candidate'):
  data=(p/(name+'-table.bin')).read_bytes();info=inspect(data,3,16,4)
  info['sha256']=hashlib.sha256(data).hexdigest();result['tables'][name]=info
 simple=bytes((14-(u.bit_length()-1))%3 if u else 0 for u in range(32768))
 result['simple_mod_reference']=inspect(simple,3,16,4)
 claim=json.loads((p/'claim.json').read_text(encoding='utf-8'))
 assert result['tables']['candidate']['charges']==claim['charged_contexts']
 assert result['tables']['candidate']['sha256']==claim['table_sha256']
 primitive={};lb=0
 for d in (1,2,4,8,16):
  primitive[d]=4**d-sum(c for e,c in primitive.items() if d%e==0)
  lb+=(primitive[d]//d)*((d+2)//3)
 result['universal_necklace_bound_count']=lb
 result['improvement_over_derived_baseline']=result['tables']['baseline']['charges']-result['tables']['candidate']['charges']
 assert result['improvement_over_derived_baseline']>0
 (p/'verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(result,indent=2))
