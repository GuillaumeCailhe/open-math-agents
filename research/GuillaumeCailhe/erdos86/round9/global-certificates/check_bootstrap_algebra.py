"""Independent exact algebra checks for the root induction; no2^24 enumeration."""
import ctypes
from ctypes import wintypes
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import random
import time


def product(a, b):
    out = set()
    for x in a:
        for y in b:
            z = x | y
            if z in out:
                out.remove(z)
            else:
                out.add(z)
    return out


def value(q, x):
    return sum((m & x) == m for m in q) & 1


def quadratic_bias(q):
    """Sum out an interacting pair exactly, keeping a rational normalized mean."""
    q = set(q)
    scale = Fraction(1)
    while True:
        pair = next((m for m in q if m.bit_count() == 2), None)
        if pair is None:
            return Fraction(0) if any(q - {0}) else scale * (-1 if 0 in q else 1)
        i = pair & -pair
        j = pair ^ i
        aa = {m ^ i for m in q if m & i and not m & j}
        bb = {m ^ j for m in q if m & j and not m & i}
        rest = {m for m in q if not m & pair}
        q = rest ^ product(aa, bb)
        scale /= 2


def matrix_rank(rows):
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


def polar_rank(q, n):
    rows = [0] * n
    for m in q:
        if m.bit_count() == 2:
            a = m & -m
            b = m ^ a
            rows[a.bit_length() - 1] ^= b
            rows[b.bit_length() - 1] ^= a
    return matrix_rank(rows)


def random_quad(n, rng, excluded=None):
    live = [i for i in range(n) if i != excluded]
    mons = [0] + [1 << i for i in live]
    mons += [(1 << i) | (1 << j) for i in live for j in live if i < j]
    return {m for m in mons if rng.randrange(2)}


def combo(qs, mask):
    out = set()
    for i, q in enumerate(qs):
        if mask >> i & 1:
            out ^= q
    return out


def branch_maps(n, own, p, s):
    blocks = [list(range(own)), list(range(own + 1, n))]
    values = [p, s]
    pivots = {block[0] for block in blocks if block}
    maps = [{1 << i} for i in range(n)]
    for block, b in zip(blocks, values):
        if not block:
            assert b == 0
            continue
        maps[block[0]] = {1 << i for i in block[1:]}
        if b:
            maps[block[0]].add(0)
    return maps, len(pivots)


def restrict(q, maps):
    out = set()
    for m in q:
        term = {0}
        while m:
            bit = m & -m
            m ^= bit
            term = product(term, maps[bit.bit_length() - 1])
        out ^= term
    return out


def check_bias_engine(rng):
    count = 0
    for n in range(7):
        for _ in range(90):
            q = random_quad(n, rng)
            brute = Fraction(sum(1 - 2 * value(q, x) for x in range(1 << n)), 1 << n)
            assert quadratic_bias(q) == brute
            count += 1
    return count


def affine_bit(code, p, s):
    return (code & 1) ^ ((code >> 1 & 1) * p) ^ ((code >> 2 & 1) * s)


def check_regular_grid(rng):
    n, threshold = 24, 18
    tau = Fraction(1, 128)
    cases = restrictions = positive = sharp_quarter = 0
    min_rank = n
    for own in [0, 11, 23]:
        for _ in range(3):
            while True:
                qs = [random_quad(n, rng, own) for _ in range(3)]
                combos = [combo(qs, mask) for mask in range(8)]
                ranks = [polar_rank(q, n) for q in combos]
                if min(ranks[1:]) >= threshold:
                    break
            min_rank = min(min_rank, min(ranks[1:]))
            branches = [(p, s) for p in ([0] if own == 0 else [0, 1])
                        for s in ([0] if own == n - 1 else [0, 1])]
            means = {}
            for p, s in branches:
                maps, codim = branch_maps(n, own, p, s)
                for mask, q in enumerate(combos):
                    qq = restrict(q, maps)
                    rr = polar_rank(qq, n)
                    assert rr >= ranks[mask] - 2 * codim
                    means[p, s, mask] = quadratic_bias(qq)
                    if mask:
                        assert abs(means[p, s, mask]) <= tau
                    restrictions += 1
            tests = [([2, 4, 6], 0)] + [([rng.randrange(8) for _ in range(3)], rng.randrange(16))
                                        for _ in range(250)]
            for hs, g in tests:
                mu, grid = Fraction(0), Fraction(0)
                for p, s in branches:
                    hmask = sum(affine_bit(code, p, s) << a for a, code in enumerate(hs))
                    sign = 1 - 2 * (g >> (p + 2 * s) & 1)
                    mu += sign * means[p, s, hmask] / len(branches)
                    if hmask == 0:
                        grid += Fraction(sign, len(branches))
                assert (4 * grid).denominator == 1
                assert abs(mu - grid) <= tau
                if mu >= Fraction(1, 16):
                    assert grid >= Fraction(1, 4)
                    assert mu >= Fraction(1, 4) - tau
                    positive += 1
                if own == 11 and hs == [2, 4, 6] and g == 0:
                    assert grid == Fraction(1, 4)
                    sharp_quarter += 1
                cases += 1
    return {"variables": n, "quadratic_families": 9, "all_combination_min_rank": min_rank,
            "branch_restrictions": restrictions, "grid_cases": cases,
            "positive_cases_amplified": positive, "genuine_quarter_grid_examples": sharp_quarter,
            "tau": "1/128", "full_cube_enumerated": False}


def check_factor_reduction(rng):
    points = cases = 0
    n = 8
    for _ in range(40):
        # A rank<=2 quadratic plus a possible independent linear offset.
        a, b, c = [rng.randrange(1 << n) for _ in range(3)]
        aa = {1 << i for i in range(n) if a >> i & 1}
        bb = {1 << i for i in range(n) if b >> i & 1}
        cc = {1 << i for i in range(n) if c >> i & 1}
        low = product(aa, bb) ^ cc
        assert polar_rank(low, n) <= 2
        q1, q3 = random_quad(n, rng), random_quad(n, rng)
        qs = [q1, q1 ^ low, q3]
        hs = [rng.randrange(8) for _ in range(3)]
        g = rng.randrange(16)
        for x in range(1 << n):
            p, s = (x & 15).bit_count() & 1, (x >> 4).bit_count() & 1
            hv = [affine_bit(code, p, s) for code in hs]
            gv = g >> (p + 2 * s) & 1
            old = gv ^ (hv[0] * value(qs[0], x)) ^ (hv[1] * value(qs[1], x)) ^ (hv[2] * value(qs[2], x))
            low_truth = (((a & x).bit_count() & 1) * ((b & x).bit_count() & 1)) ^ ((c & x).bit_count() & 1)
            new_g = gv ^ (hv[0] * low_truth)
            new = new_g ^ ((hv[1] ^ hv[0]) * value(qs[1], x)) ^ (hv[2] * value(qs[2], x))
            assert old == new
            points += 1
        cases += 1
    return {"reductions": cases, "exact_phase_equalities": points}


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
    rng = random.Random(860091)
    out = {"status": "PASS", "bias_engine_bruteforce_cases": check_bias_engine(rng),
           "regular_grid": check_regular_grid(rng), "factor_reduction": check_factor_reduction(rng),
           "scope": "independent bounded algebra tests, not a finite proof of the asymptotic theorem"}
    out["seconds"] = time.perf_counter() - start
    out["source_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
