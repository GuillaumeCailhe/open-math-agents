"""Exact obstruction to the PR293 alphabet lift at (w,k)=(3,7)."""
from itertools import product
from fractions import Fraction
import json
from pathlib import Path

def rotations(t):
    return [t[j:]+t[:j] for j in range(len(t))]

def obstruction(q):
    new=q-1
    words=set()
    for old in range(1,new):
        for bits in product((0,new),repeat=5):
            if len(set(bits))==1: continue
            word=tuple(z for pair in zip((old,)*5,bits) for z in pair)
            words.update(rotations(word))
    orbit_reps={min(rotations(t)) for t in words}
    assert len(words)==60*(q-2)
    assert len(orbit_reps)==6*(q-2)
    assert all(len(set(rotations(t)))==10 for t in orbit_reps)
    legal_pairs=0; minimum=10
    for a,b in product(range(3),repeat=2):
        if a>b+1 or b>a+1: continue
        legal_pairs+=1
        row=[a,b]*5
        count=sum(row[j]!=row[(j+1)%10]+1 for j in range(10))
        minimum=min(minimum,count)
        assert count>=5
    for word in orbit_reps:
        windows=[t[:-1] for t in rotations(word)]
        assert all(any(x not in (0,new) for x in u) for u in windows)
        projected=[tuple(0 if x==new else x for x in u) for u in windows]
        assert len(set(projected))==2
        assert all(projected[j]==projected[(j+2)%10] for j in range(10))
    primitive={};bound=0
    for p in (1,2,5,10):
        primitive[p]=q**p-sum(v for d,v in primitive.items() if p%d==0)
        assert primitive[p]%p==0
        bound+=primitive[p]//p*((p+2)//3)
    return {'alphabet':q,'contexts':len(words),'orbits':len(orbit_reps),
            'legal_offset_pairs':legal_pairs,'minimum_charges_per_orbit':minimum,
            'necklace_minimum_per_orbit':4,'necklace_bound_count':bound,
            'lift_minimum_count':bound+len(orbit_reps),
            'lift_minimum_density':str(Fraction(bound+len(orbit_reps),q**10)),
            'excess_over_bound':str(Fraction(len(orbit_reps),q**10))}

if __name__=='__main__':
    result={'claim':'obstruction to one specified lift; not a nonexistence proof for all schemes',
            'cases':[obstruction(q) for q in (3,4,5)]}
    p=Path(__file__).with_name('checks.json')
    p.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2))
