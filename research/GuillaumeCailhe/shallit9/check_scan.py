"""Independent integer Bareiss checks for the modular condensation code."""
import random,json
from fractions import Fraction
from pathlib import Path
from hankel_scan import word,chunk,chunk61,mul61,pow61,M61,np,restrict_cpu,isprime32

def determinant(a):
 a=[row.copy() for row in a];n=len(a);sgn=1;old=1
 for k in range(n-1):
  if not a[k][k]:
   q=next((i for i in range(k+1,n) if a[i][k]),None)
   if q is None:return 0
   a[k],a[q]=a[q],a[k];sgn=-sgn
  pivot=a[k][k]
  for i in range(k+1,n):
   for j in range(k+1,n):
    numer=a[i][j]*pivot-a[i][k]*a[k][j]
    assert numer%old==0
    a[i][j]=numer//old
  for i in range(k+1,n):a[i][k]=0
  old=pivot
 return sgn*a[-1][-1]

def main():
 restrict_cpu();p=2147483647;assert isprime32(p)
 assert not isprime32(2147483645)
 s=word(256)
 # Independently generate the same prefix by the two transition maps.
 maps={0:{1:1,2:2,3:1,4:3},1:{1:2,2:3,3:4,4:2}}
 for i,a in enumerate(s):
  x=1
  for bit in bin(i)[2:]:x=maps[int(bit)][x]
  assert x==a
 pp=np.ones(258,dtype=np.int64);prev=np.array(s,dtype=np.int64);tests=0
 for n in range(2,41):
  pp,prev,order,cells,zeros,zc=chunk(pp,prev,n-1,1,p)
  assert order==n and not zc
  shifts=[0,1,2,len(prev)-1]+random.Random(552+n).sample(range(len(prev)),6)
  for k in shifts:
   d=determinant([[s[k+i+j] for j in range(n)] for i in range(n)])
   assert d%p==int(prev[k]);tests+=1
 # Singular and nonsingular independent controls; modular zeros are not integer proofs.
 one=np.ones(16,dtype=np.int64)
 _,_,n,_,z,zc=chunk(np.ones(18,dtype=np.int64),one,1,1,p)
 assert n==2 and zc==14
 assert determinant([[1,1],[1,1]])==0
 assert determinant([[1,0],[0,p]])==p and p%p==0
 # Independent arbitrary-precision reference for all 61-bit arithmetic.
 state=4
 for _ in range(59):state=(state*state-2)%M61
 assert state==0, 'Lucas-Lehmer proves the Mersenne-61 modulus prime'
 rng=random.Random(61455);boundary=[0,1,2,2**30-1,2**30,2**31-1,2**31,M61-2,M61-1]
 for a in boundary:
  for b in boundary:assert mul61(a,b)==a*b%M61
 for _ in range(10000):
  a=rng.randrange(M61);b=rng.randrange(M61);assert mul61(a,b)==a*b%M61
 for _ in range(100):
  a=rng.randrange(1,M61);assert pow61(a,M61-2)==pow(a,M61-2,M61)
 pp=np.ones(258,dtype=np.int64);prev=np.array(s,dtype=np.int64)
 for n in range(2,41):
  pp,prev,order,cells,zeros,zc=chunk61(pp,prev,n-1,1,M61);assert not zc
  for k in (0,1,2,len(prev)-1):
   d=determinant([[s[k+i+j] for j in range(n)] for i in range(n)])
   assert d%M61==int(prev[k])
 out={'bareiss_comparisons_31bit':tests,'bareiss_comparisons_61bit':156,'mul61_reference_checks':10081,'inverse61_reference_checks':100,'mersenne61_lucas_lehmer':'pass','orders':list(range(2,41)),'automatic_prefix_checks':256,'constant_sequence_zero_candidates':14,'status':'pass','scope':'Small independent checks, no complete infinite proof'}
 q=Path(__file__).with_name('scan-checks.json');q.write_text(json.dumps(out,indent=2));print(q.read_text())
if __name__=='__main__':main()
