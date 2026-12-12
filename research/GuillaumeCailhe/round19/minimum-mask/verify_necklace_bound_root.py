"""Independent fixed-weight necklace formula, not a rotation enumeration."""
from math import comb,gcd
import json
def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]
def mobius(n):
    primes=0;p=2
    while p*p<=n:
        if n%p==0:
            n//=p;primes+=1
            if n%p==0:return 0
        while n%p==0:n//=p
        p+=1
    if n>1:primes+=1
    return (-1)**primes
def count(N,q,w):
    total=0;mass=0;rows=[]
    for p in divisors(N):
        for r in range(1,p+1):
            numerator=sum(mobius(d)*comb(p//d,r//d) for d in divisors(gcd(p,r)))
            if numerator%p:raise ArithmeticError('nonintegral necklace count')
            a=numerator//p
            if not a:continue
            ones=r*N//p
            weight=sum(b**(N-ones) for b in range(q))
            total+=a*weight*((p+w-1)//w)
            mass+=a*weight*p
            rows.append([p,r,a,weight])
    if mass!=q**N:raise ArithmeticError('incorrect sequence mass')
    return total,rows
if __name__=='__main__':
    value,rows=count(16,4,3)
    if value!=1610885670:raise ArithmeticError(value)
    primitive={};universal=0
    for p in divisors(16):
        primitive[p]=4**p-sum(v for d,v in primitive.items() if p%d==0)
        universal+=(primitive[p]//p)*((p+2)//3)
    if universal!=1610612770:raise ArithmeticError(universal)
    print(json.dumps({'ok':True,'mask_class_lower_count':value,'universal_lower_count':universal,'strict_excess':value-universal,'mass':4**16,'method':'fixed-weight necklace Mobius formula','rows':rows}))
