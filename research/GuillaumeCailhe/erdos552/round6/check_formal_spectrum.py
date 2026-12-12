"""Exact integral-spectrum and Ihara tests; these do not construct a graph."""
import json,math
from pathlib import Path
BASE=Path(__file__).resolve().parent
def mobius(n):
    out=1;p=2
    while p*p<=n:
        if n%p==0:
            n//=p;out=-out
            if n%p==0:return 0
            while n%p==0:n//=p
        p+=1
    if n>1:out=-out
    return out
def traces(d,limit):
    N=d*d-1;a=(d*d-d-2)//2
    T=[N]+[d**k+(-1)**k*d+(2*a*d**(k//2) if k%2==0 else 0) for k in range(1,limit+1)]
    # trace of powers of the two roots of t²-lambda*t+(d-1).
    # Store polynomial coefficients in lambda and evaluate through exact T.
    p0=[2];p1=[0,1];R=[2*N,T[1]]
    for k in range(2,limit+1):
        out=[0]*(len(p1)+1)
        for i,v in enumerate(p1):out[i+1]+=v
        for i,v in enumerate(p0):out[i]-=(d-1)*v
        R.append(sum(v*T[i] for i,v in enumerate(out)))
        p0,p1=p1,out
    # Bass's ±1 eigenvalues, each with multiplicity |E|-|V|.
    edges=N*d//2
    NB=[(R[k]+(edges-N)*(1+(-1)**k)) for k in range(limit+1)]
    primitive=[]
    for k in range(1,limit+1):
        numerator=sum(mobius(k//j)*NB[j] for j in range(1,k+1) if k%j==0)
        q,r=divmod(numerator,2*k)
        primitive.append({'length':k,'value':q,'remainder':r})
    return T,NB,primitive
bad=[];rows=[]
for d in range(4,102,2):
    N=d*d-1;e=d-2;a=(d*d-d-2)//2
    assert 1+d+2*a==N
    T,NB,primitive=traces(d,40)
    assert T[1]==0 and T[2]==N*d and T[3]==N*d and T[4]==N*(2*d*d-d)
    assert T[3]%6==0
    assert (T[5]-5*(d-1)*T[3])//10==d*(d-1)*(d-2)*(d-3)*(d+1)//10
    for z in primitive:
        if z['value']<0 or z['remainder']:bad.append({'d':d,**z})
    rows.append({'d':d,'N':N,'e':e,'quadratic_pair_multiplicity':a,
                 'Bruck_Ryser_excludes_clique_defect':d%8==6,
                 'primitive_counts_through_40':primitive})
out={'status':'PASS' if not bad else 'COUNTERCONSTRAINT_FOUND','degrees_checked':len(rows),
     'checks':'Integer multiplicities, traces2/3/4, triangle divisibility, 5-cycle count; finite Ihara primitive-count integrality/nonnegativity through length40.',
     'bad':bad,'scope':'No graph construction, no all-order/Ihara positivity theorem; clique-defect nonexistence is a separate geometric theorem.',
     'rows':rows}
(BASE/'formal-spectrum-checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='rows'},indent=2))
