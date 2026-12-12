"""Independent small fixtures for the adjoining abstract HP verifier."""
import hashlib
import importlib.util
import json
from itertools import product
from pathlib import Path

ROOT=Path(__file__).resolve().parent
SOURCE=ROOT.parent/'biology-computation'/'verify_fold.py'


def grid_oracle(sequence,coordinates):
    occupied={point:i for i,point in enumerate(coordinates)}
    assert len(occupied)==len(coordinates)
    found=set()
    for (x,y),i in occupied.items():
        for neighbor in ((x+1,y),(x,y+1)):
            if neighbor not in occupied:
                continue
            j=occupied[neighbor]
            if abs(i-j)>1 and sequence[i]==sequence[j]=='H':
                found.add(tuple(sorted((i,j))))
    return found


def main():
    spec=importlib.util.spec_from_file_location('audited_hp_verifier',SOURCE)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    valid=invalid=0

    def check(sequence,coordinates,expected=None):
        nonlocal valid
        truth=grid_oracle(sequence,coordinates)
        result=module.verify(sequence,coordinates)
        pairs=[tuple(pair) for pair in result['contact_pairs_zero_based']]
        assert set(pairs)==truth and len(pairs)==len(set(pairs))
        assert result['contacts']==len(truth) and result['energy']==-len(truth)
        if expected is not None:
            assert len(truth)==expected
        valid+=1

    square=[(0,0),(1,0),(1,1),(0,1)]
    rectangle=[(0,0),(1,0),(2,0),(2,1),(1,1),(0,1)]
    for letters in product('HP',repeat=4):
        seq=''.join(letters)
        check(seq,square,int(seq[0]==seq[3]=='H'))
    for letters in product('HP',repeat=6):
        seq=''.join(letters)
        expected=int(seq[0]==seq[5]=='H')+int(seq[1]==seq[4]=='H')
        check(seq,rectangle,expected)
    for mirror in (False,True):
        for turns in range(4):
            points=[]
            for x,y in square:
                if mirror:
                    x=-x
                for _ in range(turns):
                    x,y=-y,x
                points.append((x+3,y-4))
            check('HHHH',points,1)

    bad=[
        ('return-to-start','HHHHH',module.coordinates('RULD')),
        ('repeated-consecutive','HHH',[(0,0),(1,0),(1,0)]),
        ('nonunit-axis','HH',[(0,0),(2,0)]),
        ('diagonal','HH',[(0,0),(1,1)]),
        ('wrong-length','HHH',[(0,0),(1,0)]),
        ('third-coordinate','HH',[(0,0,0),(1,0,1)]),
        ('nonintegral-coordinates','HHHH',[(0.9,0.9),(1.1,0.9),(1.9,1.1),(0.9,1.9)])
    ]
    rejections=[]
    for name,seq,coords in bad:
        try:
            module.verify(seq,coords)
        except (AssertionError,TypeError,ValueError,IndexError):
            invalid+=1
            rejections.append(name)
        else:
            raise AssertionError(('invalid fold accepted',name))
    for name,call in (
        ('unknown-absolute-step',lambda:module.coordinates('RX')),
        ('wrong-relative-prefix',lambda:module.relative_coordinates('gs')),
        ('unknown-relative-step',lambda:module.relative_coordinates('ggx'))):
        try:
            call()
        except (AssertionError,TypeError,ValueError):
            invalid+=1
            rejections.append(name)
        else:
            raise AssertionError(('invalid representation accepted',name))
    targets=json.loads(SOURCE.with_name('targets.json').read_text(encoding='utf-8'))
    fixture=targets['S64-fixture']
    points=module.relative_coordinates(fixture['relative_fold'])
    check(fixture['sequence'],points,42)
    return {'status':'PASS','valid_fixtures':valid,'rejected_invalid_fixtures':invalid,
            'rejection_categories':rejections,'independent_contact_oracle':'grid-neighbor dictionary',
            'external_fixture_contacts':42,
            'verifier_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
            'assertions_enabled':__debug__,
            'new_benchmark_record_found':False}


if __name__=='__main__':
    result=main()
    (ROOT/'HP-review-checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
