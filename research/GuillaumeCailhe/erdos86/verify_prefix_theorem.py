"""Dependency-free, exact polynomial certificates for the prefix/suffix class.

This is a checker of finite instances plus the binomial identities used in the
all-n proof. It is not a Lean formalization and does not solve unrestricted #86.
No MILP solver is imported or trusted.
"""
from math import comb
from pathlib import Path
import json,random
root=Path(__file__).parent

def cells(n):return [(a,t-a) for t in range(n) for a in range(t+1)]

def paths_from_pattern(n,S):
    assert n>=2
    S=set(map(tuple,S))
    assert S<=set(cells(n))
    paths=[[(0,0)]]
    owner={(0,0):0}
    cuts=[]
    for t in range(n-1):
        V=[int((a,t-a) in S and (a,t-a+1) in S) for a in range(t+1)]
        H=[int((a,t-a) in S and (a+1,t-a) in S) for a in range(t+1)]
        assert all(not(V[a] and H[b]) for a in range(t+1) for b in range(a,t+1)), ('C4 in template',t)
        k=next((a for a,v in enumerate(V) if v),t+1)
        assert not any(V[:k]) and not any(H[k:])
        cuts.append(k)
        nxt={}
        for a in range(t+1):
            x=(a,t-a)
            y=(a,t-a+1) if a<k else (a+1,t-a)
            assert y not in nxt
            assert not(x in S and y in S)
            p=owner[x]
            paths[p].append(y);nxt[y]=p
        born=(k,t+1-k)
        assert born not in nxt
        p=len(paths);paths.append([born]);nxt[born]=p
        assert len(nxt)==t+2
        owner=nxt
    assert len(paths)==n
    assert set(x for p in paths for x in p)==set(cells(n))
    assert sum(map(len,paths))==n*(n+1)//2
    return cuts,paths

def weighted_path_optimum(n,b):
    # Work backwards, returning the exact dynamic-programming optimum.
    next1=next2=0
    for t in range(n-1,b-1,-1):
        now=max(next1,comb(n,t+1)+next2)
        assert now==sum(comb(n-1,k) for k in range(t,n))
        next2,next1=next1,now
    return next1

def certify(n,S):
    S=set(map(tuple,S))
    cuts,paths=paths_from_pattern(n,S)
    witness=sum(comb(n,a+b+1) for a,b in S)
    cert=[]
    for b,path in enumerate(paths):
        assert [a+c for a,c in path]==list(range(b,n))
        chosen=[int(cell in S) for cell in path]
        assert not any(x and y for x,y in zip(chosen,chosen[1:]))
        weight=sum(comb(n,a+c+1) for a,c in path if (a,c) in S)
        maximum=weighted_path_optimum(n,b)
        assert weight<=maximum
        cert.append({'birth':b,'selected_weight':weight,'path_upper':maximum})
    bound=sum(x['path_upper'] for x in cert)
    assert witness==sum(x['selected_weight'] for x in cert)
    assert bound==(n+1)*(1<<(n-2))
    return {'n':n,'edges':witness,'exact_class_upper':bound,'gap':bound-witness,
            'cuts':cuts,'paths':cert,'integer_certificate':'passed'}

def optimal_pattern(n,cuts):
    # Choose every other vertex from each path's birth. Every path then attains
    # its binomial-weighted independent-set optimum.
    assert len(cuts)==n-1
    chosen={(0,0):True}
    S={(0,0)}
    for t,k in enumerate(cuts):
        assert 0<=k<=t+1
        nxt={}
        for a in range(t+1):
            x=(a,t-a)
            y=(a,t-a+1) if a<k else (a+1,t-a)
            nxt[y]=not chosen[x]
        born=(k,t+1-k)
        assert born not in nxt
        nxt[born]=True
        chosen=nxt
        S.update(x for x,v in chosen.items() if v)
    return S

def direct_cube_check(n,S):
    def present(x,i):
        return ((x&((1<<i)-1)).bit_count(),(x>>(i+1)).bit_count()) in S
    edges=sum(present(x,i) for x in range(1<<n) for i in range(n) if not(x>>i&1))
    assert edges==sum(comb(n,a+b+1) for a,b in S)
    checked=0
    parities={}
    for i in range(n):
        for j in range(i+1,n):
            ps=set()
            for x in range(1<<n):
                if x>>i&1 or x>>j&1:continue
                e=[present(x,i),present(x,j),present(x^(1<<i),j),present(x^(1<<j),i)]
                assert sum(e)<4
                ps.add(sum(e)%2);checked+=1
            parities[i,j]=ps
    return {'edges':edges,'squares_checked':checked,
            'constant_curvature':all(len(s)==1 for s in parities.values())}

if __name__=='__main__':
    rng=random.Random(20261212)
    rows=[]
    for n in range(2,61):
        # The simple suffix-even rule attains the proved class upper bound.
        simple={(a,b) for a,b in cells(n) if b%2==0}
        c=certify(n,simple)
        assert c['gap']==0
        # Random thresholds generate other exact extremizers, some outside the
        # constant-curvature family considered by the other research thread.
        for _ in range(3):
            S=optimal_pattern(n,[rng.randrange(t+2) for t in range(n-1)])
            c=certify(n,S)
            assert c['gap']==0
            if n<=10:
                c['direct_cube']=direct_cube_check(n,S)
        rows.append({'n':n,'edges':c['edges'],'upper':c['exact_class_upper']})
    # Certify all MILP-produced finite feasible witnesses, without trusting the
    # solver's objective bound or its optimal status.
    proposal=root/'results.json'
    finite=[]
    if proposal.exists():
        d=json.loads(proposal.read_text())
        for row in d['prefix_trials']:
            if 'pattern' in row:
                c=certify(row['n'],row['pattern'])
                c['direct_cube']=direct_cube_check(row['n'],set(map(tuple,row['pattern'])))
                finite.append(c)
    # Negative control must reject the full Q3 template.
    rejected=False
    try:certify(3,cells(3))
    except AssertionError:rejected=True
    assert rejected
    out={'status':'passed','identity_dimensions':[2,60],'exact_extremizers_checked':59*4,
         'negative_control_rejected':rejected,'extremal_counts':rows,
         'finite_witness_certificates':finite,
         'scope':'Polynomial exact finite certificates and all-n proof identities; not unrestricted Erdos86'}
    (root/'prefix-exact-certificates.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('extremal_counts','finite_witness_certificates')}))
