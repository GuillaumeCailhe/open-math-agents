# A barrier to repair into the odd-square class

12 December 2026. This is a proved obstruction to a proposed proof route,
not an upper bound for unrestricted C4-free cube graphs. No novelty or prize
claim is made.

## Proposed route and precise negative result

Call H odd-square if every coordinate square has an odd number of H-edges.
These graphs are C4-free. The signed-adjacency identity A²=nI gives their
classical density bound 1/2+1/(2√n). One possible reduction would delete
o(n2^n) edges from every C4-free graph G, so the remainder could be extended
to an odd-square graph H. That reduction is false, even at density exactly1/2.

For n≥4, let G_n retain an edge exactly when its endpoint of smaller Hamming
weight has even weight. Then every square has two adjacent retained edges,
so both G_n and its complement are C4-free. Its edge count is n2^(n−2).
For every odd-square H,

    |E(G_n) \ E(H)| ≥ ceil[ binom(n,3)2^(n−4) / floor((n−1)²/4) ].       (1)

Relative to all n2^(n−1) cube edges, the right side has limit1/12. It is at
least1/16 of all cube edges for every n≥4. Hence deletion of a vanishing
fraction cannot provide that reduction. Adding arbitrary further edges
after the deletions does not avoid the obstruction: the retained part must
still be contained in H.

## Proof in every dimension

Consider a coordinate3-face whose fixed outside bits have odd weight.
Within that face, G_n consists exactly of the six edges between local
weights1 and2, a middle hexagon C. There are binom(n,3)2^(n−4) such faces.
The hexagon is the symmetric difference of the three square boundaries
incident with its local000 vertex. An odd-square H has odd edge parity on
each of those three boundaries, and consequently odd parity on C. It
cannot retain all six edges of C. At least one edge of C lies in G_n\H.

Fix an edge of G_n, with smaller endpoint of weight k (k is even). For that
edge to be in such a middle hexagon, among the two other free coordinates
one must be a1-bit of its smaller endpoint and the other a0-bit distinct
from the edge direction. There are exactly k(n−1−k) choices. All resulting
outside weights equal k−1, so are odd. Thus every edge lies in at most
floor((n−1)²/4) of the hexagons. Count incidences between the hexagons and
their missing edges to obtain (1).

Dividing the unrounded bound in (1) by n2^(n−1) gives

    (n−1)(n−2) / [48 floor((n−1)²/4)] → 1/12.

The bound≥1/16 is immediate for n=4, and for n≥5 follows from
(n−1)(n−2)≥3(n−1)²/4≥3 floor((n−1)²/4).

The edge count of G_n follows from summing (n−k)binom(n,k) over even k;
equivalently n times the number of even-weight strings on n−1 bits.

## What remains possible

This does not refute repair into the larger class where both colors are
C4-free: G_n already belongs to that class. Nor does it refute the separate
gauge-existence criterion about a maximum-edge admissible gauge with D≤0.
All faces of G_n are adjacent pairs and its square defect D is already0.
The obstruction is specifically to near containment in an odd-square graph.

The literature distinction matters. Wang's introduction attributes the
classical bound to Bialostocki for all two-colorings without a monochromatic
square, while full frustration is a more restrictive parity condition:
[Wang, arXiv2611.14906v1](https://arxiv.org/html/2611.14906v1), introduction.
The present elementary cycle-incidence argument is written out independently;
no external stability theorem is assumed.

## Checks and stopping point

Run `python verify.py`. It reconstructs all faces and hexagons for n=4..9,
checks the exact edge-incidence formula and count, and tests the obstruction
against every odd-square gauge in Q4 plus sampled gauges in higher dimensions.
The proof above, rather than those finite tests, supplies all dimensions.
The checker is standard-library only, exact integer arithmetic, one CPU at
BelowNormal on Windows. It writes `checks.json`.

Best result: a uniform positive deletion-distance obstruction. Remaining gap:
no unrestricted density bound and no general repair theorem into the broader
two-color class. This route is stopped at the proved obstruction.
