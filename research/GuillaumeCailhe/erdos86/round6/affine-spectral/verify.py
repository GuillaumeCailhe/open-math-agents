"""Exact independent checks of the two-level obstruction; no eigensolver."""
import json
import math
from pathlib import Path


def phase(x, i, n):
    return ((x & ((1 << i) - 1)).bit_count() *
            (x >> (i + 1)).bit_count()) & 1


def sign(x, i, n):
    return 1 - 2 * phase(x, i, n)


def check_curvature():
    count = 0
    for n in range(2, 9):
        for j in range(n):
            for i in range(j):
                for x in range(1 << n):
                    if x & ((1 << i) | (1 << j)):
                        continue
                    actual = (phase(x, i, n) ^ phase(x ^ (1 << j), i, n)
                              ^ phase(x, j, n) ^ phase(x ^ (1 << i), j, n))
                    expected = ((x & ((1 << i) - 1)).bit_count()
                                + (x >> (j + 1)).bit_count()) & 1
                    assert actual == expected, (n, i, j, x)
                    count += 1
    return count


def check_levels():
    records = []
    edge_count = 0
    for n in range(2, 11):
        for k in range(2, n + 1, 2):
            upper = [x for x in range(1 << n) if x.bit_count() == k]
            lower = [x for x in range(1 << n) if x.bit_count() == k - 1]
            columns = {x: 0 for x in lower}
            # Accumulate (A v)(y) directly for v=indicator of the upper level,
            # retaining only y in the lower level. This is an integer witness.
            output = {x: 0 for x in lower}
            for x in upper:
                degree = 0
                for i in range(n):
                    y = x ^ (1 << i)
                    if y not in output:
                        continue
                    assert sign(x, i, n) == sign(y, i, n) == 1
                    output[y] += sign(y, i, n)
                    columns[y] += 1
                    degree += 1
                    edge_count += 1
                assert degree == k
            assert all(degree == n - k + 1 for degree in columns.values())
            numerator = sum(value * value for value in output.values())
            denominator = len(upper)
            bound_squared = k * (n - k + 1)
            assert numerator == bound_squared * denominator
            assert len(upper) == math.comb(n, k)
            assert len(lower) == math.comb(n, k - 1)
            records.append({"n": n, "k_even": k,
                            "norm_squared_lower_bound": bound_squared,
                            "integer_witness_numerator": numerator,
                            "integer_witness_denominator": denominator})
    return records, edge_count


def check_positive_squares():
    count = 0
    for n in range(2, 11):
        for x in range(1 << n):
            if x & (1 | (1 << (n - 1))):
                continue
            edges = [(x, 0), (x, n - 1),
                     (x ^ 1, n - 1), (x ^ (1 << (n - 1)), 0)]
            assert all(sign(y, i, n) == 1 for y, i in edges)
            count += 1
    return count


if __name__ == "__main__":
    records, edges = check_levels()
    result = {"status": "PASS", "curvature_squares": check_curvature(),
              "positive_two_level_edges": edges,
              "fully_positive_boundary_squares": check_positive_squares(),
              "integer_norm_witnesses": records,
              "eigenvalue_computations": 0,
              "uniform_sublinear_norm_lemma": "REFUTED by all-dimensional proof",
              "erdos86_solved": False}
    Path(__file__).with_name("checks.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "integer_norm_witnesses"}, indent=2))
