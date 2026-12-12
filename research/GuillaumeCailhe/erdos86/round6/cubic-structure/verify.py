"""Bounded exact tests of common-control retractions; standard library only."""
import ctypes
from ctypes import wintypes
import hashlib
import json
import os
from pathlib import Path
import random
import time


def dot(a, x):
    return (a & x).bit_count() & 1


def span(vs):
    out = {0}
    for a in vs:
        out |= {x ^ a for x in out}
    return frozenset(out)


def basis(vs):
    bs = []
    s = {0}
    for a in sorted(vs):
        if a not in s:
            bs.append(a)
            s |= {x ^ a for x in s}
    return bs


def subspaces(n):
    todo = [frozenset({0})]
    seen = set(todo)
    for s in todo:
        for a in range(1 << n):
            t = span(set(s) | {a})
            if t not in seen:
                seen.add(t)
                todo.append(t)
    return todo


def degree(values):
    coeff = list(values)
    n = len(values).bit_length() - 1
    assert len(values) == 1 << n
    for i in range(n):
        for x in range(1 << n):
            if x >> i & 1:
                coeff[x] ^= coeff[x ^ (1 << i)]
    return max((x.bit_count() for x, c in enumerate(coeff) if c), default=-1)


def fibres(u, n):
    ub = basis(u)
    groups = {}
    for x in range(1 << n):
        label = tuple(dot(a, x) for a in ub)
        groups.setdefault(label, []).append(x)
    kernel = groups[(0,) * len(ub)]
    kb = basis(kernel)
    out = []
    for xs in groups.values():
        origin = xs[0]
        ordered = [origin ^ sum_basis(kb, v) for v in range(1 << len(kb))]
        assert set(ordered) == set(xs)
        out.append(ordered)
    return out


def sum_basis(bs, mask):
    out = 0
    for j, a in enumerate(bs):
        if mask >> j & 1:
            out ^= a
    return out


def check_retractions():
    functions = fibres_checked = map_checks = 0
    for n in range(1, 5):
        spaces = subspaces(n)
        for i in range(n):
            bit = 1 << i
            for u in spaces:
                ui = frozenset(a for a in u if not a & bit)
                af = fibres(u, n)
                bf = fibres(ui, n)
                children = [[a for a in af if a[0] in set(b)] for b in bf]
                assert all(set().union(*(set(a) for a in aa)) == set(b)
                           for aa, b in zip(children, bf))
                a0 = next((a for a in u if a & bit), None)
                if a0 is not None:
                    for b in bf:
                        for c in range(2):
                            target = {x for x in b if dot(a0, x) == c}
                            image = {x ^ ((dot(a0, x) ^ c) << i) for x in b}
                            assert image == target
                            assert all(dot(a, x) == dot(a, x ^ bit) for a in ui for x in b)
                            map_checks += len(b)
                # Every Boolean edge exponent on Q_n, not merely random cubics.
                compressed = [x & ~bit for x in range(1 << n)]
                positions = {a: j for j, a in enumerate(sorted(set(compressed)))}
                for truth in range(1 << (1 << (n - 1))):
                    q = [truth >> positions[x] & 1 for x in compressed]
                    functions += 1
                    for b, aa in zip(bf, children):
                        deg_b = degree([q[x] for x in b])
                        max_deg_a = max(degree([q[x] for x in a]) for a in aa)
                        assert deg_b == max_deg_a
                        if a0 is not None:
                            for x in b:
                                assert q[x] == q[x ^ ((dot(a0, x) ^ 1) << i)]
                        fibres_checked += 1
    return {"edge_function_space_pairs": functions,
            "exact_fibre_degree_equalities": fibres_checked,
            "retraction_map_points": map_checks}


def check_affine_class_closure():
    rng = random.Random(860061)
    maps = 0
    for _ in range(300):
        n, k, t = 5, 3, 3
        qmons = [0] + [1 << i for i in range(n)]
        qmons += [(1 << i) | (1 << j) for i in range(n) for j in range(i)]
        qmons = [a for a in qmons if rng.randrange(2)]
        ls = [(rng.randrange(1 << n), rng.randrange(2)) for _ in range(t)]
        truth = rng.randrange(1 << (1 << t))
        offset = rng.randrange(1 << n)
        columns = [rng.randrange(1 << n) for _ in range(k)]
        images = [offset ^ sum_basis(columns, x) for x in range(1 << k)]
        qp = [sum((x & a) == a for a in qmons) & 1 for x in images]
        lp = [[dot(a, x) ^ c for x in images] for a, c in ls]
        assert degree(qp) <= 2
        assert all(degree(v) <= 1 for v in lp)
        pulled = [qp[x] ^ (truth >> sum(lp[j][x] << j for j in range(t)) & 1)
                  for x in range(1 << k)]
        for x, y in enumerate(images):
            original = (sum((y & a) == a for a in qmons) & 1) ^ (
                truth >> sum((dot(a, y) ^ c) << j for j, (a, c) in enumerate(ls)) & 1)
            assert original == pulled[x]
        maps += 1
    return {"arbitrary_affine_pullbacks_of_C3": maps}


def check_partition():
    rng = random.Random(860062)
    patterns = stable_checks = 0
    for n in range(1, 9):
        for _ in range(50):
            u = span(rng.randrange(1 << n) for _ in range(rng.randrange(5)))
            ub = basis(u)
            classes = {}
            for i in range(n):
                lam = tuple(a >> i & 1 for a in ub)
                classes.setdefault(lam, []).append(i)
            assert len(classes) <= 1 << len(ub)
            for inds in classes.values():
                i = inds[0]
                ui = frozenset(a for a in u if not a >> i & 1)
                assert all(not a >> j & 1 for a in ui for j in inds)
                for outside in range(1 << n):
                    outside &= ~sum(1 << j for j in inds)
                    labels = {tuple(dot(a, outside ^ sum_basis([1 << j for j in inds], z))
                                    for a in basis(ui)) for z in range(1 << len(inds))}
                    assert len(labels) == 1
                    stable_checks += 1
                patterns += 1
    return {"nonempty_direction_classes": patterns,
            "coordinate_subcube_core_stability": stable_checks}


def check_strict_extension():
    rows = []
    for r in range(1, 5):
        n = 2 * r + 1
        p = [((x & 1) * (sum(((x >> (2 * a + 1)) & 1) * ((x >> (2 * a + 2)) & 1)
                                  for a in range(r)) & 1)) for x in range(1 << n)]
        assert degree(p) == 3
        assert degree(p[0::2]) == -1
        assert degree(p[1::2]) == 2
        derivative_degrees = [degree([p[x ^ b] ^ p[x] for x in range(1 << n)])
                              for b in range(1 << n)]
        assert derivative_degrees[0] == -1
        assert all(d == 2 for d in derivative_degrees[1:])
        rows.append({"r": r, "common_control_dimension": 1,
                     "minimum_individual_perturbation_dimension": n,
                     "nonzero_derivatives_of_degree_2": (1 << n) - 1})
    return rows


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
    out = {"status": "PASS", "retractions": check_retractions(),
           "class_closure": check_affine_class_closure(), "partition": check_partition(),
           "strict_extension": check_strict_extension(),
           "scope": "bounded exact checks; proof and remaining common-control hypothesis in PROOF.md"}
    out["seconds"] = time.perf_counter() - start
    out["source_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
