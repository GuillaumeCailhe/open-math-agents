"""Small exact consistency checks, including rational total variation."""
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            p = row.bit_length() - 1
            if p not in pivots:
                pivots[p] = row
                break
            row ^= pivots[p]
    return len(pivots)


def paired_s(x, B):
    return sum(((x >> (2*a)) & 1) * ((x >> (2*a+1)) & 1)
               for a in range(B)) & 1


def quartic_r(x, B):
    occupied_pairs = sum(((x >> (2*a)) & 3) == 3 for a in range(B))
    return (occupied_pairs * (occupied_pairs - 1) // 2) & 1


def graph_phase(x, i, B):
    prefix = (x & ((1 << i) - 1)).bit_count() & 1
    # The selected even-indexed u directions receive constant 1.
    pair_index = i // 2 + 1
    c = int(i % 2 == 0 and pair_index % 2 == 0)
    return prefix ^ quartic_r(x, B) ^ quartic_r(x ^ (1 << i), B) ^ c


def moving_core_checks():
    B = 4
    n = 2 * B
    chosen = [2, 4]  # mathematical pair indices, starting from one
    sums = {a: 0 for a in chosen}
    square_count = 0
    shifts = 0
    for x in range(1 << n):
        S = paired_s(x, B)
        for a in chosen:
            i, j = 2*(a-1), 2*(a-1)+1
            u, v = (x >> i) & 1, (x >> j) & 1
            ell = (x & ((1 << i) - 1)).bit_count() & 1
            q = graph_phase(x, i, B)
            assert q == (ell ^ (v*S) ^ (u*v) ^ 1)
            assert q == graph_phase(x ^ (1 << i), i, B)
            assert (S ^ paired_s(x ^ (1 << i), B)) == v
            shifts += v
            sums[a] += 1 - 2*q
        for j in range(n):
            for i in range(j):
                if x & ((1 << i) | (1 << j)):
                    continue
                c = (graph_phase(x, i, B) ^ graph_phase(x ^ (1 << j), i, B)
                     ^ graph_phase(x, j, B) ^ graph_phase(x ^ (1 << i), j, B))
                assert c == 1
                square_count += 1
    assert all(s == (1 << B) for s in sums.values())
    rows = []
    for a in chosen:
        i = 2*(a-1)
        rows.extend([1 << i, 1 << (i+1), (1 << i) - 1])
    assert rank(rows) == 6
    # Matrix rows of the polar form of S swap each matched coordinate.
    assert rank([1 << (i ^ 1) for i in range(n)]) == 2*B
    return {"B": B, "all_odd_squares": square_count,
            "petal_linear_rank": 6, "core_bilinear_rank": 2*B,
            "nonzero_core_shifts": shifts,
            "selected_biases": {str(a): str(Fraction(s, 1 << n))
                                for a, s in sums.items()}}


def conditional_tv_check():
    # Six disjoint matched pairs. Every nonzero combination of Q1,Q2
    # consists of four paired products and has bilinear rank eight.
    # Condition on x_0, so q=2, ell=1, R=8 and eta=3/16.
    counts = {0: Counter(), 1: Counter()}
    for x in range(1 << 12):
        pairs = [((x >> (2*a)) & 1) * ((x >> (2*a+1)) & 1)
                 for a in range(6)]
        Q1 = sum(pairs[:4]) & 1
        Q2 = sum(pairs[2:]) & 1
        counts[x & 1][(Q1, Q2)] += 1
    result = {}
    for bit, counter in counts.items():
        size = sum(counter.values())
        tv = sum(abs(Fraction(counter[(a,b)], size) - Fraction(1, 4))
                 for a in range(2) for b in range(2)) / 2
        assert tv <= Fraction(3, 16)
        result[str(bit)] = str(tv)
    return {"q": 2, "ell": 1, "R": 8,
            "proved_bound": "3/16", "actual_TV_on_fibres": result}


if __name__ == "__main__":
    result = {"status": "PASS", "moving_core": moving_core_checks(),
              "conditional_TV": conditional_tv_check(),
              "fixed_bias_direction_bound_proved": False,
              "all_gauge_searches": 0}
    Path(__file__).with_name("checks.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
