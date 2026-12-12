"""Bounded exact regression checks; the all-dimension proof is in PROOF.md."""
import ctypes
from ctypes import wintypes
import hashlib
import itertools
import json
import os
from pathlib import Path
import random
import time


def span(vectors):
    s = {0}
    for v in vectors:
        s |= {x ^ v for x in s}
    return frozenset(s)


def dim(s):
    assert len(s) and not len(s) & (len(s) - 1)
    return len(s).bit_length() - 1


def F(r, m):
    a = m
    for j in range(1, r + 1):
        a = (m - 1) + ((1 << (j * (m - 1))) - 1) * a
    return a


def sunflower(spaces, r, m):
    """Return original indices and full core, mirroring the induction proof."""
    assert len(spaces) >= F(r, m)
    assert all(dim(v) <= r for v in spaces)
    if r == 0:
        return list(range(m)), frozenset({0})
    selected = []
    total = frozenset({0})
    for i, v in enumerate(spaces):
        if v & total == {0}:
            selected.append(i)
            total = span(total | v)
            if len(selected) == m:
                return selected, frozenset({0})
    selected_set = set(selected)
    remaining = [i for i in range(len(spaces)) if i not in selected_set]
    assert all(len(spaces[i] & total) > 1 for i in remaining)
    counts = {v: [] for v in total if v}
    for i in remaining:
        for v in spaces[i] & total:
            if v:
                counts[v].append(i)
    v, indices = max(counts.items(), key=lambda item: len(item[1]))
    assert len(indices) >= F(r - 1, m)
    pivot = 1 << (v.bit_length() - 1)
    quot = [frozenset(x ^ v if x & pivot else x for x in spaces[i])
            for i in indices]
    child_indices, child_core = sunflower(quot, r - 1, m)
    return [indices[i] for i in child_indices], span(set(child_core) | {v})


def verify_sunflower(spaces, indices, core):
    assert len(set(indices)) == len(indices)
    assert all(core <= spaces[i] for i in indices)
    total = span(itertools.chain.from_iterable(spaces[i] for i in indices))
    assert dim(total) == dim(core) + sum(dim(spaces[i]) - dim(core) for i in indices)


def all_subspaces(n):
    todo = [frozenset({0})]
    seen = set(todo)
    for s in todo:
        for v in range(1 << n):
            t = span(set(s) | {v})
            if t not in seen:
                seen.add(t)
                todo.append(t)
    return todo


def check_sunflowers(rng):
    cases = 0
    subs = all_subspaces(4)
    assert len(subs) == 67
    for r, m in [(0, 2), (0, 5), (1, 2), (1, 3), (1, 5),
                 (2, 2), (2, 3), (2, 4), (3, 3)]:
        allowed = [s for s in subs if dim(s) <= r]
        for mode in range(8):
            if mode == 0:
                spaces = [allowed[-1]] * F(r, m)
            elif mode == 1:
                spaces = [frozenset({0})] * F(r, m)
            else:
                spaces = rng.choices(allowed, k=F(r, m))
            indices, core = sunflower(spaces, r, m)
            assert len(indices) == m
            verify_sunflower(spaces, indices, core)
            cases += 1
    # Nonzero common core with distinct independent petals.
    spaces = [span([1, 1 << (i + 1)]) for i in range(3)]
    verify_sunflower(spaces, [0, 1, 2], frozenset({0, 1}))
    # Pairwise-disjoint lines need not be mutually independent.
    lines = [span([1]), span([2]), span([3])]
    assert all(lines[i] & lines[j] == {0} for i in range(3) for j in range(i))
    assert dim(span(itertools.chain.from_iterable(lines))) == 2 < 3
    return cases + 1


def dot(a, x):
    return (a & x).bit_count() & 1


def walsh_span(values):
    n = len(values).bit_length() - 1
    support = [a for a in range(1 << n)
               if sum(v * (-1 if dot(a, x) else 1) for x, v in enumerate(values))]
    return span(support)


def check_quadratics():
    cases = unbalanced = balanced_linear = 0
    for n in range(5):
        monomials = [0] + [1 << i for i in range(n)]
        pairs = [(i, j) for i in range(n) for j in range(i)]
        monomials += [(1 << i) | (1 << j) for i, j in pairs]
        for mask in range(1 << len(monomials)):
            active = [monomials[i] for i in range(len(monomials)) if mask >> i & 1]
            q = [sum((x & a) == a for a in active) & 1 for x in range(1 << n)]
            signs = [1 - 2 * b for b in q]
            radical = [a for a in range(1 << n)
                       if all(q[x ^ a] ^ q[x] ^ q[a] ^ q[0] == 0
                              for x in range(1 << n))]
            rank = n - dim(radical)
            bias_numerator = sum(signs)
            rhs = sum(1 - 2 * (q[a] ^ q[0]) for a in radical) * (1 << n)
            assert bias_numerator ** 2 == rhs
            assert rank % 2 == 0
            if bias_numerator:
                unbalanced += 1
                assert bias_numerator ** 2 * (1 << rank) == (1 << (2 * n))
                assert all(q[a] == q[0] for a in radical)
                assert all(q[x ^ a] == q[x] for a in radical for x in range(1 << n))
                v = walsh_span(signs)
                assert dim(v) == rank
                assert all(dot(a, k) == 0 for a in v for k in radical)
                for i in range(n):
                    if all(q[x] == q[x ^ (1 << i)] for x in range(1 << n)):
                        assert all(a & (1 << i) == 0 for a in v)
            elif rank < n:
                balanced_linear += 1
            cases += 1
    return {"polynomials": cases, "unbalanced": unbalanced,
            "balanced_with_nontrivial_radical": balanced_linear}


def check_cube3():
    n = 3
    edges = [(i, x) for i in range(n) for x in range(1 << n) if not x >> i & 1]
    edge_index = {edge: j for j, edge in enumerate(edges)}
    squares = []
    for i in range(n):
        for j in range(i):
            for x in range(1 << n):
                if not x & ((1 << i) | (1 << j)):
                    squares.append(sum(1 << edge_index[e] for e in
                                       [(i, x), (i, x ^ (1 << j)),
                                        (j, x), (j, x ^ (1 << i))]))
    graphs = fibres = independence = 0
    for mask in range(1 << len(edges)):
        if any(mask & square == square for square in squares):
            continue
        graphs += 1
        fs = [[(mask >> edge_index[i, x & ~(1 << i)]) & 1 for x in range(1 << n)]
              for i in range(n)]
        vs = [walsh_span(f) for f in fs]
        for m in [2, 3]:
            for inds in itertools.combinations(range(n), m):
                core = frozenset.intersection(*(vs[i] for i in inds))
                total = span(itertools.chain.from_iterable(vs[i] for i in inds))
                if dim(total) != dim(core) + sum(dim(vs[i]) - dim(core) for i in inds):
                    continue
                assert all(not a & sum(1 << i for i in inds) for a in core)
                groups = {}
                for x in range(1 << n):
                    key = tuple(dot(a, x) for a in sorted(core))
                    groups.setdefault(key, []).append(x)
                for xs in groups.values():
                    fibres += 1
                    numerators = [sum(fs[i][x] for x in xs) for i in inds]
                    assert sum(2 * num > len(xs) for num in numerators) <= 1
                    assert 2 * sum(numerators) <= (m + 1) * len(xs)
                    for i, j in itertools.combinations(inds, 2):
                        ai = {x for x in xs if fs[i][x] and fs[i][x ^ (1 << j)]}
                        aj = {x for x in xs if fs[j][x] and fs[j][x ^ (1 << i)]}
                        assert len(ai & aj) * len(xs) == len(ai) * len(aj)
                        independence += 1
    assert graphs == 2902
    return {"all_graphs": 4096, "C4_free_graphs": graphs,
            "sunflower_fibres": fibres, "conditional_event_independence": independence}


def main():
    if os.name == "nt":
        w = ctypes.WinDLL("kernel32")
        w.GetCurrentProcess.restype = wintypes.HANDLE
        h = w.GetCurrentProcess()
        w.SetPriorityClass.argtypes = [wintypes.HANDLE, wintypes.DWORD]
        w.SetProcessAffinityMask.argtypes = [wintypes.HANDLE, ctypes.c_size_t]
        assert w.SetPriorityClass(h, 0x4000)
        assert w.SetProcessAffinityMask(h, 1)
    start = time.perf_counter()
    out = {"status": "PASS", "sunflower_extractions": check_sunflowers(random.Random(86005)),
           "quadratics": check_quadratics(), "cube3": check_cube3(),
           "scope": "bounded exact regression checks, not a finite proof of all dimensions"}
    out["seconds"] = time.perf_counter() - start
    out["source_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
