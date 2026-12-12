"""Exact rational checks of an analytic relaxation barrier, not a graph search."""
from fractions import Fraction as F
from pathlib import Path
import json
BASE=Path(__file__).resolve().parent
checks=[]
for d in (10,20,50,100,1000,10000):
    for C in (F(1,10),F(1,2),F(1),F(2),F(5),F(10)):
        e=int(C*d);N=d*d-d+1+e
        if not (2<=e and 2*e<=(d-2)**2):continue
        m=F(-e,N-1);s2=F(N*e*(N-1-e),(N-1)**2);h=d-1-m
        # mu=m±sqrt(s2), lambda=±sqrt(h∓sqrt(s2)).
        # All verifications below remove radicals before comparison.
        assert s2>0
        assert s2<=(e+m)**2 # |mu|<=e
        assert s2<(d-2)**2 and h> d-1 # lambda²>1
        assert N-1>=d # nonnegative signed multiplicities follow
        T1=d-d
        T2=d*d+(N-1)*h
        T3=d**3-d*h
        T4=d**4+(N-1)*(h*h+s2)
        B1=e+(N-1)*m
        B2=e*e+(N-1)*(m*m+s2)
        assert T1==0 and B1==0 and T2==N*d and T4==N*(2*d*d-d) and B2==N*e
        assert 0<=T3<=N*d
        assert T3>=N*max(0,d-e) # averaged local triangle lower bound
        checks.append({'d':d,'e':e,'N':N,'mean_mu':str(m),'variance_mu':str(s2),
                       'trace_A3':str(T3),'trace_A4':str(T4)})
out={'status':'PASS','exact_rational_parameter_sets':len(checks),'checks':checks,
     'scope':'Moment relaxation only; real multiplicities, no graph, no integrality or Galois certificate, no resolution.'}
(BASE/'moment-model-checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='checks'},indent=2))
