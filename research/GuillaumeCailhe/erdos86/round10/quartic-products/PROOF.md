# Half density for one product of two quadratics modulo quadratics

All polynomials are Boolean functions over F_2. Let a directional edge be retained exactly when h_i=(-1)^{q_i}=+1; write mu_i=E h_i and p_i=(1+mu_i)/2. Edge exponents are invariant under their own coordinate flips.

## 1. Statement and external input

For C4-free Q_n graphs with

    q_i=U_i V_i+A_i,                                      (1)

where U_i,V_i,A_i are arbitrary quadratics, the asymptotic extremal density is exactly1/2. Factors, ranks and supports may depend on n and direction. More strongly, for every fixed epsilon>0 there is a finite bound, independent of n, on the number of directions of sign bias at least epsilon that satisfy(1). Other directions may have arbitrary edge functions.

This is a restricted quartic theorem, not a theorem about all quartics or unrestricted Erdos86. It includes an affine-times-quadratic term modulo quadratics. It does not assume that a quadratic gate is stable under other coordinate flips.

The only substantive external graph input is an unrestricted asymptotic C4-free density bound strictly below5/8. [Balogh--Hu--Lidicky--Liu, Theorem1](https://arxiv.org/pdf/1201.0209) gives0.6068. Consequently there is a fixed D>=2 such that every C4-free cube of dimension at least D has density at most39/64. Therefore, in ANY C4-free cube, at most D-1 directions can satisfy

    p_i>=79/128.                                         (2)

Otherwise average over fibres of their coordinate set to obtain a C4-free cube of dimension at least D and density at least79/128>39/64. This counting consequence uses no polynomial rank preservation.

We also use elementary quadratic Gauss facts: a quadratic of polar rank s has sign bias0 or magnitude2^{-s/2}; s is even; it depends on at most s+1 affine parities, and on at most s parities if its bias is nonzero. Restriction to codimension d lowers polar rank by at most2d. These follow from the radical/coset computation or the affine Walsh support formula; see [Carlet, Section5.2.1](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf#page=194). Linear terms and constant functions are included.

## 2. Ramsey compression and the parity-only base

For directions with at most r linear controls C_i, project the entire presentation to x_i=0. Its edge function is unchanged, the controls remain linear, and quadratic factors remain quadratic. All controls and factors can thus ignore x_i. Pad lists by zeros.

Color i<j by(C_i(e_j),C_j(e_i)), using at most2^{2r} colors. On an M-element homogeneous set, after fixing outside coordinates,

    C_i=c_i+bP_i+aS_i,

where P_i,S_i are the prefix/suffix parities in the selected coordinate order, excluding i. Every old control is a function of these two actual linear forms. Their realized image has dimension d<=2 and2^d equally likely values. All counts below are independent of the outside constants.

If the original selected directions have biases at least epsilon, choose one outside assignment whose mean sign bias is at least epsilon. This exists by averaging. In the resulting current Q_M, at least

    epsilon*M/(2-epsilon)                                (3)

directions have current bias at least epsilon/2. No individual high bias is assumed preserved on each fibre. All subsequent quadratic ranks are recomputed on this current cube, AFTER the outside assignment.

Let R_c(M) denote the finite c-color graph Ramsey number. For parity-only phases q_i=G_i(C_i), a compressed current bias is exactly on the quarter-grid(1/4)Z. Therefore a positive current bias is at least1/4, giving(2). Define

    m_0(r,e)=max(2,floor((2-e)(D-1)/e)+1),
    T_0(r,e)=R_{2^{2r}}(m_0(r,e))-1.                      (4)

Then at most T_0(r,e) directions can simultaneously have bias at least e and depend on at most r parities. Indeed, more would produce by(3) more than D-1 positive current directions. Arbitrary truth tables G_i are allowed, and no independence of nonlinear evaluations is used.

## 3. Auxiliary theorem: one quadratic with an arbitrary control coefficient

Fix r and e in(0,1]. There is a finite T_1(r,e) bounding the high-bias directions having

    q_i=G_i(C_i)+H_i(C_i)Q_i,                             (5)

where G_i and H_i are BOTH arbitrary Boolean functions of at most r linear controls and Q_i is quadratic. In particular H_i need not be affine. This modest extension of the cubic bootstrap is proved here rather than presumed from its original affine-coefficient formulation.

Set

    R_1=4+2ceil(log_2(max(64,4/e))),
    tau_1=2^{-(R_1-4)/2}<=min(1/64,e/4),
    B_1=T_0(R_1+2,e/2),
    m_1=max(2,floor((2-e)(D-1+B_1)/e)+1),
    T_1(r,e)=R_{2^{2r}}(m_1)-1.                           (6)

Apply Ramsey compression and(3). For a current direction with polar rank(Q_i)>=R_1, condition on P_i,S_i. On each branch H_i is0 or1. If0, its sign mean is exactly+1 or-1; if1, the restricted quadratic has rank at least R_1-4 and mean of magnitude at most tau_1. Thus mu_i is within tau_1 of the quarter-grid. A current bias at least e/2 forces its grid value positive, so mu_i>=1/4-tau_1>=15/64 and(2) applies. At most D-1 such high directions exist.

If instead rank(Q_i)<R_1, encode it by at most R_1 affine parities, possible because rank s<R_1 gives s+1<=R_1. Equation(5) is now a Boolean function of those parities and the current two controls. Its bias and function are unchanged. By(4), at most B_1 such directions can have current bias at least e/2. The choice m_1 makes(3) exceed D-1+B_1, a contradiction. This proves(6).

## 4. Product plus bounded linear-control offset

Fix r and e. There is a finite T_P(r,e) bounding high directions with

    q_i=U_iV_i+G_i(C_i),                                 (7)

where U_i,V_i are quadratics and G_i is arbitrary on at most r linear controls. Set

    R_P=4+2ceil(log_2(max(128,8/e))),
    tau_P=2^{-(R_P-4)/2}<=min(1/128,e/8),
    B_P=T_1(R_P+2,e/2),
    m_P=max(2,floor((2-e)(D-1+B_P)/e)+1),
    T_P(r,e)=R_{2^{2r}}(m_P)-1.                           (8)

As before compress and choose a current cube of mean sign bias at least e. Call a current direction regular if all three nonzero combinations of U_i,V_i have polar rank at least R_P. On each P_i,S_i branch the three conditional quadratic biases are bounded by tau_P. The elementary identity

    (-1)^{uv}=[1+(-1)^u+(-1)^v-(-1)^{u+v}]/2             (9)

shows that its branch sign mean differs from(-1)^{G_i}/2 by at most3tau_P/2.

The average of these reference values+/-1/2 over2^d branches, d<=2, belongs to(1/4)Z. The parity of the number of branches matters: for d=2 the sum of four signs is even, so the denominator is4, not8; d=0,1 give subgrids. Consequently the current mu_i is within3tau_P/2 of the quarter-grid. Since

    3tau_P/2<=3/256<1/64,
    3tau_P/2<=3e/16<e/4,

a current bias at least e/2 again gives mu_i>=15/64 and(2) bounds regular high directions by D-1.

For an irregular direction, a nonzero combination F of U_i,V_i has rank<R_P and depends on at most R_P affine parities. There are only three cases:

    F=U_i:       U_iV_i=F V_i,
    F=V_i:       U_iV_i=F U_i,
    F=U_i+V_i:   U_iV_i=(1+F)U_i.                        (10)

The last identity uses the Boolean function identity U_i^2=U_i. Thus(7) becomes one quadratic times an ARBITRARY function of the new parity controls, plus a control truth table. It belongs to(5) with at most R_P+2 controls, without any further restriction or loss of bias. At most B_P current high directions are irregular. The choice m_P contradicts(3), proving the product bound(8).

## 5. Normalizing an arbitrary quadratic offset

Suppose q=UV+A has positive sign bias at least epsilon. Multiply(9) by(-1)^A and average:

    mu(q)=[mu(A)+mu(A+U)+mu(A+V)-mu(A+U+V)]/2.            (11)

At least one S=A+uU+vV, u,v in F_2, has absolute sign bias at least epsilon/2, since the sum of the absolute coefficients in(11) is2. It is quadratic and hence depends on at most

    r_epsilon=floor(2log_2(2/epsilon))                    (12)

linear parities. Complete the product exactly:

    q=(U+v)(V+u)+(S+uv).                                 (13)

The shifted factors are still arbitrary quadratics, the offset is a Boolean function of at most r_epsilon parities, and q and its positive bias are unchanged. The mean of S need not be positive; only its absolute nonzero bias is used to bound its parity dimension. All factors can be made own-coordinate invariant first, and the low-parity representation can be chosen on the n-1 other coordinates.

Therefore at most T_P(r_epsilon,epsilon) directions can have positive sign bias at least epsilon and representation(1). Every other directional density is below1/2+epsilon/2. For graphs all of whose exponents satisfy(1),

    p(H)<=1/2+epsilon/2+T_P(r_epsilon,epsilon)/(2n).         (14)

Fix epsilon, let n grow, then decrease epsilon to zero. This proves the stated upper density1/2. The canonical prefix-linear signing lies in(1) by taking U=0 and A linear and approaches1/2, giving the matching limiting lower bound.

The finite recursions are not circular: T_0 is proved first, then T_1 from T_0, then T_P from T_1. Rank thresholds depend only on the fixed bias parameter, not the Ramsey dimension. No simultaneous core invariance or independence is assumed.

## 6. The next obstruction is genuinely different

This proof does not cover TWO arbitrary products of quadratic factors. In the ideal uniform four-factor limit, a phase UV+WX has bias1/4. Adding the two-bit offset ps of bias1/2 makes the full bias1/8, below the quarter-grid amplification needed to contradict the known unrestricted bound. This is not just an unattainable formal limit.

For any r, take four quadratics on disjoint variable sets,

    Q_a=z_a+sum_{j=1}^r u_aj v_aj,     a=1,2,3,4,

with private linear bits z_a, and independent control bits p,s. They are exactly independent uniform bits: condition on all paired variables and use the private z_a. Every nonzero combination has polar rank at least2r, arbitrarily large. Nevertheless

    E(-1)^{Q_1Q_2+Q_3Q_4+ps}=1/8.                        (15)

Thus regularity plus fixed positive bias alone cannot force the same quarter-grid amplification for two products. This is a function-level obstruction to this proof mechanism, not a C4-free graph construction or a counterexample to the desired density theorem.

[Haramaty--Shpilka, Theorem3](https://arxiv.org/pdf/0908.2853) gives biased-quartic decompositions with bounded SUMS of linear-times-cubic and quadratic-times-quadratic terms. Those sums are not reduced to(1) here. No all-quartic result, unrestricted Erdos86 solution, arbitrary-gauge conclusion, priority claim or prize entitlement is asserted.
