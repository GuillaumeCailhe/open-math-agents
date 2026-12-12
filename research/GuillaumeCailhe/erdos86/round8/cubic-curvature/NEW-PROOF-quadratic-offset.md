# Half density for one cubic gate modulo arbitrary quadratics

All polynomials are Boolean functions over F2. This proves a restricted-class asymptotic half-density theorem, using the previously proved one-gate-plus-affine theorem. It does not prove the result for all cubics or all C4-free cube graphs. No novelty-priority or prize claim is made.

Earlier `EXTENSION.md` recorded the limitation of transferring the pure-gate matching step verbatim. That limitation remains valid. The proof here bypasses it: bounded controls are compressed to two ordered parity bits, on which a quadratic offset reduces to an affine offset modulo the gate. The earlier extension was unresolved at the time of that note; it is settled by the argument below.

## 1. Statement and finite direction bound

Let H be C4-free in Q_n, with edge signs h_i=(-1)^q_i, retained densities p_i=(1+E h_i)/2, and exponents

    q_i = L_i Q_i + A_i,                                  (1)

where L_i is affine linear and Q_i,A_i are arbitrary quadratics. Ranks, supports, and coefficients may all depend on n and i. Initially only q_i itself must be invariant under its own edge flip. Then

    limsup_(n->infinity) p(H_n) <= 1/2.

More strongly, for every epsilon in (0,1] there is a finite N(epsilon), independent of n, such that at most N(epsilon) directions have sign bias at least epsilon. Representation (1) is needed only for these high-bias directions; the other directions may be arbitrary edge functions.

Here is a precise finite choice. Let T(delta) be the explicit finite constant of `../bias-combinatorics/PROOF.md`, equation (3), for the already proved class q=LQ+ell with affine ell. Put

    r = floor(2log_2(1/epsilon)),
    delta = epsilon/8,
    m = max(2, ceil(4T(delta)/epsilon)),
    c = 2^(2(r+1)),
    N(epsilon) = R_2(m;c)-1,                              (2)

where R_2(m;c) is the ordinary c-color graph Ramsey number. All constants are fixed before the ambient dimension grows. They are extremely large; no practical numerical improvement is asserted.

## 2. Positive-bias bounded-offset normal form

First substitute x_i=0 in the complete representation (1). The function q_i is unchanged by edge invariance, degrees do not increase, and all its factors now ignore x_i.

For a direction of bias at least epsilon, a constant gate gives a quadratic phase whose nonzero-bias parity dimension is at most r. Otherwise condition on the nonconstant gate. Its two branch sign means have average at least epsilon, so at least one has **positive** mean at least epsilon. Complement the gate if necessary to make this branch zero.

The quadratic on that affine branch has canonical parity dimension at most r, by the quadratic Gauss identity. Extend it to the whole space by the affine retraction onto the branch, exactly as proved in `EXTENSION.md`, section 1. The retraction commutes with the own edge flip, since the gate ignores x_i. This yields

    q_i = B_i + K_i R_i,                                  (3)

where K_i is affine linear, R_i is quadratic, B_i depends on at most r affine linear parity forms, and all are independent of x_i. The low-rank offset has positive bias at least epsilon. The constant-gate quadratic case is also included by taking K_i=0 and B_i=q_i.

For clarity, the divisibility step in (3) is algebraic. In affine coordinates (z,y) with z equal to the chosen gate, q_i is B_i(y)+zR_i(y). The zero branch is quadratic and the total degree is at most three, so R_i has degree at most two. This coordinate change is used only for the identity, not to change graph directions.

## 3. Ramsey compression of both gate and offset controls

For each high-bias direction choose a list C_i of r+1 linear forms: the linear part of K_i, followed by a parity basis for B_i, padded by zeros. Affine constants are absorbed into the functions computing K_i and B_i. These controls all annihilate e_i. Dependence or repetition in the padded list causes no difficulty.

For i<j color their pair by the ordered cross-evaluation vectors

    (C_i(e_j), C_j(e_i)).

There are at most c colors from (2). If at least R_2(m;c) high directions exist, choose an m-element homogeneous subset I, keeping coordinate order. There are vectors a,b such that C_i(e_j)=a and C_j(e_i)=b whenever i<j are in I.

Fix any outside-coordinate assignment y. Let P_i and S_i be the prefix and suffix parities among the free directions I, excluding i. Exactly as in `REDUCTION-controls.md`,

    C_i|_y = d_i(y)+bP_i+aS_i.

Therefore on this fibre the gate is affine in P_i,S_i and the offset is a Boolean function of those two bits:

    q_i|_y = K_i^y(P_i,S_i) R_i^y + G_i^y(P_i,S_i),       (4)

with R_i^y quadratic. No directional bias on this particular fibre is assumed. The restricted graph is C4-free.

## 4. Two-bit offset absorption

The following elementary identity is the closing step. Let P,S be two parity bits, possibly dependent or one identically zero, let K be affine in them, and let G be any Boolean function of them. If K is nonconstant on their realized affine image, then there exist affine functions ell,M on that image such that

    G = ell + K M.                                       (5)

Proof. The realized image is an affine space of dimension at most two. The hyperplane K=0 has dimension at most one, and every Boolean function on a space of dimension at most one is affine. Extend G|_(K=0) to an affine ell on the full image. The degree-at-most-two function G+ell vanishes on K=0. In affine coordinates (K,W), it is K times an affine function M; this is also valid when the image has dimension one. Affine functions on the image extend to affine functions of P,S. This proves (5). If K is constant, (4) is already quadratic, since G of two parity bits is quadratic.

Apply (5) to each direction on every fibre. Equation (4) becomes

    q_i|_y = K_i^y (R_i^y+M_i^y) + ell_i^y,

which is exactly the previously proved gate-plus-affine class. Constant-gate cases are quadratic and can be represented in that class with gate one. All factors can be chosen to ignore the own coordinate, since P_i,S_i and the already retracted factors do so.

## 5. The density contradiction and limits

The previous gate-plus-affine theorem gives on every m-dimensional fibre

    density <= 1/2+delta+T(delta)/(2m)
            <= 1/2+epsilon/4
             < 1/2+epsilon/2,                            (6)

using (2). Average (6) over all outside-coordinate assignments. Its left side averages exactly to m^(-1)sum_(i in I)p_i. But every selected direction has sign bias at least epsilon and hence p_i>=1/2+epsilon/2. This contradiction proves the finite bound N(epsilon).

Consequently

    p(H) <= 1/2+epsilon/2+N(epsilon)/(2n).

Fix epsilon, let n tend to infinity, and then let epsilon decrease to zero. This proves the stated asymptotic half-density result. Restriction and averaging do not preserve individual high biases on each fibre; only their average is used, and the fibre estimate is uniform over all coefficients.

## 6. Scope and verification

The result covers an arbitrary quadratic offset A_i in a single product L_iQ_i. It does not cover a sum of two unrelated products, or the ordered two-gate class of `REDUCTION-controls.md`; the latter remains the reduced target for all cubic phases. An arbitrary vertex gauge can introduce several cubic products or higher degree, so no arbitrary-gauge extension is claimed.

The proof's inputs are the quadratic Gauss/parity lemma, finite graph Ramsey, and the proved one-gate-plus-affine theorem. The fixed-bias normal form and two-bit absorption are proved above. `verify_quadratic_offset.py` checks (5) exactly for all sixteen Boolean functions G and all six nonconstant affine K on two independent bits, finding affine ell and M in all 96 cases. Lower-dimensional images are handled by the proof, not by an independence assumption. The check is a consistency certificate; the density theorem is the all-dimensional argument.
