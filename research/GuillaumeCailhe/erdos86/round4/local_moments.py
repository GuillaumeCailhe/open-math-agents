"""General C4-free Q3 catalogue, exact counters and moment relaxation diagnostics.
No restricted construction family is assumed. Numerical optimization proposes
only; integer catalogue and rational feasibility checks establish saved claims.
"""
import os
os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
import ctypes,itertools,json,math,time
from ctypes import wintypes
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog,minimize
from scipy.spatial import ConvexHull
if os.name=='nt':
    k=ctypes.WinDLL('kernel32',use_last_error=True);k.GetCurrentProcess.restype=wintypes.HANDLE
    k.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD]
    assert k.SetPriorityClass(k.GetCurrentProcess(),0x4000)
root=Path(__file__).parent

def cube(n):
    edges=[(x,x^(1<<i),i) for x in range(1<<n) for i in range(n) if not x>>i&1]
    idx={frozenset((a,b)):i for i,(a,b,j) in enumerate(edges)}
    faces=[]
    for i in range(n):
        for j in range(i+1,n):
            for x in range(1<<n):
                if x>>i&1 or x>>j&1:continue
                a=x^(1<<i);b=x^(1<<j);c=a^(1<<j)
                faces.append(tuple(idx[frozenset(e)] for e in ((x,a),(a,c),(c,b),(b,x))))
    return edges,faces

def catalogue():
    edges,faces=cube(3);stats=[]
    for mask in range(1<<12):
        if any(all(mask>>i&1 for i in face) for face in faces):continue
        d=[0]*8
        for i,(a,b,j) in enumerate(edges):
            if mask>>i&1:d[a]+=1;d[b]+=1
        a0=opp=0
        for face in faces:
            yes=[mask>>i&1 for i in face]
            if not any(yes):a0+=1
            if sum(yes)==2 and (yes[0]==yes[2]==1 or yes[1]==yes[3]==1):opp+=1
        e=mask.bit_count();D=a0-opp
        assert sum(x*x for x in d)==6*e-12+2*D
        maximal=all(any(all((mask|(1<<i))>>j&1 for j in f) for f in faces) for i in range(12) if not mask>>i&1)
        moments=(F(e,12),F(sum(math.comb(x,2) for x in d),24),F(sum(x==3 for x in d),8))
        stats.append({'mask':mask,'edges':e,'D':D,'degrees':d,'maximal':maximal,'moments':moments})
    return stats

def reduce_fraction_vector(x,max_den=10**7):
    return [F(float(v)).limit_denominator(max_den) for v in x]

if __name__=='__main__':
    start=time.monotonic();rows=catalogue()
    by={}
    for r in rows:by.setdefault(r['moments'],r['mask'])
    points=list(by);x=np.array([[float(v) for v in p] for p in points])
    hull=ConvexHull(x)
    facets=[]
    for simplex in hull.simplices:
        # Coordinates are rational with common denominator24. Cross product
        # recovers exact integer supporting planes, then verifies every row.
        a,b,c=[tuple(int(v*24) for v in points[i]) for i in simplex]
        u=[b[i]-a[i] for i in range(3)];v=[c[i]-a[i] for i in range(3)]
        normal=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
        rhs=sum(normal[i]*a[i] for i in range(3))
        vals=[sum(normal[i]*int(p[i]*24) for i in range(3))-rhs for p in points]
        if max(vals)>0:normal=tuple(-z for z in normal);rhs=-rhs;vals=[-z for z in vals]
        assert max(vals)<=0
        g=math.gcd(*normal,rhs);facet=tuple(z//g for z in normal)+(rhs//g,)
        if facet not in facets:facets.append(facet)
    def feasible(v):
        p,m2,m3=v
        return np.array([p*m3-m2*m2,(1-p)*(m2-m3)-(p-m2)**2])
    A=np.array([f[:3] for f in facets],float);b=np.array([f[3]/24 for f in facets])
    ans=minimize(lambda v:-v[0],np.array([.6,.37,.23]),method='SLSQP',
        constraints=[{'type':'ineq','fun':lambda v:b-A@v},{'type':'ineq','fun':feasible}],
        bounds=[(0,1)]*3,options={'maxiter':200,'ftol':1e-13})
    # Exact rational feasible local mixtures at fixed degree density p=.6.
    target=[F(1),F(3,5),F(9,25),F(27,125)]
    eq=np.array([[1.]*len(points)]+[[float(p[j]) for p in points] for j in range(3)])
    lp=linprog(np.arange(len(points))*1e-8,A_eq=eq,b_eq=list(map(float,target)),bounds=(0,None),method='highs',options={'threads':1})
    mix=[]
    if lp.success:
        for i,v in enumerate(lp.x):
            if v>1e-10:mix.append((points[i],by[points[i]],F(float(v)).limit_denominator(10**7)))
        assert all(sum((w*(F(1) if j==0 else p[j-1]) for p,mask,w in mix),F(0))==target[j] for j in range(4))
    counter=[r for r in rows if r['maximal'] and r['edges']>=6 and r['D']>0]
    out={'labelled_c4free_q3':len(rows),'distinct_moment_vectors':len(points),
         'exact_hull_facets_n_dot_24moments_le_rhs':facets,
         'moment_relaxation_numeric':{'success':bool(ans.success),'moments':ans.x.tolist(),'upper_proposal':float(ans.x[0])},
         'exact_p_3_over_5_mixture':[{'moments':list(map(str,p)),'mask':mask,'weight':str(w)} for p,mask,w in mix],
         'counterexample_maximal_at_least_half_and_D_positive':counter[0] if counter else None,
         'max_D_by_edgecount':{str(e):max(r['D'] for r in rows if r['edges']==e) for e in range(10)},
         'seconds':time.monotonic()-start,
         'scope':'Exact local Q3 data and rational feasibility; numeric relaxation optimum is not an upper certificate.'}
    # Convert the optional row's Fraction-valued moments for JSON.
    if out['counterexample_maximal_at_least_half_and_D_positive']:
        out['counterexample_maximal_at_least_half_and_D_positive']['moments']=list(map(str,out['counterexample_maximal_at_least_half_and_D_positive']['moments']))
    (root/'local-moment-results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out),flush=True)
