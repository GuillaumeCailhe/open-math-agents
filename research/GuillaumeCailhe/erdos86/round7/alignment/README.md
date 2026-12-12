# Cubic controls: local coloring and a graphical alignment obstruction

Two restricted statements are proved in [PROOF.md](PROOF.md).

First, individual controls can suffice without global alignment. Suppose each direction has a parity-control space making its phase quadratic plus a function of at most t individual parities on every control fibre, with t fixed. After removing its own-coordinate control by the retraction lemma, join two directions when either control space uses the other coordinate. If this interaction graph has chromatic number chi_n=o(n), then a C4-free graph sequence has asymptotic edge density at most1/2. The finite bound is

    p <= 1/2+1/(2m)+chi_n C_t(m)/(2n),

with the previously proved finite parity-sunflower constant C_t(m). A bound o(n) on the number of coordinates used by each control space is one sufficient coloring condition. No independence of quadratic evaluations is assumed.

Second, C4-freeness does not automatically align the controls of all cubic directions. With n=2B paired coordinates, take the quartic vertex gauge

    R=sum_{a<b} u_a v_a u_b v_b

of the canonical all-odd signature. Each cubic edge phase has exactly one displayed local control, its paired coordinate. Their interaction graph is a perfect matching, so the local-coloring theorem applies with two colors. Nevertheless ANY common control space U making all directional phases belong on its fibres to the fixed residual class C_t must satisfy

    dim U >= B-floor(max(2,t+1)/2).

For quadratic residuals t=0 the stronger bound dim U>=B holds. Even the actual number K of distinct direction-evaluation patterns is at least dim U, so K=o(n) is impossible for every fixed t. The proof uses the nondegenerate paired symplectic form and the radicals of exact cubic trilinear forms. It rules out all possible choices of common U, not just the union of the obvious local controls.

The graph is C4-free because the gauge preserves every odd square curvature. This familiar construction mechanism is reused solely as a graphical barrier to a proposed alignment lemma; it is not claimed as a new family outside previously excluded constructions.

Direction signs can be reversed so that every bias is strictly positive. The exact density then equals

    1/2+[1+(n-2)2^{-B}]/(2n).

Only the first two directions have a bias bounded away from zero; every other bias is2^{-B}. Thus this DOES NOT refute an alignment statement restricted to a fixed positive density threshold. That unresolved threshold is exactly what a general biased-cubic argument would need to handle.

No all-cubic theorem, unrestricted Erdos86 improvement, novelty claim or prize entitlement is made. The local-coloring condition is additional and is not claimed to follow automatically from Haramaty--Shpilka's individual bias structure or from C4-freeness.

## Exact verification

Run `python verify.py`; standard library only, no sibling imports or default writes. On Windows it uses one processor and BelowNormal priority. [checks.json](checks.json) records PASS in3.296seconds and the source SHA256.

Checks include every subspace of F2^4 and F2^6 (2892 total),17218 restricted trilinear-radical maps,14143 residual-complexity implications,13576 all-odd square faces on the graphs n4,6,8,10, and800 fourth-derivative identities. The all-dimension claims are established by the written proof, not by extrapolating those checks.

Best/latest: the local-control coloring criterion and the exact graphical obstruction to global all-direction alignment. Work is frozen for review. No publication or modification of earlier campaign files was performed here.
