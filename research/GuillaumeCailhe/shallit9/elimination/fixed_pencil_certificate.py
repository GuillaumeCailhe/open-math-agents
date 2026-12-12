"""Exact fixed-matrix polynomial certificate; standard-library only.

Interpolation is rigorous here: an n-square affine pencil has degree at most n,
and n+1 exact values determine its polynomial. No all-order fitting is used.
"""
from fractions import Fraction
from math import factorial
from pathlib import Path
import json
E=(1,2,1,3);O=(2,3,4,2)
def term(i):
    a=1
    for bit in format(i,'b'):a=(O if bit=='1' else E)[a-1]
    return a
word=[term(i) for i in range(100)]
def determinant(a):
    a=[r[:] for r in a];n=len(a);old=1;sign=1
    for k in range(n-1):
        if not a[k][k]:
            p=next((p for p in range(k+1,n) if a[p][k]),None)
            if p is None:return 0
            a[k],a[p]=a[p],a[k];sign=-sign
        pivot=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                q=a[i][j]*pivot-a[i][k]*a[k][j];assert q%old==0;a[i][j]=q//old
        for i in range(k+1,n):a[i][k]=0
        old=pivot
    return sign*a[-1][-1]
def scaled(p,q):
    values=(q,2*q,q+p,2*q+p)
    return determinant([[values[word[56+i+j]-1] for j in range(10)] for i in range(10)])
ys=[scaled(t,1) for t in range(11)]
coeff=[Fraction(0) for _ in range(11)];basis=[1];delta=ys[:]
for j in range(11):
    c=Fraction(delta[0],factorial(j))
    for i,b in enumerate(basis):coeff[i]+=c*b
    delta=[b-a for a,b in zip(delta,delta[1:])]
    nxt=[0]*(len(basis)+1)
    for i,b in enumerate(basis):nxt[i]-=j*b;nxt[i+1]+=b
    basis=nxt
assert all(c.denominator==1 for c in coeff)
coeff=[int(c) for c in coeff]
while coeff[-1]==0:coeff.pop()
def evaluate(p,t):
    value=0
    for c in reversed(p):value=value*t+c
    return value
assert evaluate(coeff,2)==scaled(2,1)==-3
assert all(evaluate(coeff,t)==y for t,y in enumerate(ys))
residual=coeff[:];roots=[]
for r in range(-16,17):
    while len(residual)>1 and evaluate(residual,r)==0:
        quotient=[0]*(len(residual)-1);carry=residual[-1];quotient[-1]=carry
        for i in range(len(residual)-2,0,-1):carry=residual[i]+r*carry;quotient[i-1]=carry
        assert residual[0]+r*carry==0
        roots.append(r);residual=quotient
brackets=[]
for p,q in [(1997365,1000000),(1997370,1000000)]:
    d=len(coeff)-1;hom=sum(c*p**i*q**(d-i) for i,c in enumerate(coeff))
    assert scaled(p,q)==q**(10-d)*hom
    brackets.append({'numerator':p,'denominator':q,'homogeneous_polynomial_value':str(hom)})
assert int(brackets[0]['homogeneous_polynomial_value'])*int(brackets[1]['homogeneous_polynomial_value'])<0
out={'shift':56,'order':10,'coefficient_order':'ascending powers of t',
     'determinant_polynomial':coeff,'extracted_integer_roots_with_multiplicity':roots,
     'integer_roots_tested_range_inclusive':[-16,16],
     'residual_polynomial':residual,'determinant_at_t2':-3,'exact_sign_change_bracket':brackets,
     'proof':'degree <=10 plus 11 exact determinant values proves the polynomial identity',
     'scope':'Fixed 10-square output pencil; positive real singularity, not a Shallit counterexample.'}
Path(__file__).with_name('fixed-pencil-certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
