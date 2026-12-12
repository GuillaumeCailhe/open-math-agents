# Affine square curvature: exact models, unresolved norm

This bounded workshop did not prove an operator norm bound, a new density theorem, or a counterexample to an asymptotic bound. The result below is an elementary normal form that makes the unresolved spectral question precise. No novelty or prize claim is made.

## Gauge-invariant normal form

Work over F2. An edge phase a_i(x), independent of x_i, has square curvature

    c_ij(x) = Delta_j a_i(x) + Delta_i a_j(x).

Suppose every c_ij is affine. It is independent of x_i,x_j, so write

    c_ij(x) = b_ij + sum_(k not in {i,j}) t_ij,k x_k.

The cube identity Delta_k c_ij + Delta_j c_ik + Delta_i c_jk = 0 gives, for i<j<k,

    t_ij,k + t_ik,j + t_jk,i = 0.

Thus the ordered coefficient pattern is one of 000,110,101,011. Conversely, choose for each triple coefficients u_i,u_j,u_k with

    (u_i+u_j, u_i+u_k, u_j+u_k) = (t_ij,k,t_ik,j,t_jk,i).

Set the quadratic term u_i x_j x_k in edge phase a_i, and similarly for the other two directions. Add sum_(j<i) b_ji x_j to a_i. This constructs phases of degree at most two with exactly the prescribed curvature. The two choices of (u_i,u_j,u_k) differ by (1,1,1), the derivative of the cubic vertex gauge x_i x_j x_k.

Any original phases with these curvatures differ from the constructed phases by a vertex gauge. Indeed, integrate the difference along paths from 0. Swapping two adjacent coordinate steps changes the integral by a square curvature, hence by zero; backtracking also changes it by zero. Such moves connect paths in the cube. This proves path independence and yields a vertex function g with difference Delta_i g.

For the real signed adjacency matrix A, a vertex gauge is diagonal conjugation by diag((-1)^g(x)). Its operator norm is unchanged. **The normal form is gauge invariant as a statement about curvature and norm; the existing degree-two density theorem alone does not cover arbitrary gauges.**

## Homogeneous ordered patterns

If all triples have the same ordered pattern, the following choices realize them; in each row add the arbitrary triangular linear term sum_(j<i) b_ji x_j:

| Pattern (t_ij,k,t_ik,j,t_jk,i) | Quadratic part of a_i |
| --- | --- |
| 000 | 0 |
| 110 | sum_(i<j<k) x_j x_k |
| 101 | (sum_(j<i) x_j)(sum_(k>i) x_k) |
| 011 | sum_(j<k<i) x_j x_k |

Reversing coordinate order exchanges 110 and 011. The constants b_ij remain arbitrary. No norm estimate uniform in these constants is established here for the three **nonzero** patterns. The pattern 000 is excluded from the proposed sublinear norm bound: with b=0 its matrix is the unsigned cube adjacency and has norm exactly n. Constant curvature is instead handled using C4-freeness, as in the theorem cited below.

In the 011 model with b=0, let d only add zero bits, with coefficient (-1)^binom(number of preceding occupied bits,2). Then A=d+d^T. A bounded exact calculation found d^4=0 for n=4,...,8. This is recorded **only as a finite observation**, not an all-dimensional identity or a norm bound. In particular, nilpotence of d would not by itself bound the norm of d+d^T.

## Exploratory numerical values and their limits

One sparse eigensolver calculation for the 011 model with b=0 gave the following largest eigenvalues. These floating point observations are proposals, not certificates or asymptotic evidence sufficient to prove or refute O(sqrt(n)).

| n | Approximate largest eigenvalue | Ratio to sqrt(n) |
| --- | --- | --- |
| 3 | 2.7092753594 | 1.5642008581 |
| 6 | 4.3300562805 | 1.7677380741 |
| 10 | 6.2670980545 | 1.9818304172 |
| 14 | 8.0163052295 | 2.1424476912 |

No norm computation above n=14 was performed. A separate, inexpensive all-ones-vector moment probe reached n=16; it supplied no asymptotic bound and is not used in any conclusion.

## Verification and remaining gap

Run `python verify.py` from this directory. It checks the three nonzero models against their claimed affine curvatures, with deterministic arbitrary constants and vertex gauges, by evaluating every square for n<=7. It also checks d^4=0 exactly for n=4,...,8. `checks.json` records the result. These are finite consistency checks of the displayed formulas; the normal-form proof above is algebraic and all-dimensional.

The missing lemma is a sublinear bound on the norm of the canonical signed adjacency matrices for the three **nonzero** patterns 110,101,011, uniform in b_ij (O(sqrt(n)) would suffice). Neither a proof nor an asymptotic counterexample was obtained. A possible next analytic direction is cancellation in paired walks for A^(2m), with an operator estimate rather than normalized trace moments alone. No follow-up computation is authorized by this note.

## Conditional reduction to the nonzero spectral lemma

Here is the precise sufficient lemma, **not proved in this workshop**. For each of the three nonzero homogeneous patterns and every choice of constants b_ij in dimension m, suppose its canonical signed adjacency matrix satisfies

    ||A_m|| <= m epsilon_m,       epsilon_m -> 0,

with the same sequence epsilon_m uniformly over the three patterns and all constants. Then every sequence of C4-free cube graphs whose square curvatures are affine has asymptotic upper density at most 1/2, including arbitrary vertex gauges.

To prove this implication, fix 0<delta<1/2 and suppose a graph in Q_n has density greater than 1/2+delta. Let p_i be its directional densities. The set

    S = {i : p_i > 1/2+delta/2}

has size greater than delta n/(1-delta): indeed the overall average is at most

    (|S|/n) + (1-|S|/n)(1/2+delta/2).

Choose m fixed and sufficiently large that 1/sqrt(m)<delta and epsilon_m<delta. Color the triples of S by their ordered pattern 000,110,101,011. For sufficiently large n, the finite four-color Ramsey theorem for triples supplies a subset T of m directions with one homogeneous pattern. The order is the inherited coordinate order.

Fix arbitrary values y of all coordinates outside T. Curvatures on this Q_m fibre have the same homogeneous linear coefficients. The outside variables change only their constants:

    b_ij(y) = b_ij + sum_(k outside T) t_ij,k y_k.

If the pattern is 000, the constant-curvature C4-free theorem in `../entropy-proof/PROOF-curvature.md`, Theorem 1, bounds this fibre's density by 1/2+1/(2sqrt(m)). It does not require a sublinear norm bound for arbitrary constant curvatures.

For any of the other three patterns, the normal form and gauge conjugation give norm at most m epsilon_m on every fibre, uniformly in the modified constants b_ij(y). For the actual signed adjacency matrix B on the fibre, with N=2^m vertices and E retained edges,

    4E-mN = 1^T B 1 <= N ||B||.

Its density 2E/(mN) is therefore at most 1/2+epsilon_m/2. Every fibre in either case has density strictly below 1/2+delta/2. On the other hand, the average of their densities is exactly m^(-1) sum_(i in T) p_i, which is greater than 1/2+delta/2 by selection of S. This is a contradiction.

The quantifiers fix delta, then m, then the Ramsey threshold for n. Uniformity in b_ij is needed because outside fibre values alter those constants. This proves only the stated implication; the required nonzero-pattern spectral lemma is open here, so the affine-curvature class remains unresolved.
