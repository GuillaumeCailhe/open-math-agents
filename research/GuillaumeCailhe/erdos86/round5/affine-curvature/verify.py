"""Small exact checks; no floating point and no asymptotic inference."""
import json
from collections import defaultdict
from pathlib import Path


def canonical(x, i, n, pattern, constants):
    below = (x & ((1 << i) - 1)).bit_count()
    above = (x >> (i + 1)).bit_count()
    if pattern == "110":
        q = above * (above - 1) // 2
    elif pattern == "101":
        q = below * above
    elif pattern == "011":
        q = below * (below - 1) // 2
    else:
        q = 0
    q += sum(constants[j, i] * ((x >> j) & 1) for j in range(i))
    return q & 1


def gauge(x):
    # Deliberately includes nonquadratic vertex phases.
    return ((x * 0x9E3779B1) ^ (x >> 2) ^ (x.bit_count() ** 3)).bit_count() & 1


def square_checks():
    total = 0
    for n in range(2, 8):
        constants = {(i, j): ((7 * i + 11 * j + i * j) % 3 == 0)
                     for j in range(n) for i in range(j)}
        for pattern in ("000", "110", "101", "011"):
            for use_gauge in (False, True):
                def phase(x, i):
                    return canonical(x, i, n, pattern, constants) ^ (
                        gauge(x) ^ gauge(x ^ (1 << i)) if use_gauge else 0)
                for j in range(n):
                    for i in range(j):
                        for x in range(1 << n):
                            if x & ((1 << i) | (1 << j)):
                                continue
                            actual = phase(x, i) ^ phase(x ^ (1 << j), i)
                            actual ^= phase(x, j) ^ phase(x ^ (1 << i), j)
                            expected = int(constants[i, j])
                            for k in range(n):
                                if k in (i, j):
                                    continue
                                triple = sorted((i, j, k))
                                index = (0 if (i, j) == tuple(triple[:2]) else
                                         1 if (i, j) == (triple[0], triple[2]) else 2)
                                expected ^= int(pattern[index]) * ((x >> k) & 1)
                            assert actual == expected, (n, pattern, x, i, j)
                            total += 1
    return total


def fourth_power_checks():
    count = 0
    for n in range(4, 9):
        for x in range(1 << n):
            v = {x: 1}
            for _ in range(4):
                out = defaultdict(int)
                for y, value in v.items():
                    for i in range(n):
                        if y & (1 << i):
                            continue
                        r = (y & ((1 << i) - 1)).bit_count()
                        out[y | (1 << i)] += value * (-1 if r * (r - 1) // 2 & 1 else 1)
                v = {y: value for y, value in out.items() if value}
            assert not v, (n, x, v)
            count += 1
    return count


if __name__ == "__main__":
    result = {"status": "PASS", "square_checks": square_checks(),
              "raising_fourth_power_start_vectors": fourth_power_checks(),
              "raising_dimensions": [4, 5, 6, 7, 8],
              "asymptotic_norm_bound_proved": False,
              "spectral_counterexample_proved": False}
    Path(__file__).with_name("checks.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
