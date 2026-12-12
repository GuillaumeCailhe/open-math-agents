# A fixed-bias reduction to two ordered parity gates

This is a structural reduction, not a proof of the remaining two-gate density bound. No novelty or prize claim is made. It does not assume simultaneous alignment of the full control spaces.

## 1. Individual fixed-bias input and own-coordinate invariance

For epsilon>0, the primary [Haramaty--Shpilka theorem, Theorem 1](https://arxiv.org/pdf/0908.2853) supplies a finite r=r(epsilon), independent of the ambient dimension, with the following consequence. Any cubic exponent q_i whose sign bias has magnitude at least epsilon can be written

    q_i = A_i + sum_(a=1)^r C_ia Q_ia + G_i(C_i1,...,C_ir),  (1)

where A_i and Q_ia are quadratic, C_ia are linear, and G_i is a Boolean function. One may take r(epsilon)=O(log^4(1/epsilon)) as epsilon tends to zero, with absolute constants left unspecified. Quadratic and lower-degree q_i are included by setting the controls and G_i to zero and taking A_i=q_i.

To obtain (1), take a basis of the span of all linear parts of the theorem's control forms. Combine coefficients of each basis form into its quadratic Q_ia. Affine constants in product gates are absorbed into A_i, and constants in the inputs of G_i into that function. Pad each ordered basis with zero controls to length r. The bases for different directions need not be related. This padding is only a common indexing convention for the finitely many cross-evaluation colors below.

If q_i is an edge exponent, q_i(x+e_i)=q_i(x). Substitute x_i=0 in its whole representation (1). It still computes exactly the same q_i, because q_i itself is unchanged by that substitution. This does not increase any degree or the control dimension. Hence we can and do arrange

    C_ia(e_i)=0,

and make all displayed factors independent of x_i. Bias is unchanged since the function q_i is unchanged. No own-coordinate invariance of an arbitrary initial factorization is being assumed.

## 2. Ramsey selection and the exact fibre normal form

Let S be a set of directions with sign biases at least epsilon. Fix the coordinate order. For i!=j write

    v_ij=(C_i1(e_j),...,C_ir(e_j)) in F2^r.

Color each unordered pair i<j in S by the ordered color (v_ij,v_ji). There are at most 2^(2r) colors. The ordinary finite Ramsey theorem for pairs therefore gives an m-element subset I whenever

    |S| >= R_2(m; 2^(2r)),

where R_2 is the multicolor graph Ramsey number. On the selected subset there are fixed vectors a,b in F2^r such that, for every i<j in I,

    v_ij=a,       v_ji=b.                                 (2)

Fix any assignment y of all coordinates outside I. Write z_i for the free coordinates and define the ordered parities

    P_i(z)=sum_(j in I,j<i) z_j,
    S_i(z)=sum_(j in I,j>i) z_j.

The subscript S_i here denotes suffix parity, not the original direction set. Own-coordinate coefficients vanish by section 1. Thus every control restricts exactly to

    (C_i1,...,C_ir)|_y = c_i(y) + b P_i + a S_i.            (3)

The prefix coefficient is b and the suffix coefficient a with the coloring convention (2). Reversing the names a,b would give the opposite convention but the same result.

The constant vector c_i(y) is allowed to depend on the direction and outside assignment. Substituting (3) into the product sum gives a quadratic term from c_i, a prefix parity times one quadratic, and a suffix parity times another quadratic. Also

    G_i(c_i(y)+bP_i+aS_i)

is a Boolean function of only two parity bits. Every such function has algebraic degree at most two, so its composition with P_i,S_i is quadratic. Absorb it into the quadratic offset. The resulting exact representation on **every** coordinate I-fibre is

    q_i|_y = A_i^y + P_i B_i^y + S_i D_i^y,               (4)

with A_i^y,B_i^y,D_i^y arbitrary quadratics, all independent of the own free coordinate z_i. Thus the cubic part modulo quadratics has at most two gates, whose varying controls are the position-defined prefix and suffix parities. The number r of individual control forms has disappeared from this fibre class. If a or b is zero, or dependent on the other, fewer gates suffice; no such extra simplification is required.

The graph on every fibre remains C4-free because it is an ordinary coordinate subcube. No general linear change of cube directions is used in the graph argument.

## 3. Exact conditional implication for high-bias direction counts

Let beta_m be any uniform upper excess over one half for the following m-dimensional class: C4-free graphs with exponents of the form (4), using the inherited order, arbitrary quadratic coefficients and no bias hypothesis on their individual directions. For example the trivial choice beta_m=1/2 always works. The missing substantive statement would be beta_m->0.

Suppose that statement is proved. For a fixed epsilon>0 choose m such that

    beta_m < epsilon/2,

and use r=r(epsilon) from section 1. Then every C4-free graph with cubic edge exponents has strictly fewer than

    R_2(m; 2^(2r(epsilon)))                              (5)

directions with sign bias at least epsilon. Indeed, otherwise choose I by Ramsey and apply (4). Each fibre has retained-edge density at most 1/2+beta_m. Averaging over all outside assignments gives

    (1/m) sum_(i in I) p_i <= 1/2+beta_m < 1/2+epsilon/2,

where p_i is the original directional density. But bias at least epsilon means every selected p_i>=1/2+epsilon/2, a contradiction.

This averaging is essential. The high directional biases need not persist on any particular outside-coordinate fibre, and no such persistence is claimed or needed. Uniformity of the proposed two-gate bound over all A_i^y,B_i^y,D_i^y and outside constants is required.

For completeness, a bound (5) independent of ambient n would imply asymptotic half-density for all cubic phases. For any fixed epsilon, all but a bounded number of directions have p_i<1/2+epsilon/2; the bounded exceptional set contributes at most a vanishing error after division by n. Let n tend to infinity and then epsilon tend to zero. Equivalently, if overall density exceeds 1/2+delta, there are more than delta n/(1-delta) directions with p_i>1/2+delta/2; apply the argument with bias threshold epsilon=delta.

The structural reduction (4) is proved. The needed uniform bound beta_m->0 for the ordered two-gate class is not proved here. Since that class itself consists of cubic edge phases, an asymptotic upper density theorem for all cubic phases would of course cover it; the value of this reduction is the restricted, dimension-independent shape of its two varying controls, not a completed solution.

No finite calculation, automatic global alignment, conditional preservation of high bias, or density improvement is inferred from Ramsey selection alone.

## Appendix: equality of the two asymptotic extremal densities

The reduction gives an exact equality of limiting extremal densities, not just a sufficient implication for the half-density target. Let a_n^cub be the largest density of a C4-free Q_n graph with cubic-or-lower edge exponents, and a_n^ord the corresponding maximum for the ordered two-gate form (4). These are maxima over finite graph sets. They need not be equal for a particular finite n.

Both classes are closed under coordinate restriction. For the ordered class, fixing outside bits replaces each prefix and suffix by that of the remaining ordered coordinates plus a constant; the constant multiples of the quadratic factors are absorbed into A_i. Averaging over all choices of m free coordinate directions and all assignments of outside bits consequently gives

    a_n^cub <= a_m^cub,       a_n^ord <= a_m^ord       (n>=m).

Both sequences have limits alpha_cub,alpha_ord equal to their infima. The canonical all-odd prefix-linear signing is in the ordered class and is C4-free, with density 1/2+1/(2n). Therefore both limits are at least one half. The class inclusion gives alpha_ord<=alpha_cub.

If alpha_cub=1/2 equality follows immediately. Otherwise fix

    1/2 < t < alpha_cub,
    0 < eta < t-1/2.

For arbitrarily large n (in fact every n), choose a cubic graph with density at least t. At least

    [eta/(1-t+eta)] n

directions have p_i>=t-eta. This follows by upper-bounding all high-direction densities by one and all others by t-eta. Their sign biases are at least epsilon=2(t-eta)-1>0.

Fix any m. For sufficiently large n the high-direction set exceeds R_2(m;2^(2r(epsilon))). Sections 1 and 2 give an ordered two-gate coordinate clique I of size m. The average density of its outside fibres is at least t-eta, so at least one such fibre has density at least t-eta. It is C4-free and belongs to the ordered class. Thus

    a_m^ord >= t-eta       for every fixed m,
    alpha_ord >= t-eta.

Let eta decrease to zero with t fixed, then let t increase to alpha_cub. This proves the reverse inequality and hence

    alpha_cub = alpha_ord.

All Ramsey thresholds are taken after t,eta,m are fixed; no uniform preservation of directional bias on individual fibres is used. The equality reduces the asymptotic cubic target to this particular ordered two-gate target, but supplies no new numerical upper bound on their common limit.
