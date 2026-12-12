"""Exact arithmetic checks only; no new unitary perfect number or prize claim."""
import json
from math import gcd, isqrt, prod
from time import perf_counter


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def components(n):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            power = 1
            while n % p == 0:
                n //= p
                power *= p
            out.append(power)
        p += 1
    if n > 1:
        out.append(n)
    return out


def direct_unitary_sum(n):
    """Independent divisor-pair enumeration, including n itself."""
    total = 0
    for d in range(1, isqrt(n) + 1):
        if n % d == 0 and gcd(d, n // d) == 1:
            total += d
            if d * d != n:
                total += n // d
    return total


def check_factor_certificate(n, factors):
    assert n > 1
    assert len({p for p, a in factors}) == len(factors)
    assert all(prime(p) and a >= 1 for p, a in factors)
    blocks = [p ** a for p, a in factors]
    assert prod(blocks) == n
    # Every subset is one unitary divisor, each occurring exactly once.
    divs = [1]
    for block in blocks:
        divs += [d * block for d in divs]
    assert len(set(divs)) == len(divs)
    assert all(n % d == 0 and gcd(d, n // d) == 1 for d in divs)
    assert sum(divs) == prod(1 + b for b in blocks) == 2 * n
    return {"n": n, "factors": factors, "unitary_divisors": len(divs),
            "unitary_sum": sum(divs)}


def reduced_three_prime_cases():
    """Finite remainder of the infinite classification proved in PROOF.md."""
    cases = []
    for a in (1, 2):
        A, B = 2 ** a - 1, 2 ** a + 1
        C = B * (A + B)
        for x in range(1, isqrt(C) + 1):
            if C % x:
                continue
            y = C // x
            if (x + B) % A or (y + B) % A:
                continue
            u, v = (x + B) // A, (y + B) // A
            if not (3 <= u < v and u % 2 and v % 2):
                continue
            bu, bv = components(u), components(v)
            if len(bu) != 1 or len(bv) != 1 or gcd(u, v) != 1:
                continue
            n = 2 ** a * u * v
            assert prod(1 + b for b in [2 ** a, u, v]) == 2 * n
            cases.append({"a": a, "u": u, "v": v, "n": n})
    assert sorted(c["n"] for c in cases) == [60, 90]
    return cases


def main():
    start = perf_counter()
    known = [
        (6, [(2, 1), (3, 1)]),
        (60, [(2, 2), (3, 1), (5, 1)]),
        (90, [(2, 1), (3, 2), (5, 1)]),
        (87360, [(2, 6), (3, 1), (5, 1), (7, 1), (13, 1)]),
        (146361946186458562560000,
         [(2, 18), (3, 1), (5, 4), (7, 1), (11, 1), (13, 1),
          (19, 1), (37, 1), (79, 1), (109, 1), (157, 1), (313, 1)]),
    ]
    certificates = [check_factor_certificate(n, f) for n, f in known]
    hits = []
    for n in range(1, 5001):
        formula = prod(1 + b for b in components(n))
        assert formula == direct_unitary_sum(n)
        if formula == 2 * n:
            hits.append(n)
    assert hits == [6, 60, 90]
    result = {"status": "PASS", "known_examples": certificates,
              "independent_divisor_checks": 5000,
              "hits_up_to_5000": hits,
              "three_prime_factorization_cases": reduced_three_prime_cases(),
              "classification_at_most_three_distinct_primes": [6, 60, 90],
              "new_examples": 0, "cash_claim": False,
              "seconds": perf_counter() - start}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
