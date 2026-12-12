# Erdos 86: parity spans and quadratic edge phases

The self-contained proof in [PROOF.md](PROOF.md) gives two asymptotic barriers for C4-free subgraphs of Q_n:

* If each directional edge indicator depends on at most r linear parities, for a fixed r independent of n, its asymptotic edge density is at most 1/2. The actual parity forms and truth tables may change with n.
* The same conclusion holds when every edge sign is an arbitrary quadratic Boolean phase. Ranks may grow with n. A direction with bias greater than 1/m has quadratic rank below 2 log_2(m), which reduces the question to the first theorem only on high-density directions.

There is also a finite quantitative bound. Set F(0,m)=m and

    F(r,m)=(m-1)+(2^{r(m-1)}-1)F(r-1,m).

For fixed-r parity spans,

    p <= 1/2+1/(2m)+(F(r,m)-1)/(2n).

For quadratic signs substitute r(m)=ceil(log_2(m^2)); then fix m, let n grow, and finally let m grow. These are coarse bounds whose purpose is the asymptotic obstruction, not numerical improvement of the unrestricted bound.

The mechanism is a strong subspace sunflower. Conditional on its common parity core, the petal variables are independent. Two directions with conditional density greater than 1/2 would produce a full square with positive probability. Thus a sunflower of m directions has total directional density at most (m+1)/2. Indexed repeated spaces, zero spaces, affine terms, and core invariance under the selected flips are covered explicitly.

The sunflower input is standard finite-vector-space combinatorics. The proof supplies a coarse elementary recurrence, adapting the familiar maximal-direct-sum and quotient induction. Relevant primary source: [Ihringer and Kupavskii, arXiv:2505.03671v2](https://arxiv.org/html/2505.03671v2), Sections 1 and 2.3. The quadratic Gauss-sum facts, including the effect of linear terms, agree with [Carlet, Proposition 55, printed pages 194-195](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf#page=194); their short proof is reproduced independently by averaging the autocorrelation. No priority or novelty claim has been established for the application to cube graphs.

This is not a solution to unrestricted Erdos 86 and establishes no prize entitlement. Arbitrary Boolean vertex gauges can increase algebraic degree and are outside the quadratic conclusion. No claim about all graphs gauge-equivalent to quadratic phases is made.

## Reproduction

Run `python verify.py` with Python standard library only. It writes nothing and prints a JSON report. On Windows it explicitly selects one processor and BelowNormal priority. The frozen observed report is [checks.json](checks.json).

The bounded checks cover 73 sunflower extractions, including indexed repetitions, zero members, nonzero cores and quotient induction; every quadratic Boolean polynomial in zero through four variables (2198 polynomials, 1250 unbalanced); and all 4096 subgraphs of Q_3. For all 2902 square-free graphs, all eligible two- or three-direction sunflower fibres are checked (12596 fibres and 13752 exact conditional event-independence tests). The checks support implementation and hypotheses; the all-dimension result is established by the mathematical proof, not extrapolation from these finite checks.

Baseline: the previous curvature-influence theorem needed a vanishing normalized curvature influence hypothesis, which is not automatic. This branch does not assume that hypothesis. Best/latest result: the two restricted-class theorems above, with exact bounded checks passing. No expensive search or external publication was performed in this directory.
