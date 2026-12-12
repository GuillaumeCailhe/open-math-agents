# Erdős 552, round 4: interpolation and near-Moore geometry

Status on 12 December 2026: the paid asymptotic question remains unresolved. No peer-reviewed solution or prize claim. The strongest new calculation here is an exact cut obstruction for a specified construction method; the geometric converse below is conditional. Neither is a lower bound for all C4-free graphs. No novelty is claimed for the polarity family or external Cayley witness.

## Target and baseline

For minimum degree d write M(d) for the least order of a simple C4-free graph, and L(d)=d²−d+1. The actual target is unbounded limsup of (M(d)−L(d))/d, equivalently the second question of Erdős 552. The equivalence is already in Yi Yu's December 2026 preprint, reviewed in [the earlier source](https://zenodo.org/records/24722918); this round does not claim that reduction. The original $100 offer concerns the asymptotic question, not finite Ramsey improvements: [Burr–Erdős–Faudree–Rousseau–Schelp 1989, §4](https://www.renyi.hu/~p_erdos/1989-32.pdf#page=10).

The deterministic acceptance criterion for a solution was a proof giving (M(d)−L(d))/d arbitrarily large, or a uniform bounded-excess construction disproving it. Neither criterion was reached. Exact finite graph checks validate the stated examples and numerical inequalities only.

## Exact deletion-and-repair bound

Let G be any simple C4-free graph on N=q²+q+1 vertices with every degree between q and q+1; the usual projective polarity graph is an example. Delete a set S of s vertices, leaving T of size n=N−s. Further delete any edges and add edges so that each surviving vertex is incident to at most a added edges. Suppose the resulting graph H has minimum degree at least d=q−t>0. Then, independently of whether H remains C4-free,

    q s − 2 U(s) ≤ (t+a+1)n,
    U(s) = floor[s(1+sqrt(4s−3))/4], U(0)=0.

Indeed, G[S] is C4-free, so Reiman's bound gives e(G[S])≤U(s). Consequently the original cut has at least qs−2U(s) edges. Each survivor originally had degree at most q+1; to retain degree q−t after at most a additions it can have lost at most t+a+1 neighbors to S. Additional edge deletions only strengthen that conclusion. Thus necessarily

    a ≥ max(0, ceil((q s−2 U(s))/n)−t−1).

All implemented calculations use exact integer square roots, with U(s)=(s+isqrt(s²(4s−3)))//4. There are no floating comparisons in the bound.

Fix C. Suppose additionally H is C4-free and its order is in [L(d),L(d)+Cd], q tends to infinity, t tends to infinity, and t=o(q). Writing e=n−L(d) gives

    s=2qt−t²+2q−t−e=(2+o(1))qt,
    n=(1+o(1))q²,
    U(s)=O(s^(3/2))=o(q²t).

The cut inequality implies a≥(1−o(1))t. Therefore bounded-degree repair, or even o(t) repair per survivor, cannot turn such nearby polarity seeds into bounded-normalized-excess graphs. This statement has no conclusion about a different seed with q/d bounded away from 1, nor about an unrelated construction.

For completeness, unbounded nearby prime-power gaps needed by a proposed uniform interpolation scheme exist without a prime-gap theorem. Given K, assign two distinct primes to each i=1,...,K and use CRT to choose D≥K³ such that D+i is divisible by its assigned pair. None of these K integers is a prime power. Let q be the first prime power greater than D+K and put d=q−K. Then q is also the first prime power at least d, t=K→infinity and t=o(q). This only excludes the stated interpolation scheme on infinitely many target degrees; it does not lower-bound M(d).

`polarity_interpolation.py` independently constructs prime-field polarity graphs for q=3,5,7,11,13,17, checks C4-freeness directly, and runs 480 seeded deletion/repair trials. All cut inequalities and exact repair bounds passed. Their necessary repair bounds were mostly trivial because these random trials are not near-extremal target graphs. Large scalar examples in the JSON illustrate the proven formula; no graph of that large order was built and no prime-power status is assumed there.

## Positive proof attempt: deficiency geometry

If a C4-free graph of minimum degree d has order n≤L(d)+Cd, the two-step neighborhood count gives Δ(d−1)≤n−1. Hence Δ≤d+Cd/(d−1), so near-Moore graphs are within O(C) of regularity. This fact alone gives no suitable geometric completion.

For a d-regular C4-free graph on L(d)+e vertices, define a simple deficiency graph D by putting uv in D exactly when u and v have no common neighbor in G. With A its adjacency matrix,

    A²=(d−1)I+J−D; D is e-regular; AD=DA.

The eigenvalues of A need not be integers. Integrality of trace moments or the fact that D has degree O(d) does not by itself give the required unbounded excess.

Here is a complete structured converse. Suppose q≥2 and G is q-regular C4-free on q²−1 vertices and its deficiency graph is the disjoint union of q+1 cliques C_i, each of size q−1. Commutation AD=DA implies that the number k_ij of G-neighbors in C_j of any vertex in C_i is constant, and k_ij=k_ji. For example, the (u,v) entry of AD=DA, for u in C_i and v in C_j, cancels the same A_uv term and equates the two neighbor counts. The quotient K=(k_ij) has row sum q. Taking block row sums of A² gives

    K²=I+(q−1)J.

Its diagonal says sum_j k_ij²=q, whereas its row sum says sum_j k_ij=q. Thus every k_ij is 0 or 1, and K=J−P for a symmetric permutation matrix P.

If q is even, the groups have odd size. An internal degree k_ii=1 would give a perfect matching of an odd set, so all k_ii=0 and P=I. Add a vertex a_i attached to every vertex in C_i, a pole z attached to all a_i, and a loop on each a_i. The resulting symmetric 0/1 matrix B has order q²+q+1, all row sums q+1, and

    B²=qI+J.

To check the cross term for u in C_i and a_j, there is one common neighbor in G when i≠j; when i=j the loop at a_i supplies it. Distinct a_i,a_j share z; a_i and z share a_i through its loop; u and z share a_i. All other pairs follow from the deficiency identity. B is therefore a point-line incidence matrix of a projective plane of order q, and symmetry gives a polarity. Its absolute points a_i lie on the line indexed by z. This proves a completion under the precise clique hypothesis.

If q is odd, a fixed point of P gives k_ii=0. Every edge from a vertex v of C_i then joins distinct groups, so its endpoints have exactly one common G-neighbor. Consequently G[N(v)] would be a perfect matching on the odd set of q neighbors, impossible. Thus P has no fixed points. Instead put edges P among the new a_i (no loops), with the same attachments and pole. The same pair check again gives B²=qI+J, but B has zero diagonal. Its nonprincipal eigenvalues are ±sqrt(q), while its principal eigenvalue is q+1. Trace zero would require an integer multiplicity difference equal to −(q+1)/sqrt(q). This is impossible: if sqrt(q) is irrational the right side is irrational; if sqrt(q)=s≥2, it is −s−1/s. Therefore this particular clique-deficiency structure cannot occur for odd q.

The missing step is substantial: small excess does not force clique deficiency. It cannot even be asserted at order q²−1, as the independently checked q=7 example below shows. No general stability theorem or asymptotic lower bound is proved here.

## Known positive families and a countermodel to overstrong stability

For q=2^k the standard orthogonal polarity has a line of q+1 absolute points and a pole adjacent precisely to that line. Deleting the line and pole leaves a q-regular C4-free graph of order q²−1, with deficiency (q+1)K_(q−1). Thus liminf normalized excess≤1, sharpening the previous round's elementary ≤2 observation, but reproducing a classical family. [Bachratý's 2021 dissertation summary, Proposition 3.2.1(e), p.18 PDF](https://www.svf.stuba.sk/dokumenty/docs/autoreferaty/2020-21/bachraty.pdf#page=19) explicitly records this graph and its vertex-transitive non-Cayley structure. No novelty is claimed. `deficiency_geometry.py` verifies q=2,4,8,16, including all pair codegrees, deficiency cliques and the full projective completion.

A different published explicit witness has q=7, n=48=q²−1, degree 7 and no C4. We independently rebuilt the generators in [Giraudin, November 2026, §6](https://hexagonmath.org/pdf/2611.00091v1#page=6), using the semidihedral group SD16 times C3. `cayley48_check.py` checks inverse closure, 42 distinct ordered generator quotients, and every pair's actual graph codegree. Its deficiency is 5-regular with six components of size eight, **not cliques**, and every vertex is on three triangles. This is a certified countermodel to a proposed universal clique-deficiency step. Only the explicit construction was validated, not the source's separate SAT theorem on 49 vertices. The graph is external prior art, not our construction or a prize result.

## Existing stability theorem and the quantitative gap

The strongest relevant primary theorem found is He–Ma–Yang, [Some exact results on 4-cycles: stability and supersaturation, Theorem 1.3](https://arxiv.org/pdf/1912.00986#page=2), published CSIAM Trans. Appl. Math. 4 (2023), 74–128. For even q and sufficiently many edges within a linear-in-q window of q(q+1)²/2 at order q²+q+1, it embeds the graph in a unique polarity graph. This is a genuine positive rigidity result, but its edge hypothesis is not supplied by minimum degree near Moore. At that same order, minimum degree q only guarantees q(q²+q+1)/2 edges, a deficit q²/2 below q(q+1)²/2. Therefore the minimum-degree hypothesis misses the known stability window by a factor of order q. Padding/deleting O(q) vertices does not supply these missing edges. No use of that theorem here resolves this gap.

## Reproducibility, best and latest

Commands from this folder (Python and NumPy are required):

    python polarity_interpolation.py
    python deficiency_geometry.py
    python cayley48_check.py
    python check_independent.py

The first two scripts set process priority BelowNormal and use one Python process. No expensive search was launched. Saved exact results: `interpolation-results.json`, `deficiency-results.json`, `cayley48-results.json`, `independent-results.json`.

Baseline: generic Moore bound and known polarity constructions. Best methodological result: the cut inequality and a≥(1−o(1))t obstruction for nearby seed interpolation. Best positive structural result: the explicitly proved conditional completion above; its hypothesis is unproved in general and false for the q=7 countermodel. Latest direction: checking known additive stability; its edge threshold is not reached. The unresolved next requirement is a theorem forcing superlinear excess for arbitrary fixed C along exceptional degrees, or a genuinely uniform near-Moore construction. None of the three directions here supplies it. The round is stopped at that identified gap rather than repeating finite searches.
