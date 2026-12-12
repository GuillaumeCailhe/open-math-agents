# Erdős 86: global gauge-existence investigation

12 December 2026. **No general theorem or counterexample obtained.** The proposed lemma survives exhaustive testing in Q3 and Q4. This is finite evidence, not a solution to Erdős 86 or a prize claim.

## The actual hypothesis tested

Switching all edges incident to a selected set S of vertices toggles precisely its cut. Such gauges need not preserve C4-freeness; only admissible, C4-free gauges are compared. For each gauge orbit containing an admissible graph let E* be its largest admissible edge count. The hypothesis is:

> There exists an admissible gauge with E=E* and D≤0, where D is the number of empty coordinate squares minus the number with exactly two opposite retained edges.

This is weaker than asserting that every orbit maximizer has D≤0. The latter was already refuted in the companion `upper86` investigation. This branch explicitly minimizes D over **all** orbit maximizers; a positive-D maximizer alone is not a counterexample.

For a C4-free graph on N=2^n vertices, with F=binom(n,2)2^(n−2), the exact identity is

    Σ_v d(v)² = 2nE−2F+2D.

At fixed E, minimizing D is exactly minimizing the sum of squared degrees. If the hypothesis held in every dimension, applying Cauchy to a chosen maximum-edge gauge would give density at most 1/2+1/(2sqrt(n)), proving the desired limiting density1/2. No such implication is used without the missing hypothesis.

## Exhaustive finite results

The edge order is `(v,v xor 2^i)`, increasing v then i, with the i-th bit of v zero. Fix the tree joining every nonzero v to v xor least_set_bit(v). Every gauge orbit has exactly one representative with all15 tree edges zero. The remaining17 bits parametrize its orbit; a gauge fixing the sign at vertex0 has 2^15 distinct cuts. Therefore all Q4 graphs are partitioned by exactly

    2^17 orbits × 2^15 gauges = 2^32 graphs.

`q3_exhaust.py` similarly groups all4096 labelled Q3 graphs into32 orbits of128 gauges. It finds2902 C4-free graphs and no counterexample. The largest minimum D among orbit maximizers is0.

`Program.cs` exhausts **all131072 Q4 orbits**, all32768 gauges per orbit, using exact uint face masks and integer population counts. It finds no counterexample. The largest minimum D is0;17 orbits attain this minimum0, and every other orbit has strictly negative minimum D. The legal-graph count is1,226,436,381. Runtime95.6548884s, one CPU, BelowNormal.

| Maximum admissible edges E* | Number of Q4 orbits |
|---:|---:|
|16|1525|
|17|11552|
|18|33804|
|19|45792|
|20|29406|
|21|8160|
|22|800|
|23|32|
|24|1|

The17 tight orbits consist of the all-odd-face-parity orbit, with E*=24, and16 orbits with E*=22 and six even-parity faces. This is an observed finite classification, not a general structural theorem. No Q5 brute-force search was run.

## Independent verification

`verify_independent.py` checks every one of the131072 saved witness graphs directly: correct orbit by tree gauge normalization, C4-freeness, edge count E*, and D computed both from face types and from the squared-degree identity. Every witness has D≤0.

It separately re-enumerates eight complete gauge orbits with Python, including extremal and tight cases, and matches their legal counts, maxima, minimum/maximum D and number of maximizers. Finally it independently counts all Q4 C4-free graphs by deletion/contraction of the24 square-forbidding clauses, with unit propagation and removal of redundant clauses. Its exact count is again1,226,436,381 (77,283 cached states). Runtime7.469s. This does not independently replay every C# maximum; that aspect rests on the exhaustive C# source/run. It is not a Lean or DRAT certificate.

## Signed-matrix formulation for a proof attempt

Fix one edge set h_e and put J_e=1−2h_e. Let A be the symmetric signed adjacency matrix with entries J_e on cube edges and zero otherwise. A gauge epsilon in {±1}^N changes the signed edge to J_e epsilon_u epsilon_v. Its retained edge count is

    E(epsilon)=nN/4−epsilon^T A epsilon/4.

Its degree at v is (n−epsilon_v(A epsilon)_v)/2. Expanding the sum of degree squares and using the square identity gives, for an admissible gauge,

    D(epsilon)=(||A epsilon||²−nN)/8.

Thus the hypothesis asks whether an energy-minimizing **admissible** spin vector can be chosen whose squared norm is at most nN. The latter is the average of ||A epsilon||² over all unconstrained gauges, since trace(A²)=nN. That average alone proves nothing about the admissible energy-minimizing set; the missing correlation is the obstacle.

For a single vertex flip,

    ΔE=epsilon_v(A epsilon)_v=n−2d(v),
    ΔD=[n−epsilon_v(A² epsilon)_v]/2

when both gauges are admissible. A tempting averaging of these inequalities fails because a beneficial star switch may create a square, and a zero-energy switch may be unavailable. No all-size multi-switch inequality forcing D≤0 was established. These formulas clarify the proposed optimization route but are not a proof.

## Integral boundary and corrected source audit

For every integer k, the elementary inequality (d−k)(d−k−1)≥0 yields

    D ≥ (2k+1−n)E+F−(N/2)k(k+1).                  (I)

Consequently:

* Q6, k=4: D≥3E−400; **if** a134-edge graph existed, it would have D≥2.
* Q7, k=4: D≥2E−608; the known304-edge construction is compatible with D=0.
* Q8, k=5: D≥3E−2048; a683-edge graph would have D≥1, whereas682 edges allow D≤0.

An initial memory-based suggestion in the collaboration incorrectly said that the known Q6 construction had134 edges. **That statement was corrected before any publication.** The actual primary [Zhou et al., arXiv2611.27284v2, Table1](https://arxiv.org/html/2611.27284v2#S1.T1) gives ex(Q6,C4)=132, citing Harborth–Nienborg1994; the same paper's §4.2 identifies the132-edge odd-square witness. Neither the local saved paper nor that primary page contains a134-edge construction. The conditional Q6 arithmetic therefore does not refute the hypothesis.

The primary paper gives682≤ex(Q8,C4)≤683. Hence the hypothesis would rule out the remaining683-edge possibility. This demonstrates its strength; the paper does not prove the hypothesis. No132-edge witness is relabelled as134, and no unsupported Wrona attribution is retained.

## Reproduction and current limit

Commands from this directory:

    python q3_exhaust.py
    dotnet run --project GaugeSearch.csproj -c Release -- 131072 180
    python verify_independent.py

The C# project uses the locally available .NET11 SDK and no external package. The second argument is a wall-clock cap; a partial run must not be described as exhaustive. The saved result explicitly records `all_Q4_orbits_checked=true`. The complete per-orbit data are included as `q4-all-orbits-results.json.gz`; the Python checker reads the compressed file directly when the raw JSON is absent. Independent statistics are in `independent-results.json`.

Baseline: one Q4 orbit was known to have both positive- and nonpositive-D maximizers. Best result: every Q3/Q4 orbit satisfies the stronger existential criterion in the exhaustive computation. Latest mathematical result: signed-norm reformulation and the integral boundary(I), with the Q6 source error corrected. The general exchange mechanism remains unproved. Finite evidence cannot replace it, and the weaker asymptotic requirement D=o(n²N) remains available even if a future finite counterexample invalidates D≤0.
