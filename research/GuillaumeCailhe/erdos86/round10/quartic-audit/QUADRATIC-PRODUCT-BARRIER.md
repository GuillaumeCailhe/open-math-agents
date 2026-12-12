# A bounded-control obstruction for biased quartics

Date: 2026-12-12. This is an algebraic barrier to one proposed reduction, not a C4-free graph counterexample to the desired asymptotic theorem.

Let U and W each have dimension 2r over F_2, with coordinates (u_j,v_j) and (a_j,b_j). Put

`A(u,v)=sum_(j=1)^r u_j v_j`,

`B(a,b)=sum_(j=1)^r a_j b_j`,

`F_r=A B`.

For every r>=1, F_r has degree four and

`E(-1)^F_r = 1/2 + 2^(-r) - 2^(-2r-1) >= 1/2`.

Indeed E(-1)^A=E(-1)^B=2^(-r), and the blocks are independent, so the sign is negative exactly when A=B=1. Thus this is a fixed-positive-bias family with just TWO quadratic functional controls.

## Every affine restriction of codimension below r remains quartic

Let x+V be any affine subspace of U direct-sum W of codimension c<r. Then

`dim(V intersect U) >= 2r-c`, and similarly for W.

The polar alternating forms of A and B on their respective 2r-dimensional blocks are nondegenerate. A totally isotropic subspace has dimension at most r. Since 2r-c>r, there are s,t in V intersect U with polar_A(s,t)=1, and p,q in V intersect W with polar_B(p,q)=1.

Consider the fourth additive derivative of F_r in directions s,t,p,q. Since s,t are wholly in the first block and p,q wholly in the second, it equals

`Delta_s Delta_t Delta_p Delta_q (A B) = polar_A(s,t) polar_B(p,q) = 1`.

This constant identity also holds at every affine basepoint x. All four directions belong to V. Therefore F_r restricted to x+V cannot have algebraic degree at most three. This proves the claim for EVERY nonempty affine fibre, not only a coordinate fibre or one selected assignment.

The minimum possible codimension is exactly r: setting all u_j=0 makes A and hence F_r identically zero, and has codimension r.

## Consequence for the proposed bounded-control class

Suppose F_r could be represented as

`G(C)+sum_i H_i(C) cubic_i + sum_j K_j(C) quadratic_j`,

with C a list of t linear controls, arbitrary coefficient truth functions, and any number of cubic/quadratic factors. Fix any nonempty C fibre. Its codimension is at most t, and all coefficients become constants. The restricted polynomial then has degree at most three. The preceding result forces t>=r.

In particular there is no dimension-independent control bound for this family, even if arbitrarily many cubic factors are permitted. The same obstruction rules out rewriting every biased quartic as boundedly many linear-times-cubic terms plus an arbitrary bounded-linear-control function: fixing all those linear forms and controls would produce a bounded-codimension cubic fibre.

This does not rule out a successful argument treating quadratic products directly, common nonlinear controls, or additional C4-free compatibility. It rules out dropping the quadratic-product terms from the general biased-quartic decomposition by this particular linear-control reduction.

## Compatibility with a C4-free quartic-phase graph

The obstruction can occur in a retained-edge direction of a genuine C4-free graph whose every phase has degree at most four. Add a first coordinate t, define the vertex gauge R(t,x)=t F_r(x), and set

`q_i(x)=sum_(j<i) x_j + Delta_i R(x)`.

Every q_i ignores its own coordinate. The canonical linear parts have xor one around every square, while the gauge derivatives cancel around that square. Consequently the four phases have xor one, so the graph of zero-phase edges is C4-free (and so is its complement). Since R has degree five, its coordinate derivatives have degree at most four. In the first direction, q_t=F_r, so its edge density is `(1+bias(F_r))/2 >=3/4`.

This shows that C4-freeness and degree at most four do not force every positively biased individual direction into a uniformly bounded-linear-control cubic-factor presentation. There is only one prescribed obstructed direction here; it does not contradict a theorem limiting the NUMBER of high directions, nor an asymptotic half-density theorem. No claim about novelty of this gauge device is made.

## Relation to the primary source

Haramaty–Shpilka, [On the Structure of Cubic and Quartic Polynomials](https://arxiv.org/pdf/0908.2853), Theorem 3, PDF page 5 / printed page 4, gives biased quartics as bounded sums of linear-times-cubic and quadratic-times-quadratic terms. F_r belongs to the latter type. The source does not claim that type is removable. The proof above supplies the obstruction needed for this audit; no priority claim is made for the example or argument.
