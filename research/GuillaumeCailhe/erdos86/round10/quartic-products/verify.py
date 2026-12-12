"""Bounded exact quartic checks; standard library plus same-folder helper only."""
import ctypes
from ctypes import wintypes
from fractions import Fraction
import hashlib
import itertools
import json
import os
from pathlib import Path
import random
import time
import quadratic_algebra as qa


def truth_quad(n, rng):
    q = qa.random_quad(n, rng)
    return [qa.value(q, x) for x in range(1 << n)]


def all_quadratics(n):
    mons = [0] + [1 << i for i in range(n)]
    mons += [(1 << i) | (1 << j) for i in range(n) for j in range(i)]
    return [[sum(((x & m) == m) for j, m in enumerate(mons) if mask >> j & 1) & 1
             for x in range(1 << n)] for mask in range(1 << len(mons))]


def mean(values):
    return Fraction(sum(1 - 2 * v for v in values), len(values))


def truth_rank(v):
    n = len(v).bit_length() - 1
    rows = [sum((v[(1 << i) ^ (1 << j)] ^ v[1 << i] ^ v[1 << j] ^ v[0]) << j
                for j in range(n)) for i in range(n)]
    return qa.matrix_rank(rows)


def check_normalforms(rng):
    cases = positives = negative_offset = point_checks = 0
    small = all_quadratics(2)
    tests = [(2, a, b, c) for a, b, c in itertools.product(small, repeat=3)]
    for n in [3, 4]:
        tests += [(n, truth_quad(n, rng), truth_quad(n, rng), truth_quad(n, rng)) for _ in range(600)]
    for n, u, v, a in tests:
        cases += 1
        original = [x * y ^ z for x, y, z in zip(u, v, a)]
        mu = mean(original)
        combos = [[z ^ (b * x) ^ (c * y) for x, y, z in zip(u, v, a)]
                  for b, c in itertools.product(range(2), repeat=2)]
        mus = [mean(s) for s in combos]
        assert mu == (mus[0] + mus[2] + mus[1] - mus[3]) / 2
        if mu <= 0:
            continue
        positives += 1
        index = max(range(4), key=lambda i: abs(mus[i]))
        b, c = list(itertools.product(range(2), repeat=2))[index]
        s = combos[index]
        assert abs(mus[index]) >= mu / 2
        r = truth_rank(s)
        assert mus[index] ** 2 * (1 << r) == 1
        assert mu ** 2 * (1 << r) <= 4
        if mus[index] < 0:
            negative_offset += 1
        completed = [((x ^ c) * (y ^ b)) ^ z ^ (b * c) for x, y, z in zip(u, v, s)]
        assert completed == original
        point_checks += len(original)
    return {"triples_tested": cases, "positive_bias_normalforms": positives,
            "negative_chosen_offset_biases": negative_offset, "phase_equalities": point_checks}


def check_regular_branches(rng):
    n, threshold = 24, 18
    tau, error = Fraction(1, 128), Fraction(3, 256)
    product_cases = linear_cases = restrictions = quarter_examples = 0
    nonaffine_h = positive_product = positive_linear = 0
    for own in [0, 11, 23]:
        for _ in range(3):
            while True:
                qs = [qa.random_quad(n, rng, own) for _ in range(2)]
                combos = [qa.combo(qs, mask) for mask in range(4)]
                ranks = [qa.polar_rank(q, n) for q in combos]
                if min(ranks[1:]) >= threshold:
                    break
            branches = [(p, s) for p in ([0] if own == 0 else [0, 1])
                        for s in ([0] if own == n - 1 else [0, 1])]
            means = {}
            for p, s in branches:
                maps, codim = qa.branch_maps(n, own, p, s)
                for mask, q in enumerate(combos):
                    restricted = qa.restrict(q, maps)
                    assert qa.polar_rank(restricted, n) >= ranks[mask] - 2 * codim
                    means[p, s, mask] = qa.quadratic_bias(restricted)
                    if mask:
                        assert abs(means[p, s, mask]) <= tau
                    restrictions += 1
            for g in range(16):
                actual, grid = Fraction(0), Fraction(0)
                for p, s in branches:
                    sign = 1 - 2 * (g >> (p + 2 * s) & 1)
                    mu_uv = (1 + means[p, s, 1] + means[p, s, 2] - means[p, s, 3]) / 2
                    actual += sign * mu_uv / len(branches)
                    grid += Fraction(sign, 2 * len(branches))
                assert (4 * grid).denominator == 1
                assert abs(actual - grid) <= error
                if actual >= Fraction(1, 16):
                    assert grid >= Fraction(1, 4)
                    assert actual >= Fraction(1, 4) - error
                    positive_product += 1
                if own == 11 and g == 8:
                    assert grid == Fraction(1, 4)
                    quarter_examples += 1
                product_cases += 1
                for h in range(16):
                    actual, grid = Fraction(0), Fraction(0)
                    for p, s in branches:
                        sign = 1 - 2 * (g >> (p + 2 * s) & 1)
                        hv = h >> (p + 2 * s) & 1
                        actual += sign * (means[p, s, 1] if hv else 1) / len(branches)
                        if not hv:
                            grid += Fraction(sign, len(branches))
                    assert (4 * grid).denominator == 1
                    assert abs(actual - grid) <= tau
                    if actual >= Fraction(1, 16):
                        assert actual >= Fraction(1, 4) - tau
                        positive_linear += 1
                    nonaffine_h += (h.bit_count() & 1)
                    linear_cases += 1
    return {"variables": n, "families": 9, "branch_restrictions": restrictions,
            "product_grid_cases": product_cases, "product_positive_amplifications": positive_product,
            "genuine_quarter_examples": quarter_examples,
            "arbitrary_coefficient_cases": linear_cases, "nonaffine_coefficient_cases": nonaffine_h,
            "linear_positive_amplifications": positive_linear, "full_cube_enumerated": False}


def check_lowrank_cases(rng):
    cases = points = 0
    n = 8
    for _ in range(40):
        masks = [rng.randrange(1 << n) for _ in range(3)]
        linear = [{1 << i for i in range(n) if a >> i & 1} for a in masks]
        f = qa.product(linear[0], linear[1]) ^ linear[2]
        assert qa.polar_rank(f, n) <= 2
        q = qa.random_quad(n, rng)
        for lam in [1, 2, 3]:
            u, v = (f, q) if lam == 1 else (q, f) if lam == 2 else (q, q ^ f)
            for x in range(1 << n):
                fv, qv = qa.value(f, x), qa.value(q, x)
                actual = qa.value(u, x) * qa.value(v, x)
                assert actual == (fv if lam != 3 else 1 ^ fv) * qv
                points += 1
            cases += 1
    return {"three_case_reductions": cases, "pointwise_product_equalities": points}


def check_two_product_frontier():
    outputs = []
    coeffs = []
    for lam in range(16):
        total = 0
        for y in range(16):
            phase = ((y & 1) * (y >> 1 & 1)) ^ ((y >> 2 & 1) * (y >> 3 & 1))
            phase ^= (lam & y).bit_count() & 1
            total += 1 - 2 * phase
        coeffs.append(Fraction(total, 16))
    assert coeffs[0] == Fraction(1, 4)
    for r in [1, 4, 8, 16]:
        qs = []
        for a in range(4):
            start = a * (2 * r + 1)
            q = {1 << start}
            q |= {(1 << (start + 2 * j + 1)) | (1 << (start + 2 * j + 2)) for j in range(r)}
            qs.append(q)
        n = 4 * (2 * r + 1) + 2
        biases = [Fraction(1)] + [qa.quadratic_bias(qa.combo(qs, lam)) for lam in range(1, 16)]
        assert all(b == 0 for b in biases[1:])
        min_rank = min(qa.polar_rank(qa.combo(qs, lam), n) for lam in range(1, 16))
        assert min_rank == 2 * r
        product_bias = sum(c * b for c, b in zip(coeffs, biases))
        full_bias = product_bias * Fraction(1, 2)
        assert full_bias == Fraction(1, 8)
        outputs.append({"r": r, "variables": n, "minimum_combination_rank": min_rank,
                        "exact_phase_bias": "1/8", "full_cube_enumerated": False})
    return outputs


def main():
    if os.name == "nt":
        w = ctypes.WinDLL("kernel32")
        w.GetCurrentProcess.restype = wintypes.HANDLE
        handle = w.GetCurrentProcess()
        w.SetPriorityClass.argtypes = [wintypes.HANDLE, wintypes.DWORD]
        w.SetProcessAffinityMask.argtypes = [wintypes.HANDLE, ctypes.c_size_t]
        assert w.SetPriorityClass(handle, 0x4000)
        assert w.SetProcessAffinityMask(handle, 1)
    start = time.perf_counter()
    rng = random.Random(860101)
    out = {"status": "PASS", "normalforms": check_normalforms(rng),
           "regular_branches": check_regular_branches(rng),
           "lowrank_reductions": check_lowrank_cases(rng),
           "two_product_frontier": check_two_product_frontier(),
           "scope": "bounded exact checks; all-dimension proof in PROOF.md"}
    out["seconds"] = time.perf_counter() - start
    out["sources_sha256"] = {name: hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                              for name in ["verify.py", "quadratic_algebra.py"]}
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
