"""Exact quadratic algebra copied from independently checked cycle9 helper.
Source SHA256 9045bac862c90e5d43c888cf7c8c1fc6824f5753044fb4bfa9667e4569298f61.
No filesystem actions or computations run at import.
"""
from fractions import Fraction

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
