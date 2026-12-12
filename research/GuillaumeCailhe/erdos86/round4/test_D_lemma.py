"""Seek counterexamples to a tempting GENERAL D<=0 lemma, using exact face states.
MILP only proposes; the graph and maximality are independently checked in ints.
"""
from local_moments import cube,root
import numpy as np,json,time,warnings
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import lil_matrix

def run(n,minimum_edges,seconds=30):
    edges,faces=cube(n);E=len(edges);F=len(faces);nv=E+15*F
    patterns=list(range(15)) # cyclic bit order; 1111 excluded
    rows=[];lb=[];ub=[]
    def add(d,l,u):rows.append(d);lb.append(l);ub.append(u)
    for f,face in enumerate(faces):
        ids=[E+15*f+k for k in range(15)]
        add({i:1 for i in ids},1,1)
        for b,e in enumerate(face):
            d={e:-1}
            for k,pat in enumerate(patterns):
                if pat>>b&1:d[ids[k]]=1
            add(d,0,0)
    # Inclusion maximality: a missing edge belongs to some retained 3-path.
    for e in range(E):
        d={e:1}
        for f,face in enumerate(faces):
            if e in face:
                b=face.index(e);pat=15^(1<<b)
                d[E+15*f+pat]=1
        add(d,1,np.inf)
    add({e:1 for e in range(E)},minimum_edges,np.inf)
    A=lil_matrix((len(rows),nv))
    for i,row in enumerate(rows):
        for j,v in row.items():A[i,j]=v
    objective=np.zeros(nv)
    for f in range(F):
        objective[E+15*f]=-1
        objective[E+15*f+5]=1;objective[E+15*f+10]=1
    start=time.monotonic()
    with warnings.catch_warnings():
        warnings.simplefilter('ignore',RuntimeWarning)
        ans=milp(objective,integrality=np.ones(nv),bounds=Bounds(0,1),
            constraints=LinearConstraint(A.tocsr(),lb,ub),options={'threads':1,'time_limit':seconds,'mip_rel_gap':0.0})
    if ans.x is None:return {'n':n,'minimum_edges':minimum_edges,'no_witness':True,'status':str(ans.message)}
    bits=[int(v>.5) for v in ans.x[:E]]
    assert sum(bits)>=minimum_edges
    assert all(sum(bits[e] for e in face)<=3 for face in faces)
    assert all(bits[e] or any(sum(bits[j] for j in face)==3 for face in faces if e in face) for e in range(E))
    D=0;a0=opp=0
    for face in faces:
        pat=sum(bits[e]<<j for j,e in enumerate(face))
        a0+=pat==0;opp+=pat in (5,10)
    D=a0-opp
    d=[0]*(1<<n)
    for i,(a,b,c) in enumerate(edges):
        if bits[i]:d[a]+=1;d[b]+=1
    assert sum(v*v for v in d)==2*n*sum(bits)-2*len(faces)+2*D
    return {'n':n,'minimum_edges':minimum_edges,'edges':sum(bits),'D':D,'empty':a0,'opposite':opp,
        'degrees':d,'kept_edges':[[a,b] for bit,(a,b,c) in zip(bits,edges) if bit],
        'maximal':True,'c4free':True,'status':str(ans.message),'seconds':time.monotonic()-start,
        'numeric_D_upper':float(-ans.mip_dual_bound) if ans.mip_dual_bound is not None else None,
        'scope':'Exact feasible graph; numerical optimality is not an exact proof.'}

if __name__=='__main__':
    out=[]
    for n,m,s in ((4,17,30),(5,41,60),(6,97,60)):
        row=run(n,m,s);out.append(row)
        (root/'D-lemma-results.json').write_text(json.dumps(out,indent=2)+'\n')
        print(json.dumps({k:v for k,v in row.items() if k not in ('kept_edges','degrees')}),flush=True)
        if row.get('D',0)>0:
            print('COUNTEREXAMPLE: D<=0 cannot be assumed.',flush=True);break
