"""Integer consistency checks; no gauge enumeration or eigenvalue calculation."""
import json
from collections import defaultdict
from pathlib import Path


def phase(x, i):
    return ((x & ((1 << i) - 1)).bit_count() *
            (x >> (i + 1)).bit_count()) & 1


def original_sign(x, i):
    return 1 - 2 * phase(x, i)


def endpoint_gauged_sign(x, i):
    return original_sign(x, i) * (-1 if i == 0 else 1)


def differential(v, n, raising):
    out = defaultdict(int)
    for x, c in v.items():
        for i in range(n):
            if bool(x & (1 << i)) == raising:
                continue
            s = -1 if (x & ((1 << i) - 1)).bit_count() & 1 else 1
            out[x ^ (1 << i)] += s * c
    return {x: c for x, c in out.items() if c}


def run():
    edges = faces = basis = 0
    records = []
    for n in range(2, 9):
        retained = 0
        for x in range(1 << n):
            for i in range(n):
                if x & (1 << i):
                    continue
                k = x.bit_count()
                expected = (1 if k & 1 else
                            (-1 if (x & ((1 << i) - 1)).bit_count() & 1 else 1))
                assert original_sign(x, i) == expected
                retained += endpoint_gauged_sign(x, i) == 1
                edges += 1
            d_dt = differential(differential({x: 1}, n, False), n, True)
            dt_d = differential(differential({x: 1}, n, True), n, False)
            total = defaultdict(int, d_dt)
            for y, c in dt_d.items():
                total[y] += c
            assert {y: c for y, c in total.items() if c} == {x: n}
            assert not differential(differential({x: 1}, n, True), n, True)
            basis += 1
            if x & (1 | (1 << (n - 1))):
                continue
            sq = [(x, 0), (x, n - 1), (x ^ 1, n - 1),
                  (x ^ (1 << (n - 1)), 0)]
            assert sum(endpoint_gauged_sign(y, i) == 1 for y, i in sq) == 2
            faces += 1
        total_edges = n * (1 << (n - 1))
        assert 4 * retained == 3 * total_edges - (1 << n)
        if n >= 3:
            bad_square = [(0, 1), (0, 2), (1 << 1, 2), (1 << 2, 1)]
            assert all(endpoint_gauged_sign(y, i) == 1 for y, i in bad_square)
        records.append({"n": n, "retained_edges": retained,
                        "total_edges": total_edges})
    return {"status": "PASS", "interface_edges_checked": edges,
            "fermionic_basis_identities": basis,
            "endpoint_faces_checked": faces,
            "endpoint_gauge_counts": records,
            "full_admissible_energy_bound_proved": False,
            "all_gauge_enumerations": 0, "eigenvalue_computations": 0}


if __name__ == "__main__":
    result = run()
    Path(__file__).with_name("checks.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
