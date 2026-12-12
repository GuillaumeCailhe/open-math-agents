"""Exact bounded certificates, standard library only; no default file writes."""
import ctypes
from ctypes import wintypes
import hashlib
import itertools
import json
import os
from pathlib import Path
import random
import time


def rank(rows):
    pivots = {}
    for v in rows:
        while v:
            p = v.bit_length() - 1
            if p in pivots:
                v ^= pivots[p]
            else:
                pivots[p] = v
                break
    return len(pivots)


def span(vs):
    s = {0}
    for v in vs:
        s |= {x ^ v for x in s}
    return s


def basis(vs):
    bs, s = [], {0}
    for v in sorted(vs):
        if v not in s:
            bs.append(v)
            s |= {x ^ v for x in s}
    return bs


def xors(bs, mask):
    out = 0
    for i, v in enumerate(bs):
        if mask >> i & 1:
            out ^= v
    return out


def affine_order(points):
    origin = min(points)
    bs = basis({x ^ origin for x in points})
    out = [origin ^ xors(bs, m) for m in range(1 << len(bs))]
    assert set(out) == set(points)
    return out


def polar_rank(values):
    n = len(values).bit_length() - 1
    rows = [sum((values[(1 << i) ^ (1 << j)] ^ values[1 << i] ^
                 values[1 << j] ^ values[0]) << j for j in range(n)) for i in range(n)]
    return rank(rows)


def walsh_support_basis(values):
    signs = [1 - 2 * x for x in values]
    support = [a for a in range(len(values))
               if sum(s * (-1 if (a & x).bit_count() & 1 else 1) for x, s in enumerate(signs))]
    return basis(support)


def certificate(polys, n):
    k = len(polys)
    full = (1 << (1 << n)) - 1
    assert not common_zero(polys, full)
    leaves = []

    def visit(points, previous_d=k + 1):
        size = len(points)
        ones = (1 << size) - 1
        restrictions = [sum(((p >> x) & 1) << j for j, x in enumerate(points)) for p in polys]
        combos = []
        for mask in range(1, 1 << k):
            p = xors(restrictions, mask)
            if p == ones:
                leaves.append((points, mask))
                return
            if p:
                combos.append(p)
        d = rank(restrictions)
        assert d < previous_d and d > 0
        low = None
        for p in combos:
            values = [p >> x & 1 for x in range(size)]
            r = polar_rank(values)
            if r <= 2 * d - 2:
                forms = walsh_support_basis(values)
                assert len(forms) <= r + 1 <= 2 * d - 1
                low = (values, forms)
                break
        assert low is not None
        values, forms = low
        groups = {}
        for index, x in enumerate(points):
            key = tuple((a & index).bit_count() & 1 for a in forms)
            groups.setdefault(key, []).append(x)
        for xs in groups.values():
            local_values = {values[points.index(x)] for x in xs}
            assert len(local_values) == 1
            visit(affine_order(xs), d)

    visit(list(range(1 << n)))
    covered = set()
    for points, mask in leaves:
        assert not covered & set(points)
        covered |= set(points)
        assert n - (len(points).bit_length() - 1) <= k * k
        combo = xors(polys, mask)
        assert all(combo >> x & 1 for x in points)
    assert covered == set(range(1 << n))
    assert len(leaves) <= 1 << (k * k)
    return len(leaves)


def common_zero(polys, full):
    zeros = full
    for p in polys:
        zeros &= full ^ p
    return zeros


def quadratics(n):
    ms = [0] + [1 << i for i in range(n)]
    ms += [(1 << i) | (1 << j) for i in range(n) for j in range(i)]
    terms = [sum(((x & m) == m) << x for x in range(1 << n)) for m in ms]
    return [xors(terms, mask) for mask in range(1 << len(terms))]


def check_certificates():
    systems = leaves = 0
    qs = quadratics(3)
    full = 255
    for a in qs:
        for b in qs:
            if not common_zero([a, b], full):
                leaves += certificate([a, b], 3)
                systems += 1
    rng = random.Random(860081)
    qs4 = quadratics(4)
    for k in [3, 4]:
        for _ in range(600):
            ps = rng.choices(qs4, k=k)
            if not common_zero(ps, (1 << 16) - 1):
                leaves += certificate(ps, 4)
                systems += 1
    return {"empty_systems_certified": systems, "affine_leaves_checked": leaves,
            "all_ordered_quadratic_pairs_n3": len(qs) ** 2,
            "sampled_systems_n4": 1200}


def check_rank_sharpness_graphs():
    a, b = [], []
    for x in range(16):
        xx, yy, zz, ww = [(x >> i) & 1 for i in range(4)]
        av = 1 ^ ((1 ^ xx) * zz) ^ ((1 ^ yy) * ww)
        a.append(av)
        b.append(av ^ 1 ^ (xx * yy))
    assert polar_rank(a) == polar_rank(b) == 4
    assert sum(1 - 2 * x for x in a) == sum(1 - 2 * x for x in b) == -4
    assert all(av or bv for av, bv in zip(a, b))
    assert len({av ^ bv for av, bv in zip(a, b)}) == 2
    pa = sum(v << x for x, v in enumerate(a))
    pb = sum(v << x for x, v in enumerate(b))
    sharp_leaves = certificate([pa, pb], 4)
    outputs = []
    for padding in range(3):
        n = 6 + padding
        phases = [[1] * (1 << n) for _ in range(n)]
        for x in range(1 << n):
            s, t = x & 1, (x >> 1) & 1
            aux = (x >> 2) & 15
            phases[0][x] = t * a[aux]
            phases[1][x] = s * b[aux]
        bias = [sum(1 - 2 * v for v in phases[i]) for i in [0, 1]]
        assert bias == [3 * (1 << (n - 3))] * 2
        faces = 0
        for i in range(n):
            for j in range(i):
                for x in range(1 << n):
                    if not x & ((1 << i) | (1 << j)):
                        assert phases[i][x] or phases[i][x ^ (1 << j)] or phases[j][x] or phases[j][x ^ (1 << i)]
                        faces += 1
        outputs.append({"n": n, "bias_numerators": bias, "bias_denominator": 1 << n,
                        "square_faces_checked": faces})
    # High-rank complementary case, including arbitrarily many auxiliary pairs.
    high = []
    for r in range(3, 6):
        vals = [sum(((x >> (2 * j)) & 1) * ((x >> (2 * j + 1)) & 1)
                    for j in range(r)) & 1 for x in range(1 << (2 * r))]
        assert polar_rank(vals) == 2 * r
        assert sum(1 - 2 * v for v in vals) == 1 << r
        assert all(v or (v ^ 1) for v in vals)
        high.append({"rank": 2 * r, "quadratic_bias_numerator": 1 << r,
                     "quadratic_bias_denominator": 1 << (2 * r)})
    return {"sharp_rank4_graphs": outputs, "sharp_pair_certificate_leaves": sharp_leaves,
            "high_rank_complements": high}


def check_projected_core():
    outputs = []
    for r in range(1, 6):
        n = 2 * r + 4
        # Polar matrices suffice: Q_r on first2r coordinates; sa and tb on last4.
        def matrix(edges):
            return [sum(1 << j for a, b in edges for j in ([b] if i == a else [a] if i == b else []))
                    for i in range(n)]
        pairs = [(2 * j, 2 * j + 1) for j in range(r)]
        sa, tb = (2 * r, 2 * r + 1), (2 * r + 2, 2 * r + 3)
        ranks = [rank(matrix(edges)) for edges in [pairs + [sa, tb], pairs + [tb], pairs + [sa], [sa, tb]]]
        assert ranks == [2 * r + 4, 2 * r + 2, 2 * r + 2, 4]
        outputs.append(ranks)
    return outputs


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
    out = {"status": "PASS", "certificates": check_certificates(),
           "rank_sharpness": check_rank_sharpness_graphs(),
           "projected_core_ranks": check_projected_core(),
           "scope": "bounded exact checks; no global fixed-bias cubic alignment proved"}
    out["seconds"] = time.perf_counter() - start
    out["source_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
