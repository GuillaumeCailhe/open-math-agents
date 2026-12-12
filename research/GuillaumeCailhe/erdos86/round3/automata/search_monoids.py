"""Bounded noncommutative automaton search for Erdős86.
MILP proposes a table. All square clauses and asymptotic densities are rechecked
with exact integers/Fractions. Markov periods and nonuniform monoid limits are
computed rather than assumed. No publication or network activity.
"""
import os
os.environ['OMP_NUM_THREADS']='1'
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['MKL_NUM_THREADS']='1'
import ctypes,itertools,json,time,math,warnings
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import lil_matrix

if os.name=='nt':
    from ctypes import wintypes
    kernel=ctypes.WinDLL('kernel32',use_last_error=True)
    kernel.GetCurrentProcess.restype=wintypes.HANDLE
    kernel.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD]
    kernel.SetPriorityClass.restype=wintypes.BOOL
    assert kernel.SetPriorityClass(kernel.GetCurrentProcess(),0x4000),ctypes.get_last_error()
    kernel.GetPriorityClass.argtypes=[wintypes.HANDLE]
    kernel.GetPriorityClass.restype=wintypes.DWORD
    assert kernel.GetPriorityClass(kernel.GetCurrentProcess())==0x4000
root=Path(__file__).parent

def compose(a,b):return tuple(b[x] for x in a)
def generated(g0,g1):
    one=tuple(range(len(g0)));states=[one];index={one:0}
    for x in states:
        for g in (g0,g1):
            y=compose(x,g)
            if y not in index:index[y]=len(states);states.append(y)
    table=[[index[compose(a,b)] for b in states] for a in states]
    return states,table,index[g0],index[g1]

def matmul(A,B):
    n=len(A);k=len(B[0]);m=len(B)
    return [[sum((A[i][j]*B[j][l] for j in range(m)),F(0)) for l in range(k)] for i in range(n)]
def matpow(A,k):
    n=len(A);out=[[F(int(i==j)) for j in range(n)] for i in range(n)]
    while k:
        if k&1:out=matmul(out,A)
        k//=2
        if k:A=matmul(A,A)
    return out
def solve(A,B):
    n=len(A)
    if not n:return []
    q=len(B[0]);M=[list(a)+list(b) for a,b in zip(A,B)]
    for c in range(n):
        p=next(i for i in range(c,n) if M[i][c])
        M[c],M[p]=M[p],M[c]
        z=M[c][c];M[c]=[x/z for x in M[c]]
        for i in range(n):
            if i!=c and M[i][c]:
                z=M[i][c];M[i]=[x-z*y for x,y in zip(M[i],M[c])]
    return [row[n:n+q] for row in M]

def components(adj):
    n=len(adj)
    reach=[]
    for a in range(n):
        seen={a};todo=[a]
        for x in todo:
            for y in adj[x]:
                if y not in seen:seen.add(y);todo.append(y)
        reach.append(seen)
    left=set(range(n));out=[]
    while left:
        a=min(left);C={b for b in left if b in reach[a] and a in reach[b]}
        left-=C;out.append(sorted(C))
    return out

def limiting_laws(table,g0,g1):
    n=len(table)
    P=[[F(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        P[i][table[i][g0]]+=F(1,2);P[i][table[i][g1]]+=F(1,2)
    adj=[[j for j in range(n) if P[i][j]] for i in range(n)]
    D=1
    for C in components(adj):
        Cset=set(C)
        if any(y not in Cset for x in C for y in adj[x]):continue
        dist={C[0]:0};todo=[C[0]]
        for x in todo:
            for y in adj[x]:
                if y not in dist:dist[y]=dist[x]+1;todo.append(y)
        d=0
        for x in C:
            for y in adj[x]:d=math.gcd(d,abs(dist[x]+1-dist[y]))
        assert d>0
        D=math.lcm(D,d)
    if all(len(set(row))==n for row in table) and all(len({table[i][j] for i in range(n)})==n for j in range(n)):
        # A finite cancellative monoid is a group. The walk is irreducible,
        # periodic classes have equal size, and uniform-on-class laws cycle
        # exactly. P^D is aperiodic on each class, proving convergence.
        dist={0:0};todo=[0]
        for x in todo:
            for y in adj[x]:
                if y not in dist:dist[y]=dist[x]+1;todo.append(y)
        assert len(dist)==n
        classes=[[x for x in range(n) if dist[x]%D==c] for c in range(D)]
        assert all(len(C)*D==n for C in classes)
        laws=[[F(1,len(C)) if x in C else F(0) for x in range(n)] for C in classes]
        for c in range(D):assert matmul([laws[c]],P)[0]==laws[(c+1)%D]
        return D,laws
    Q=matpow(P,D)
    qa=[[j for j in range(n) if Q[i][j]] for i in range(n)]
    rec=[]
    for C in components(qa):
        if all(y in C for x in C for y in qa[x]):rec.append(C)
    transient=[i for i in range(n) if not any(i in C for C in rec)]
    # Exact stationary laws of each aperiodic recurrent class of P^D.
    stationary=[]
    for C in rec:
        m=len(C)
        A=[[Q[C[j]][C[i]]-F(int(i==j)) for j in range(m)] for i in range(m)]
        A[-1]=[F(1)]*m
        B=[[F(0)] for _ in range(m)];B[-1]=[F(1)]
        pi=[r[0] for r in solve(A,B)]
        assert all(x>0 for x in pi) and sum(pi)==1
        stationary.append(pi)
    # Absorption probabilities from the identity under P^D, including reducible
    # monoids. Uniform measure on a generated monoid is NOT assumed.
    if 0 in transient:
        A=[[F(int(i==j))-Q[x][y] for j,y in enumerate(transient)] for i,x in enumerate(transient)]
        B=[[sum((Q[x][y] for y in C),F(0)) for C in rec] for x in transient]
        probs=solve(A,B)[transient.index(0)]
    else:probs=[F(int(0 in C)) for C in rec]
    pi0=[F(0)]*n
    for C,pi,p in zip(rec,stationary,probs):
        for x,v in zip(C,pi):pi0[x]+=p*v
    assert sum(pi0)==1 and all(v>=0 for v in pi0)
    assert matmul([pi0],Q)[0]==pi0
    laws=[pi0]
    for _ in range(1,D):laws.append(matmul([laws[-1]],P)[0])
    assert matmul([laws[-1]],P)[0]==laws[0]
    return D,laws

def square_clauses(table,g0,g1,support):
    idx={x:i for i,x in enumerate(support)}
    clauses=set();N=len(table)
    for p in range(N):
        for m in range(N):
            pm0=table[table[p][g0]][m];pm1=table[table[p][g1]][m]
            m0=table[m][g0];m1=table[m][g1]
            for s in range(N):
                cells=((p,table[m0][s]),(p,table[m1][s]),(pm0,s),(pm1,s))
                if all(c in idx for c in cells):clauses.add(tuple(sorted(idx[c] for c in cells)))
    return sorted(clauses)

def trial(name,g0,g1,seconds=8):
    t0=time.monotonic();states,table,i0,i1=generated(g0,g1)
    N=len(states)
    noncomm=any(table[a][b]!=table[b][a] for a in range(N) for b in range(N))
    if not noncomm:return {'name':name,'monoid_size':N,'skipped':'commutative (previously excluded direction)'}
    D,laws=limiting_laws(table,i0,i1)
    weights=[]
    for r in range(D):
        weights.append({(p,s):sum((laws[c][p]*laws[(r-1-c)%D][s] for c in range(D)),F(0))/D
                        for p in range(N) for s in range(N)})
    support=[(p,s) for p in range(N) for s in range(N) if any(w[p,s]>0 for w in weights)]
    clauses=square_clauses(table,i0,i1,support)
    mat=lil_matrix((len(clauses),len(support)))
    for k,cl in enumerate(clauses):
        for x in cl:mat[k,x]+=1
    attempts=[]
    for r,w in enumerate(weights):
        objective=np.array([float(w[x]) for x in support])
        with warnings.catch_warnings():
            warnings.simplefilter('ignore',RuntimeWarning)
            ans=milp(-objective,integrality=np.ones(len(support)),bounds=Bounds(0,1),
                constraints=LinearConstraint(mat.tocsr(),-np.inf,3),
                options={'time_limit':seconds,'mip_rel_gap':0.0,'threads':1})
        if ans.x is None:
            attempts.append({'n_residue':r,'solver_status':str(ans.message),'no_witness':True});continue
        bits=[int(x>.5) for x in ans.x]
        assert all(sum(bits[i] for i in cl)<=3 for cl in clauses)
        chosen={cell for cell,bit in zip(support,bits) if bit}
        # Full exact all-products square check, not just the reduced MILP rows.
        for p,m,s in itertools.product(range(N),repeat=3):
            assert not all(x in chosen for x in ((p,table[table[m][i0]][s]),
                (p,table[table[m][i1]][s]),(table[table[p][i0]][m],s),(table[table[p][i1]][m],s)))
        density=sum((w[x] for x in chosen),F(0))
        attempts.append({'n_residue':r,'exact_density':str(density),'gap_over_half':str(density-F(1,2)),
            'solver_status':str(ans.message),'solver_upper_float':float(-ans.mip_dual_bound) if ans.mip_dual_bound is not None else None,
            'chosen_cells':[list(x) for x in sorted(chosen)]})
    return {'name':name,'generators':[list(g0),list(g1)],'monoid_size':N,'support_variables':len(support),
        'noncommutative':noncomm,'period':D,'limiting_laws':[[str(x) for x in pi] for pi in laws],
        'reduced_clauses':len(clauses),'attempts':attempts,'seconds':time.monotonic()-t0,
        'states':[list(x) for x in states],'multiplication_table':table,
        'scope':'Exact feasible all-n template and exact asymptotic density; solver optimality only numeric unless separately certified.'}

def cases():
    # First two permutation examples are genuinely noncommutative S3 walks,
    # including an aperiodic and a period-two case.
    yield 'S3-transposition-cycle',(1,0,2),(1,2,0)
    yield 'S3-two-transpositions',(1,0,2),(0,2,1)
    for k in (4,5,6):
        yield f'D{k}',tuple((i+1)%k for i in range(k)),tuple((-i)%k for i in range(k))
    for a,b in itertools.combinations_with_replacement(itertools.product(range(2),repeat=2),2):
        yield 'T2-'+''.join(map(str,a))+'-'+''.join(map(str,b)),a,b
    # Select noncommutative T3 generator pairs up to conjugacy and alphabet swap.
    transforms=list(itertools.product(range(3),repeat=3));perms=list(itertools.permutations(range(3)))
    seen=set();ranked=[]
    for a,b in itertools.combinations(transforms,2):
        def conjugate(g,p):
            inv=[0]*3
            for i,j in enumerate(p):inv[j]=i
            return tuple(p[g[inv[i]]] for i in range(3))
        key=min(tuple(sorted((conjugate(a,p),conjugate(b,p)))) for p in perms)
        if key in seen:continue
        seen.add(key)
        states,tab,_,_=generated(a,b)
        if any(tab[i][j]!=tab[j][i] for i in range(len(states)) for j in range(len(states))):
            ranked.append((len(states),a,b))
    for size,a,b in sorted(ranked,reverse=True):
        yield 'T3-'+''.join(map(str,a))+'-'+''.join(map(str,b)),a,b

if __name__=='__main__':
    start=time.monotonic();out=[]
    for name,a,b in cases():
        if time.monotonic()-start>500:break
        row=trial(name,a,b,8);out.append(row)
        (root/'results.json').write_text(json.dumps({'trials':out,'elapsed':time.monotonic()-start},indent=2)+'\n')
        brief={k:row[k] for k in ('name','monoid_size','support_variables','period','seconds') if k in row}
        brief['densities']=[x.get('exact_density') for x in row.get('attempts',[])]
        print(json.dumps(brief),flush=True)
        if any(F(x['exact_density'])>F(1,2) for x in row.get('attempts',[]) if 'exact_density' in x):
            print('POSITIVE-GAP CANDIDATE: stop and independently review.',flush=True);break
