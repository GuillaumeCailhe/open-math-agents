"""Independent exact tests: Gauss restriction and the current-cube quarter grid.
No graph search and no enumeration of a25-cube.
"""
import ctypes,json,os,random
from fractions import Fraction as F
from pathlib import Path
BASE=Path(__file__).resolve().parent
if os.name=='nt':
    from ctypes import wintypes
    w=ctypes.WinDLL('kernel32');w.GetCurrentProcess.restype=wintypes.HANDLE;h=w.GetCurrentProcess()
    w.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];assert w.SetPriorityClass(h,0x4000)
    w.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t];assert w.SetProcessAffinityMask(h,1)
rng=random.Random(861209)
def toggle(out,m):
    if m in out:out.remove(m)
    else:out.add(m)
def sub(poly,j,mask,c):
    """Substitute x_j=c+sum(mask bits), retaining original coordinate labels."""
    out=set();bit=1<<j;assert not mask&bit
    for mon in poly:
        if not mon&bit:toggle(out,mon);continue
        rest=mon^bit
        if c:toggle(out,rest)
        rem=mask
        while rem:
            b=rem&-rem;rem-=b;toggle(out,rest|b)
    return out
def evaluate(poly,x):return sum((x&m)==m for m in poly)%2
def gauss(poly):
    p=set(poly);factor=F(1)
    while True:
        edge=next((m for m in p if m.bit_count()==2),None)
        if edge is None:
            if any(m for m in p):return F(0)
            return -factor if 0 in p else factor
        ibit=edge&-edge;i=ibit.bit_length()-1
        L=0
        for m in p:
            if m&ibit and m!=ibit:L^=m^ibit
        c=int(ibit in p);jbit=L&-L;j=jbit.bit_length()-1
        q0={m for m in p if not m&ibit}
        p=sub(q0,j,L^jbit,c);factor/=2
def rank(poly,n):
    rows=[0]*n
    for m in poly:
        if m.bit_count()==2:
            b=m&-m;c=m^b;i=b.bit_length()-1;j=c.bit_length()-1
            rows[i]^=c;rows[j]^=b
    pivots={}
    for v in rows:
        while v:
            top=v.bit_length()-1
            if top in pivots:v^=pivots[top]
            else:pivots[top]=v;break
    return len(pivots)
def restrict_affine(poly,mask,value):
    bit=mask&-mask
    if not bit:
        assert value==0;return set(poly)
    return sub(poly,bit.bit_length()-1,mask^bit,value)
counts={'Gauss_bruteforce_comparisons':0,'rank_drop_checks':0,'quarter_grid_cases':0,'factor_eliminations':0}
for n in range(1,9):
    mons=[0]+[1<<i for i in range(n)]+[(1<<i)|(1<<j) for i in range(n) for j in range(i)]
    for repeat in range(50):
        p={m for m in mons if rng.randrange(2)}
        expected=F(sum(1-2*evaluate(p,x) for x in range(1<<n)),1<<n)
        assert gauss(p)==expected;counts['Gauss_bruteforce_comparisons']+=1
        mask=rng.randrange(1,1<<n)
        for value in (0,1):
            q=restrict_affine(p,mask,value)
            assert rank(q,n)>=rank(p,n)-2
            conditioned=[1-2*evaluate(p,x) for x in range(1<<n) if (x&mask).bit_count()%2==value]
            assert gauss(q)==F(sum(conditioned),len(conditioned))
            counts['rank_drop_checks']+=1
# k=2, every nonzero factor combination has rank16 in the CURRENT25-cube.
n=25;own=12;others=[i for i in range(n) if i!=own]
pairs=[(1<<others[2*j])|(1<<others[2*j+1]) for j in range(12)]
Q=[set(pairs[:8]),set(pairs[4:])]
assert all(rank(p,n)==16 for p in (Q[0],Q[1],Q[0]^Q[1]))
Pmask=(1<<own)-1;Smask=((1<<n)-1)^((1<<(own+1))-1);tau=F(1,64)
for repeat in range(128):
    G=rng.randrange(16);H=[rng.randrange(8),rng.randrange(8)];mu=F(0);Z=0
    for p in (0,1):
        for s in (0,1):
            coeff=[((h&1)^(((h>>1)&1)*p)^(((h>>2)&1)*s)) for h in H]
            phase=set()
            for j in range(2):
                if coeff[j]:phase^=Q[j]
            offset=(G>>(p+2*s))&1
            if offset:toggle(phase,0)
            restricted=restrict_affine(restrict_affine(phase,Pmask,p),Smask,s)
            val=gauss(restricted);mu+=val/4
            if any(coeff):
                assert rank(restricted,n)>=12 and abs(val)<=tau
            else:Z+=1-2*offset
    assert abs(mu-F(Z,4))<=tau
    if mu>=F(1,8):assert mu>=F(1,4)-tau
    counts['quarter_grid_cases']+=1
# Low-rank relation with a linear term: q*=x0*x1+x2+1 uses3forms,
# though its POLAR rank is only2. Verify elimination algebra pointwise.
low={3,4,0};assert rank(low,8)==2
for repeat in range(48):
    mons=[0]+[1<<i for i in range(8)]+[(1<<i)|(1<<j) for i in range(8) for j in range(i)]
    Q0={m for m in mons if rng.randrange(2)};Q1=Q0^low
    h0=rng.randrange(8);h1=rng.randrange(8);g=rng.randrange(16)
    for x in range(256):
        c=(x>>6)&1;d=(x>>7)&1
        a=(h0&1)^(((h0>>1)&1)*c)^(((h0>>2)&1)*d)
        b=(h1&1)^(((h1>>1)&1)*c)^(((h1>>2)&1)*d)
        old=((g>>(c+2*d))&1)^(a*evaluate(Q0,x))^(b*evaluate(Q1,x))
        absorbed=((g>>(c+2*d))&1)^(b*evaluate(low,x))
        new=absorbed^((a^b)*evaluate(Q0,x))
        assert old==new
    counts['factor_eliminations']+=1
out={'status':'PASS','counts':counts,'regular_rank_threshold':16,'current_dimension':25,'tau':str(tau),
     'scope':'Exact checks of algebraic steps only. Not a formal verification of Ramsey/induction or an unrestricted graph theorem.'}
(BASE/'induction-step-checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
