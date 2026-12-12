# Independent review: arbitrary quadratic offset for one cubic gate

Reviewed the complete new `../cubic-curvature/NEW-PROOF-quadratic-offset.md` and its normal-form input `EXTENSION.md`. No author files were edited. No large run or duplicate finite checker was performed. This is a written independent proof review.

Verdict: PASS. The argument proves asymptotic half-density for C4-free graphs whose edge exponents have the form L_iQ_i+A_i with arbitrary quadratic A_i. I found no gap in the normal form, Ramsey compression, two-bit absorption, explicit constants, averaging, or limit order. The separate ordered TWO-gate class remains unresolved, as the author states.

## 1. Fixed-bias bounded-offset normal form

Projecting all factors to x_i=0 is valid because their complete product-plus-offset equals an edge exponent invariant under flip_i. It preserves affine/quadratic degrees and restores individual own-coordinate invariance.

If the projected gate is nonconstant, its two affine branches have equal measure. Their normalized sign means average to at least epsilon, so at least one has positive mean at least epsilon. Complementing the gate makes this the zero branch and merely changes the quadratic offset. This is an exact identity, not a modification of the graph or its bias.

The quadratic exponent on the chosen branch has nonzero bias. Its canonical parity dimension equals its polar rank and is at most floor(2log_2(1/epsilon)). The rank bound uses the nonzero-bias quadratic fact, so no extra affine Walsh-support direction is needed. Extend the branch by the affine retraction x->x+K_i(x)g with the gate's linear part taking value1 on g. The retraction maps the uniform full cube uniformly onto the zero branch, so the positive mean of the low-dimensional offset is retained.

Because the gate ignores coordinate i, the retraction commutes with flip_i. Its low-dimensional offset is therefore still an edge function. The residual vanishes on K_i=0; in affine coordinates z=K_i it has no monomial without z. Its degree is at most three, so it is z times a polynomial of degree at most two. This algebraic coordinate change does not change the graph's edge directions.

The quadratic quotient can be taken own-coordinate invariant. For instance choose g with g_i=0 and keep x_i as a remaining affine coordinate; edge invariance of the residual forces the quotient to ignore it. Alternatively substitute x_i=0 in the quotient alone: q_i, the offset and gate are unchanged, so the identity persists. Thus all controls used subsequently can indeed annihilate e_i. Constant-gate quadratic phases are included by taking the new gate zero.

## 2. Ramsey compression

A list of r+1 controls suffices: at most r linear parity coordinates of the offset, together with the gate's linear part. Affine constants are absorbed into the truth tables, and zero padding or dependencies do not alter the finite number2^{2(r+1)} of ordered cross-evaluation colors.

On a homogeneous selected set, later-coordinate coefficients are a and earlier-coordinate coefficients b, giving exactly d_i(y)+bP_i+aS_i after fixing outside coordinates. Consequently the gate is affine in the two ordered parity bits, while the offset becomes a Boolean function G_i^y of those two bits. It does not matter that the offset's original truth table may involve many controls or that its coefficients vary with direction and outside assignment.

No high conditional bias is used. All original selected directions have high unconditional bias, and the representation is exact on every outside fibre.

## 3. Absorbing a two-bit offset

The proof correctly works on the ACTUAL affine image of(P_i,S_i). Its dimension is at most two, including the first and last directions where one parity may vanish. If the gate is constant on that image, the whole exponent is already quadratic: a Boolean function on an affine space of dimension at most two pulls back to a quadratic in the free coordinates.

If the gate is nonconstant there, its zero hyperplane has dimension at most one. Any Boolean function on that hyperplane is affine and has an affine extension ell to the full image. The remainder G+ell has degree at most two and vanishes on the zero hyperplane. In affine coordinates consisting of the gate and a remaining coordinate, it is the gate times an affine M. Thus G=ell+KM exactly. Affine functions on the image extend to affine functions of the two parity inputs.

After pullback to the original free coordinates, M and ell are affine, so the restricted phase is K(R+M)+ell. The new quadratic factor and affine offset ignore their own coordinate. This is precisely the class of the previously proved gate-plus-affine theorem. The argument does not mistake an arbitrary quadratic offset for an affine one before the two-bit compression; that compression is the valid new closing step.

## 4. Finite bound and quantifiers

For epsilon in(0,1], delta=epsilon/8 is a valid positive parameter for the earlier theorem. With m>=4T(delta)/epsilon,

    delta+T(delta)/(2m)<=epsilon/8+epsilon/8=epsilon/4.

Hence every selected m-dimensional fibre has density at most1/2+epsilon/4, strictly below1/2+epsilon/2. Each original selected direction has density at least1/2+epsilon/2. Averaging the uniform fibre bound over outside assignments gives a contradiction without claiming any individual fibre preserves the original directional biases.

Therefore at most R_2(m;2^{2(r+1)})-1 high directions exist, exactly the N(epsilon) stated. The choices r,delta,T,m and the finite Ramsey threshold depend only on epsilon; n grows afterward. Bounding other directions by1/2+epsilon/2 and exceptions by1 gives the deliberately loose density estimate1/2+epsilon/2+N(epsilon)/(2n). Fix epsilon, let n grow, then decrease epsilon to zero. The limiting half-density conclusion is justified.

The proof needs the one-gate-plus-quadratic representation only on the high directions. On the induced selected subcube, those are the only remaining edge functions, so arbitrary phases in other original directions cause no problem.

## 5. Scope

The previous eight-state blocker example correctly showed that the pure-gate matching argument cannot simply ignore missing edges from a quadratic offset. The new proof bypasses that obstacle through bounded offset controls and Ramsey compression; it does not contradict the example.

This is a valid positive theorem for one product L_iQ_i modulo arbitrary quadratics. It does not cover two unrelated products or settle the ordered two-gate reduction for all cubic phases. No arbitrary-gauge extension, unrestricted cube bound, or prize entitlement follows. The final note preserves these distinctions.
