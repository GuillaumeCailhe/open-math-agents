"""Tiny independent exact audit of laminar-extension recognition.

No reference code is imported or executed. Taxa are abstract bit positions.
"""
from itertools import combinations, product
from functools import lru_cache
from pathlib import Path
import json
import time


def crossing(a, b):
    return bool(a & b) and bool(a & ~b) and bool(b & ~a)


def laminar(family):
    return all(not crossing(a,b) for a,b in combinations(set(family)-{0}, 2))


def subsets(mask):
    return [x for x in range(mask+1) if x & ~mask == 0]


@lru_cache(None)
def exact_completions(n, supports):
    """Enumerate ALL losses; no closure, greedy rule, or tree shortcut."""
    universe = (1 << n)-1
    options = [subsets(universe ^ s) for s in supports]
    answers = set()
    for losses in product(*options):
        clades = {z for s,b in zip(supports,losses) for z in (s|b,b)}-{0}
        if laminar(clades):
            answers.add(tuple(sorted(clades)))
    return tuple(answers)


def exact(n, supports, required):
    return any(laminar(clades+tuple(required)) for clades in exact_completions(n,supports))


def close(supports, required):
    forced = set(required)-{0}
    if not laminar(forced):
        return None
    while True:
        snapshot = frozenset(forced)
        for d in snapshot:
            for s in supports:
                if crossing(d,s):
                    forced.update((d|s,d&~s))
                    if not laminar(forced):
                        return None
        # Equality of the finite family, not a timer, determines the fixed point.
        if forced == snapshot:
            return frozenset(forced)


def connected_component(seed, edges):
    component = seed
    while True:
        nxt = component
        for e in edges:
            if e & component:
                nxt |= e
        if nxt == component:
            return component
        component = nxt


def recognize(n, supports, required):
    pending = set(supports)-{0}
    active = set(required)-{0}
    certificate = {}
    if not laminar(active):
        return None
    while pending:
        universe = connected_component(min(pending), pending|active)
        if universe in active:
            active.remove(universe)
            continue
        local = sorted(s for s in pending if s & universe)
        mandatory = {d for d in active if d & universe}
        for s in local:
            loss = universe ^ s
            if close(local, mandatory|{loss}) is not None:
                certificate[s] = (universe, loss)
                pending.remove(s)
                if loss:
                    active.add(loss)
                break
        else:
            return None
    return certificate


def validate(supports, required, certificate):
    if certificate is None:
        return False
    clades = list(required)
    for s in set(supports)-{0}:
        a,b = certificate[s]
        assert not b & s and a == s|b
        clades.extend((a,b))
    return laminar(clades)


def validate_event_tree(n, supports, required, certificate):
    """Build an explicit hierarchy and trace gains/losses to taxon leaves."""
    supports = tuple(supports)
    required = tuple(required)
    universe = (1 << n)-1
    hierarchy = {universe} | {1 << t for t in range(n)} | set(required)
    for a,b in certificate.values():
        hierarchy.update((a,b))
    hierarchy.discard(0)
    initial = ((1 << len(required))-1) << len(supports)
    at = {}
    for clade in sorted(hierarchy,key=lambda x:(-x.bit_count(),x)):
        ancestors = [h for h in hierarchy if h != clade and h & clade == clade]
        parent = min(ancestors,key=int.bit_count) if ancestors else None
        state = at[parent] if parent is not None else initial
        for j,s in enumerate(supports):
            a,b = certificate[s]
            if a == clade:
                assert not state & (1 << j)
                state |= 1 << j
            if b == clade:
                assert state & (1 << j)
                state ^= 1 << j
        for j,d in enumerate(required,len(supports)):
            if d == clade:
                assert state & (1 << j)
                state ^= 1 << j
        at[clade] = state
    for t in range(n):
        target = sum(int(bool(s & (1 << t))) << j for j,s in enumerate(supports))
        target |= sum(int(not d & (1 << t)) << j for j,d in enumerate(required,len(supports)))
        assert at[1 << t] == target
    return True


def main():
    start = time.perf_counter()
    closure_cases = greedy_cases = false_instances = tree_witnesses = 0
    per_n = []
    for n in range(1,5):
        universe = (1 << n)-1
        supports = list(range(1,universe+1))
        required = [()] + [(d,) for d in supports]
        if n <= 3:
            required += [x for x in combinations(supports,2) if laminar(x)]
        tested = 0
        families = [x for size in range(min(3,len(supports))+1)
                    for x in combinations(supports,size)]
        if n == 4:
            families += [tuple(s for s in supports if s.bit_count()==2)]
        for family in families:
            plain = exact(n,family,())
            for prescribed in required:
                wanted = exact(n,family,prescribed)
                prediction = plain and close(family,prescribed) is not None
                assert prediction == wanted, ('extension',n,family,prescribed)
                result = recognize(n,family,prescribed)
                assert (result is not None) == wanted, ('recognizer',n,family,prescribed)
                if result is not None:
                    assert validate(family,prescribed,result)
                    assert validate_event_tree(n,family,prescribed,result)
                    tree_witnesses += 1
                false_instances += not wanted
                closure_cases += 1
                greedy_cases += 1
                tested += 1
        per_n.append({'n':n,'support_families':len(families),
                      'prescribed_families':len(required),'instances':tested})
    return {'status':'PASS','closure_equivalence_instances':closure_cases,
            'recognizer_instances':greedy_cases,'incompatible_instances':false_instances,
            'event_tree_witnesses':tree_witnesses,
            'coverage':per_n,'elapsed_seconds':round(time.perf_counter()-start,6),
            'taxa_max':4,'all_n_proof_is_separate':True,
            'external_code_imported':False,'large_scans':0}


if __name__ == '__main__':
    result = main()
    Path(__file__).with_name('checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
