"""Exact bounded regression checks for the curvature theorems.
No optimization, floating-point proof, or large finite search is used.
"""
import os,ctypes,itertools,json,math,random,time
from pathlib import Path
from fractions import Fraction as F
BASE=Path(__file__).parent

def low_cpu():
    if os.name!='nt':return
    from ctypes import wintypes
    w=ctypes.WinDLL('kernel32');w.GetCurrentProcess.restype=wintypes.HANDLE;h=w.GetCurrentProcess()
    w.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];assert w.SetPriorityClass(h,0x4000)
    w.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t];assert w.SetProcessAffinityMask(h,1)

def coordinate_faces(n,q):
    for dirs in itertools.combinations(range(n),q):
        free=sum(1<<i for i in dirs)
        for x in range(1<<n):
            if not x&free:yield dirs,x

def cube(n):
    edges=[(x,x^(1<<i),i) for x in range(1<<n) for i in range(n) if not x>>i&1]
    idx={(x,i):k for k,(x,y,i) in enumerate(edges)};squares={}
    for (i,j),x in coordinate_faces(n,2):
        squares[i,j,x]=sum(1<<idx[v,d] for v,d in ((x,i),(x^(1<<j),i),(x,j),(x^(1<<i),j)))
    return edges,idx,squares

def curvature(n,mask,squares):
    return {key:(-1 if (mask&sq).bit_count()%2 else 1) for key,sq in squares.items()}

def defects(n,c):
    bent=set();oriented=0
    for dirs,x in coordinate_faces(n,3):
        flips=0
        for i,j in itertools.combinations(dirs,2):
            k=next(k for k in dirs if k not in (i,j))
            flips+=c[i,j,x]!=c[i,j,x^(1<<k)]
        assert flips in (0,2)
        if flips:bent.add((dirs,x))
        oriented+=flips
    beta=F(len(bent),math.comb(n,3)*(1<<(n-3)))
    alpha=F(8*oriented,(1<<n)*math.comb(n,2)*(n-2))
    assert alpha==F(2,3)*beta
    return bent,alpha,beta

def good_face(c,dirs,x):
    for i,j in itertools.combinations(dirs,2):
        rest=[k for k in dirs if k not in (i,j)];first=c[i,j,x]
        for choices in range(1<<len(rest)):
            y=x^sum((1<<k) for r,k in enumerate(rest) if choices>>r&1)
            if c[i,j,y]!=first:return False
    return True

def constant_check(n,mask,edges,idx,c):
    if any(len({v for (a,b,x),v in c.items() if(a,b)==(i,j)})!=1 for i,j in itertools.combinations(range(n),2)):return False,0
    N=1<<n;counts=[0]*n
    for r,(x,y,i) in enumerate(edges):counts[i]+=(mask>>r)&1
    high=[i for i in range(n) if 4*counts[i]>N]
    for i,j in itertools.combinations(range(n),2):
        val=c[i,j,0]
        if val==1:assert counts[i]+counts[j]<=N//2
    for i,j in itertools.combinations(high,2):assert c[i,j,0]==-1
    h=len(high);excess=4*sum(counts[i] for i in high)-h*N
    if h:assert excess>0 and excess*excess<=h*N*N
    totalexcess=4*mask.bit_count()-n*N
    if totalexcess>0:assert totalexcess*totalexcess<=h*N*N
    matrices=0;free=sum(1<<i for i in high)
    for base in range(N):
        if base&free:continue
        verts=[base^sum((1<<i) for r,i in enumerate(high) if s>>r&1) for s in range(1<<h)]
        pos={x:r for r,x in enumerate(verts)};A=[[0]*len(verts) for x in verts]
        for r,x in enumerate(verts):
            for i in high:
                lo=x&~(1<<i);A[r][pos[x^(1<<i)]]=1 if mask>>idx[lo,i]&1 else -1
        assert all(sum(A[i][k]*A[k][j] for k in range(len(A)))==(h if i==j else 0) for i in range(len(A)) for j in range(len(A)))
        matrices+=1
    return True,matrices

def sampling_check(n,mask,squares):
    c=curvature(n,mask,squares);bent,alpha,beta=defects(n,c);checks=0
    p=F(mask.bit_count(),n*(1<<(n-1)))
    for q in range(3,n+1):
        good=bad=0
        for dirs,x in coordinate_faces(n,q):
            status=good_face(c,dirs,x)
            count=0
            for triple in itertools.combinations(dirs,3):
                rest=[i for i in dirs if i not in triple]
                for s in range(1<<len(rest)):
                    y=x^sum(1<<i for r,i in enumerate(rest) if s>>r&1)
                    count+=(triple,y) in bent
            assert status==(count==0)
            good+=status;bad+=not status;checks+=1
        K=math.comb(q,3)*(1<<(q-3));eta=min(F(1),K*beta)
        assert F(bad,good+bad)<=eta
        scale=10**6;root=math.isqrt(q*scale*scale)
        if root*root<q*scale*scale:root+=1
        b=F(1,2)+F(root,2*q*scale)
        assert p<=min(F(3,4),b+eta/4)
    return checks

def explicit(n,edges):
    mask=0
    for r,(x,y,i) in enumerate(edges):
        prefix=(x&((1<<i)-1)).bit_count();suffix=(x>>(i+1)).bit_count()
        phase=0 if i==n-1 else prefix*(prefix-1)//2+suffix
        if phase%2==0:mask|=1<<r
    return mask

def main():
    low_cpu();start=time.monotonic();rng=random.Random(86)
    edges,idx,squares=cube(3);legal=constant=matrices=0
    for mask in range(1<<len(edges)):
        c=curvature(3,mask,squares);defects(3,c)
        if any(mask&sq==sq for sq in squares.values()):continue
        legal+=1;yes,num=constant_check(3,mask,edges,idx,c);constant+=yes;matrices+=num
    assert legal==2902 and constant==730
    sampled=0;probchecks=0
    for n in (4,5,6):
        edges,idx,squares=cube(n);incident=[[] for e in edges]
        for sq in squares.values():
            for e in range(len(edges)):
                if sq>>e&1:incident[e].append(sq)
        for trial in range(12):
            order=list(range(len(edges)));rng.shuffle(order);mask=0
            for e in order:
                candidate=mask|(1<<e)
                if not any(candidate&sq==sq for sq in incident[e]):mask=candidate
            assert all(mask&sq!=sq for sq in squares.values())
            probchecks+=sampling_check(n,mask,squares);sampled+=1
    witnesses=[]
    for n in range(3,11):
        edges,idx,squares=cube(n);mask=explicit(n,edges)
        assert all(0<(mask&sq).bit_count()<4 for sq in squares.values())
        assert mask.bit_count()==(n+1)*(1<<(n-2))
        c=curvature(n,mask,squares);bent,alpha,beta=defects(n,c)
        assert alpha==F(2*(n-3),3*n) and beta==F(n-3,n)
        # Directly check every curvature's claimed single-character formula.
        for (i,j,x),value in c.items():
            expected=-1 if j==n-1 else -(-1)**((x&((1<<j)-1)&~(1<<i)).bit_count())
            assert value==expected
        witnesses.append({'n':n,'edges':mask.bit_count(),'density':str(F(n+1,2*n)),
            'alpha':str(alpha),'beta':str(beta),'both_colours_c4free':True})
    out={'status':'PASS','q3_all_edge_patterns':4096,'q3_c4free':legal,'q3_constant_curvature':constant,
        'exact_signed_matrix_identities':matrices,'greedy_checker_examples':sampled,
        'random_face_sampling_checks':probchecks,'high_influence_witnesses':witnesses,
        'seconds':time.monotonic()-start,'scope':'Bounded exact regression; the written proofs supply the all-n statements. No optimum or new unrestricted density bound claimed.'}
    (BASE/'checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))

if __name__=='__main__':main()
