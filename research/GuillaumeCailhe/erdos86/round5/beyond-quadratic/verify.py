"""Exact bounded checks; no sibling imports or third-party dependencies."""
import ctypes
from ctypes import wintypes
import hashlib
import itertools
import json
import os
from pathlib import Path
import random
import time


def span(vs):
    out = {0}
    for v in vs:
        out |= {a ^ v for a in out}
    return frozenset(out)


def dimension(vs):
    return len(span(vs)).bit_length() - 1


def walsh(signs):
    return [sum(s * (-1 if (a & x).bit_count() & 1 else 1)
                for x, s in enumerate(signs)) for a in range(len(signs))]


def subspaces(n):
    all_s = [frozenset({0})]
    seen = set(all_s)
    for s in all_s:
        for a in range(1 << n):
            t = span(set(s) | {a})
            if t not in seen:
                seen.add(t)
                all_s.append(t)
    return all_s


def basis(s):
    bs = []
    current = {0}
    for a in sorted(s):
        if a not in current:
            bs.append(a)
            current |= {x ^ a for x in current}
    return bs


def quadratics(n):
    ms = [0] + [1 << i for i in range(n)]
    ms += [(1 << i) | (1 << j) for i in range(n) for j in range(i)]
    for m in range(1 << len(ms)):
        active = [a for j, a in enumerate(ms) if m >> j & 1]
        yield [sum((x & a) == a for a in active) & 1 for x in range(1 << n)]


def check_perturbations():
    count = biased = gauge_checks = 0
    rng = random.Random(86006)
    for n in range(4):
        qs = list(quadratics(n))
        for u in subspaces(n):
            s = len(u).bit_length() - 1
            if s > 2:
                continue
            bs = basis(u)
            labels = [sum(((a & x).bit_count() & 1) << j for j, a in enumerate(bs))
                      for x in range(1 << n)]
            for truth in range(1 << (1 << s)):
                g = [1 - 2 * (truth >> labels[x] & 1) for x in range(1 << n)]
                for q in qs:
                    count += 1
                    qsigns = [1 - 2 * b for b in q]
                    qhat = walsh(qsigns)
                    supp = [a for a, v in enumerate(qhat) if v]
                    rank = len(supp).bit_length() - 1
                    assert len(supp) == 1 << rank
                    signs = [a * b for a, b in zip(qsigns, g)]
                    hhat = walsh(signs)
                    mu = hhat[0]
                    if mu:
                        biased += 1
                        assert set(supp) & u
                        v = span(a for a, c in enumerate(hhat) if c)
                        d = len(v).bit_length() - 1
                        assert d <= s + rank
                        assert mu * mu * (1 << rank) <= (1 << (2 * n + s))
                        assert mu * mu * (1 << d) <= (1 << (2 * n + 2 * s))
                # An arbitrary vertex gauge on this parity space has derivatives
                # on the same space, even if its truth table is not polynomial-small.
                if n:
                    i = rng.randrange(n)
                    dg = [g[x] * g[x ^ (1 << i)] for x in range(1 << n)]
                    assert all(not c or a in u for a, c in enumerate(walsh(dg)))
                    gauge_checks += 1
    return {"quadratic_plus_truth_table_cases": count, "biased": biased,
            "gauge_derivatives": gauge_checks}


def poly_difference(p, bit):
    out = 0
    while p:
        low = p & -p
        monomial = low.bit_length() - 1
        p ^= low
        if monomial & bit:
            out ^= 1 << (monomial ^ bit)
    return out


def translate_span_dim(p, n):
    pivots = {}
    todo = []

    def add(v):
        while v:
            pivot = v.bit_length() - 1
            if pivot in pivots:
                v ^= pivots[pivot]
            else:
                pivots[pivot] = v
                todo.append(v)
                return

    add(p)
    for v in todo:
        for i in range(n):
            add(poly_difference(v, 1 << i))
    return len(pivots)


def check_cubic_obstruction():
    rows = []
    for r in range(1, 5):
        n = 2 * r + 1
        q = [sum(((x >> (2 * t + 1)) & 1) * ((x >> (2 * t + 2)) & 1)
                 for t in range(r)) & 1 for x in range(1 << n)]
        p = [(x & 1) * q[x] for x in range(1 << n)]
        signs = [1 - 2 * b for b in p]
        mu = sum(signs)
        assert mu * (1 << (r + 1)) == ((1 << r) + 1) * (1 << n)
        periods = [a for a in range(1 << n) if all(p[x ^ a] == p[x] for x in range(1 << n))]
        assert periods == [0]
        d = dimension(a for a, c in enumerate(walsh(signs)) if c)
        assert d == n
        anf = sum(1 << (1 | (1 << (2 * t + 1)) | (1 << (2 * t + 2))) for t in range(r))
        td = translate_span_dim(anf, n)
        assert td == 4 * r + 4
        rows.append({"r": r, "variables": n, "bias_numerator": mu,
                     "bias_denominator": 1 << n, "parity_dimension": d,
                     "translate_span_dimension": td, "periods": periods})
    return rows


def check_nonlinear_sunflower_failure():
    values = [(x, y, z) for x, y, z in itertools.product(range(2), repeat=3)]
    aa = [x * y for x, y, z in values]
    bb = [x * z for x, y, z in values]
    assert aa.count(0) == bb.count(0) == 6
    assert sum(a == b == 0 for a, b in zip(aa, bb)) == 5
    fs = [[1 - ((1 - y) * (1 - z)), 1 - x * z, 1 - (1 - x) * y]
          for x, y, z in values]
    assert all(sum(f[i] for f in fs) == 6 for i in range(3))
    faces = []
    for i, j in itertools.combinations(range(3), 2):
        for x in range(8):
            bit_i, bit_j = 1 << (2 - i), 1 << (2 - j)
            if not x & (bit_i | bit_j):
                retained = fs[x][i] + fs[x ^ bit_j][i] + fs[x][j] + fs[x ^ bit_i][j]
                assert retained == 3
                faces.append(retained)
    assert len(faces) == 6
    # Polynomial coefficient representations: q_x=1+y+z+yz, q_y=xz, q_z=y+xy.
    # Monomial masks use x=bit0,y=bit1,z=bit2; polynomial coefficient bit m is x^m.
    polys = [(1 << 0) | (1 << 2) | (1 << 4) | (1 << 6),
             1 << 5, (1 << 2) | (1 << 3)]
    assert dimension(polys) == 3
    return {"A_zero_count_of_8": 6, "B_zero_count_of_8": 6,
            "AB_zero_count_of_8": 5, "Q3_edges": 9, "Q3_faces_retained_edges": faces,
            "polynomial_span_dimension": 3}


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
    out = {"status": "PASS", "perturbations": check_perturbations(),
           "cubic_obstruction": check_cubic_obstruction(),
           "nonlinear_sunflower_failure": check_nonlinear_sunflower_failure(),
           "scope": "bounded exact checks; all-dimension statements are proved in PROOF.md"}
    out["seconds"] = time.perf_counter() - start
    out["source_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
