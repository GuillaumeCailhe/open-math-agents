"""Exact checks of the three algebraic closure steps, without factor scans."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import json


def bit(x, i):
    return (x >> i) & 1


def correlation_checks():
    # These inputs are dependent and far from jointly uniform.
    values = [(bit(x,0)*bit(x,1), bit(x,0)*bit(x,2), bit(x,1)*bit(x,2))
              for x in range(8)]
    cases = 0
    minimum = Fraction(1)
    for table in range(256):
        phi = [1-2*((table >> y)&1) for y in range(8)]
        correlations = []
        for lam in range(8):
            total = 0
            for q in values:
                y = q[0] | (q[1]<<1) | (q[2]<<2)
                total += phi[y]*(-1 if (lam&y).bit_count()&1 else 1)
            correlations.append(Fraction(total, 8))
        hats = [Fraction(sum(phi[y]*(-1 if (lam&y).bit_count()&1 else 1)
                             for y in range(8)), 8) for lam in range(8)]
        assert sum(a*b for a,b in zip(hats, correlations)) == 1
        largest = max(map(abs, correlations))
        assert largest*largest >= Fraction(1, 8)
        minimum = min(minimum, largest)
        cases += 1
    return {"truth_tables": cases, "smallest_maximum_correlation": str(minimum),
            "quadratic_evaluations_are_independent": False}


def anf_degree(values, n):
    coefficients = list(values)
    for i in range(n):
        for x in range(1 << n):
            if x & (1 << i):
                coefficients[x] ^= coefficients[x ^ (1 << i)]
    return max((x.bit_count() for x,c in enumerate(coefficients) if c), default=0)


def restriction_checks():
    n = 4
    triples = [mask for mask in range(1 << n) if mask.bit_count() == 3]
    checks = 0
    for pattern in range(16):
        def F(x):
            cubic = sum(int((pattern>>j)&1 and (x&mask)==mask)
                        for j,mask in enumerate(triples)) & 1
            return cubic ^ (bit(x,0)*bit(x,2)) ^ bit(x,3) ^ 1
        R1 = [F(x | 1)^F(x & ~1) for x in range(16)]
        R2 = [F((x & ~1) | 2)^F(x & ~3) for x in range(16)]
        assert anf_degree(R1, n) <= 2
        assert anf_degree(R2, n) <= 2
        for x in range(16):
            assert F(x) == (F(x & ~3) ^ (bit(x,0)*R1[x]) ^ (bit(x,1)*R2[x]))
            checks += 1
    return {"cubic_patterns": 16, "telescoping_identity_points": checks}


def factor_removal_checks():
    count = 0
    for x in range(64):
        c0,c1,z,u,v,t = [bit(x,i) for i in range(6)]
        H1 = c0*c1
        H2 = 1 ^ (c0*c1)  # deliberately not affine in the old controls
        K1 = c0 ^ c1
        G = c0 ^ c1 ^ (c0*c1)
        F1 = (t*u*v) ^ (c0*z*t)
        Q1 = (u*t) ^ (v*c1)
        F2 = F1 ^ Q1 ^ (z*u*v)
        old = G ^ (H1*F1) ^ (H2*F2) ^ (K1*Q1)
        new = G ^ ((H1^H2)*F1) ^ ((K1^H2)*Q1) ^ ((H2*z)*(u*v))
        assert old == new
        count += 1
    return {"identity_points": count, "nonaffine_coefficients_included": True}


if __name__ == "__main__":
    result = {"status": "PASS", "balanced_correlation": correlation_checks(),
              "restriction": restriction_checks(),
              "mixed_factor_removal": factor_removal_checks(),
              "large_scans": 0, "all_gauge_searches": 0}
    Path(__file__).with_name("checks.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))
