"""Independent standard-library audit of saved monoid witnesses, no MILP trust.

Rebuild multiplication, certify periodic Markov limits including absorption,
and check every square and every claimed limiting density with Fractions.
This verifies witnesses, not the optimizer's claimed upper bounds.
"""
import json, math
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).parent

def multiply(a, b):
    return [[sum((x*y for x,y in zip(row,col)),F(0))
             for col in zip(*b)] for row in a]

def power(a, n):
    v=[[F(i==j) for j in range(len(a))] for i in range(len(a))]
    for _ in range(n): v=multiply(v,a)
    return v

def linear(a,b):
    a=[row[:]+[v] for row,v in zip(a,b)]
    for j in range(len(a)):
        k=next(k for k in range(j,len(a)) if a[k][j])
        a[k],a[j]=a[j],a[k]
        z=a[j][j]; a[j]=[v/z for v in a[j]]
        for k in range(len(a)):
            if k!=j:
                z=a[k][j]; a[k]=[v-z*w for v,w in zip(a[k],a[j])]
    return [r[-1] for r in a]

def classes(a):
    reach=[]
    for s in range(len(a)):
        seen={s}; todo=[s]
        for x in todo:
            for y,v in enumerate(a[x]):
                if v and y not in seen: seen.add(y);todo.append(y)
        reach.append(seen)
    cs={frozenset(y for y in range(len(a)) if y in reach[x] and x in reach[y]) for x in range(len(a))}
    return [sorted(c) for c in cs if all(not a[x][y] for x in c for y in range(len(a)) if y not in c)]

def verify(row):
    if 'skipped' in row:return 0
    states=row['states']; tab=row['multiplication_table']; n=len(states)
    assert states[0]==list(range(len(states[0])))
    for i,a in enumerate(states):
        for j,b in enumerate(states):assert states[tab[i][j]]==[b[x] for x in a]
    g=[states.index(x) for x in row['generators']]
    p=[[F(0) for _ in states] for _ in states]
    for x in range(n):
        for h in g:p[x][tab[x][h]]+=F(1,2)
    d=row['period']; laws=[[F(x) for x in r] for r in row['limiting_laws']]
    assert len(laws)==d and all(sum(r)==1 and min(r)>=0 for r in laws)
    for c in range(d):assert multiply([laws[c]],p)[0]==laws[(c+1)%d]
    q=power(p,d); recurrent=classes(q)
    # Every recurrent class of P^d must be aperiodic; then stationary laws
    # and initial-state absorption masses uniquely identify the limit.
    for c in recurrent:
        dist={c[0]:0};todo=[c[0]];period=0
        for x in todo:
            for y in c:
                if q[x][y] and y not in dist:dist[y]=dist[x]+1;todo.append(y)
        for x in c:
            for y in c:
                if q[x][y]:period=math.gcd(period,abs(dist[x]+1-dist[y]))
        assert period==1
    trans=[x for x in range(n) if not any(x in c for c in recurrent)]
    assert all(laws[0][x]==0 for x in trans)
    for c in recurrent:
        if 0 in trans:
            a=[[F(x==y)-q[x][y] for y in trans] for x in trans]
            b=[sum(q[x][y] for y in c) for x in trans]
            mass=linear(a,b)[trans.index(0)]
        else:mass=F(0 in c)
        assert sum(laws[0][x] for x in c)==mass
    count=0
    for attempt in row['attempts']:
        if 'chosen_cells' not in attempt:continue
        chosen={tuple(x) for x in attempt['chosen_cells']}
        for a in range(n):
            for b in range(n):
                for c in range(n):
                    square=((a,tab[tab[b][g[0]]][c]),(a,tab[tab[b][g[1]]][c]),
                            (tab[tab[a][g[0]]][b],c),(tab[tab[a][g[1]]][b],c))
                    assert not all(x in chosen for x in square)
        r=attempt['n_residue']
        density=sum((laws[t][a]*laws[(r-1-t)%d][b]
                     for a,b in chosen for t in range(d)),F(0))/d
        assert density==F(attempt['exact_density'])
        assert density-F(1,2)==F(attempt['gap_over_half'])
        count+=1
    return count

def classify(row, n=6):
    if 'skipped' in row:return []
    states=row['states'];tab=row['multiplication_table']
    g=[states.index(x) for x in row['generators']];out=[]
    for attempt in row['attempts']:
        if 'chosen_cells' not in attempt:continue
        chosen={tuple(x) for x in attempt['chosen_cells']};edges={};counts={}
        for i in range(n):
            for x in range(1<<n):
                if x>>i&1:continue
                p=s=0
                for j in range(i):p=tab[p][g[x>>j&1]]
                for j in range(i+1,n):s=tab[s][g[x>>j&1]]
                edges[x,i]=int((p,s) in chosen)
                key=((x&((1<<i)-1)).bit_count(),(x>>(i+1)).bit_count())
                counts.setdefault(key,set()).add(edges[x,i])
        constant=True
        for i in range(n):
            for j in range(i+1,n):
                faceparities=set()
                for x in range(1<<n):
                    if (x>>i&1) or (x>>j&1):continue
                    vals=[edges[x,i],edges[x,j],edges[x^(1<<j),i],edges[x^(1<<i),j]]
                    assert sum(vals)<4
                    faceparities.add(sum(vals)%2)
                constant &= len(faceparities)==1
        out.append({'name':row['name'],'objective_residue':attempt['n_residue'],
                    'Q6_edges':sum(edges.values()),'constant_square_parity_on_Q6':constant,
                    'shared_prefix_suffix_weight_rule_on_Q6':all(len(v)==1 for v in counts.values())})
    return out

if __name__=='__main__':
    report={}
    allrows=[]
    for name in ['results.json','extended-results.json','phase-results.json']:
        rows=json.loads((ROOT/name).read_text())['trials']
        allrows.extend(rows)
        classifications=[c for r in rows for c in classify(r)]
        report[name]={'trials':len(rows),'exact_witnesses':sum(verify(r) for r in rows),
                      'outside_both_prior_classes_on_Q6':sum(not c['constant_square_parity_on_Q6'] and not c['shared_prefix_suffix_weight_rule_on_Q6'] for c in classifications),
                      'classifications':classifications}
    source={r['name']:r for r in allrows}
    certs=json.loads((ROOT/'right-zero-certificates.json').read_text())
    assert certs['count']==len(certs['certificates'])
    for c in certs['certificates']:
        row=source[c['name']];tab=row['multiplication_table'];states=row['states'];n=len(tab)
        zeros=[z for z in range(n) if all(tab[x][z]==z for x in range(n))]
        assert zeros==c['right_zeros']
        g=[states.index(x) for x in row['generators']];p=0
        for bit in c['word']:p=tab[p][g[int(bit)]]
        assert p==c['representative'] and p in zeros
        length=len(c['word']);assert length==c['length'] and length>0
        assert c['density_upper_constant_over_n']==2*length*2**length
        for p in zeros:
            for s in zeros:
                assert all(tab[tab[p][h]][p]==p and tab[tab[p][h]][s]==s for h in g)
    report['right_zero_certificates']=certs['count']
    report['scope']='Exact witness feasibility and limits only; no MILP upper-bound certificate.'
    (ROOT/'independent-verification.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:({x:y for x,y in v.items() if x!='classifications'} if isinstance(v,dict) else v) for k,v in report.items()},indent=2))
