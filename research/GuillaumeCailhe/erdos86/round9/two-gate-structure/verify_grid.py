"""A product-factor check of the conditioned rank grid, with exact fractions."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import json


def affine(c, a, b, p, s):
    return c ^ (a*p) ^ (b*s)


def branch_mean(lam1, lam2, p, s):
    # Q1=A+B, Q2=A+C with A six independent paired products,
    # B,C seven each. Every nonzero combination has global rank >=26.
    # Condition on one variable in each of A's first two pairs (P,S).
    ca, cb, cc = lam1 ^ lam2, lam1, lam2
    value = Fraction(1)
    if ca:
        if p or s:
            return Fraction(0)  # a free partner has nonconstant linear phase
        value *= Fraction(1, 2)**4
    if cb:
        value *= Fraction(1, 2)**7
    if cc:
        value *= Fraction(1, 2)**7
    return value


if __name__ == "__main__":
    forms = list(product(range(2), repeat=3))
    tau = Fraction(1, 2048)  # R=26, codimension at most two
    cases = positives = 0
    max_error = Fraction(0)
    for g_bits in range(16):
        for h1 in forms:
            for h2 in forms:
                actual = Fraction(0)
                grid = Fraction(0)
                for p, s in product(range(2), repeat=2):
                    g = (g_bits >> (2*p+s)) & 1
                    l1 = affine(*h1, p, s)
                    l2 = affine(*h2, p, s)
                    signed = 1 - 2*g
                    actual += Fraction(signed, 4)*branch_mean(l1, l2, p, s)
                    if not (l1 or l2):
                        grid += Fraction(signed, 4)
                assert grid.denominator in (1, 2, 4)
                error = abs(actual-grid)
                assert error <= tau
                max_error = max(max_error, error)
                if actual >= Fraction(1, 64):
                    assert actual >= Fraction(1, 4)-tau
                    positives += 1
                cases += 1
    assert cases == 1024
    result = {"status": "PASS", "cases": cases,
              "global_combination_rank_lower_bound": 26,
              "conditioning_codimension": 2,
              "proved_error_bound": str(tau),
              "maximum_actual_grid_error": str(max_error),
              "positive_cases_above_1_over_64": positives,
              "ambient_assignments_enumerated": 0,
              "all_gauge_searches": 0}
    Path(__file__).with_name("grid-checks.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))
