"""All 96 two-bit offset absorption identities, using exact truth tables."""
import json
from pathlib import Path


def affine_table(constant, a, b):
    return tuple(constant ^ (a*x) ^ (b*y) for x in range(2) for y in range(2))


if __name__ == "__main__":
    affine = [(c, a, b, affine_table(c, a, b))
              for c in range(2) for a in range(2) for b in range(2)]
    records = []
    for truth_bits in range(16):
        G = tuple((truth_bits >> j) & 1 for j in range(4))
        for kc, ka, kb, K in affine:
            if not (ka or kb):
                continue
            found = None
            for ec, ea, eb, ell in affine:
                for mc, ma, mb, M in affine:
                    if all(G[j] == (ell[j] ^ (K[j]*M[j])) for j in range(4)):
                        found = {"G_table": list(G), "K_coefficients": [kc, ka, kb],
                                 "ell_coefficients": [ec, ea, eb],
                                 "M_coefficients": [mc, ma, mb]}
                        break
                if found:
                    break
            assert found is not None, (G, K)
            records.append(found)
    assert len(records) == 96
    result = {"status": "PASS", "identities": len(records),
              "truth_table_order": ["00", "01", "10", "11"],
              "coefficient_order": ["constant", "P", "S"],
              "certificates": records}
    Path(__file__).with_name("quadratic-offset-checks.json").write_text(
        json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "identities": len(records)}))
