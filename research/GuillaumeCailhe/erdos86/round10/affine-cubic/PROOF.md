# Half density with bounded linear control of cubic factors

All polynomials and functions below are over F2. This extends the rank-grid induction to bounded presentations using cubic factors and quadratic factors. It does not prove the result for all quartic phases, arbitrary Boolean phases, or unrestricted Erdős 86. No novelty, prize entitlement, or external acceptance is asserted.

## 1. Class and conclusion

For fixed nonnegative integers a,b,r, consider edge phases admitting presentations

    q_i = G_i(C_i)
          +sum_(u=1)^a H_iu(C_i) F_iu
          +sum_(v=1)^b K_iv(C_i) Q_iv,                    (1)

where C_i is a list of at most r linear parity forms, F_iu are polynomials of degree at most three, Q_iv have degree at most two, and G_i,H_iu,K_iv are arbitrary Boolean functions of the controls. Affine constants in controls may be absorbed into these functions. Only the entire phase q_i is initially required to be invariant under its own edge flip. Presentations, factors and coefficients may vary with direction and dimension.

**Theorem.** For every fixed a,b,r and epsilon in (0,1], there is a finite T(a,b,r,epsilon), independent of ambient dimension, bounding the number of represented directions with sign bias mu_i=E(-1)^q_i at least epsilon in any C4-free cube graph. Other directions may be arbitrary. Consequently a sequence with fixed presentation parameters in every direction has asymptotic upper edge density at most one half.

In particular this covers bounded sums of linear-times-cubic terms plus arbitrary quadratic terms and bounded-parity perturbations, with fixed complexity parameters. It does not automatically cover products of two arbitrary quadratics.

Substitute x_i=0 into every factor of a representation to make all its factors ignore x_i. The complete q_i is unchanged, and degrees and counts do not increase. This reduction is used throughout.

## 2. External inputs and notation for uniform structure bounds

We use two published inputs.

1. [Balogh--Hu--Lidicky--Liu, Theorem 1](https://arxiv.org/pdf/1201.0209) gives asymptotic C4-free cube edge density at most 0.6068. Fix beta=39/64. There is therefore a fixed finite D such that all C4-free Q_d graphs with d>=D have density at most beta. This imports an asymptotic theorem, not a claimed finite numerical bound at 0.6068. By coordinate-fibre averaging, any C4-free graph has at most D-1 directions with p_i>=79/128>beta.
2. [Haramaty--Shpilka, Theorem 1](https://arxiv.org/pdf/0908.2853) gives, for each fixed positive sign-bias threshold, boundedly many linear-times-quadratic factors and linear controls for a cubic over F2. The number depends only on the threshold. Lower-degree cases are included by one quadratic factor if needed.

Let B_3(t) be a finite uniform bound on the functional quadratic rank of every cubic of absolute sign bias at least t. Here functional quadratic rank rk_2(F) is the least s such that F=Gamma(Q_1,...,Q_s), with arbitrary Gamma and degree-at-most-two Q_j. Haramaty--Shpilka supplies B_3: its displayed quadratic factors and linear forms are all inputs of degree at most two. Take B_3(t)>=1 to include lower degrees. No separate bias-rank theorem is needed.

The other ingredients are finite graph Ramsey, elementary quadratic Gauss sums and the lemmas proved next.

## 3. A balanced low-rank cubic still has bounded linear controls

**Lemma 1.** For each integer R>=0 there are finite S_3(R),K_3(R) such that every degree-at-most-three F with rk_2(F)<=R has a presentation

    F=G(M)+sum_(j=1)^(K_3(R)) L_j(M) A_j,                (2)

where M consists of at most S_3(R) linear controls, A_j are quadratics, and L_j are affine functions of those controls. This does not require F to have nonzero bias.

Proof. Write F=Gamma(A_1,...,A_s), s<=R, with quadratics A_j. Let phi=(-1)^Gamma on the uniform s-bit cube. Its pointwise Fourier expansion gives

    1=sum_lambda hat(phi)(lambda)
           E(-1)^[F+sum_j lambda_j A_j].

Parseval and Cauchy--Schwarz give sum|hat(phi)|<=2^(s/2). Hence some quadratic P=sum lambda_j A_j satisfies

    |E(-1)^(F+P)| >= 2^(-s/2) >= 2^(-R/2).

This uses no independence or uniformity of the evaluated A_j. Apply Haramaty--Shpilka to the cubic F+P at that fixed threshold, then include P as one additional quadratic term. All its linear factors and remainder controls form M. This proves finite bounds S_3,K_3 depending only on R. Constants and lower-degree cases are included. If F ignores x_i, first project its functional-rank representation to x_i=0 and apply the structure theorem on the remaining variables, so all new factors can ignore x_i as well.

## 4. Restriction loses at most four functional-rank inputs

**Lemma 2.** If a cubic F is restricted to a codimension-d affine subspace, then

    rk_2(F) <= rk_2(F|_A)+2d.                            (3)

Proof. Use affine coordinates z_1,...,z_d normal to A and y along it, with A defined by z=0. Extend the restricted quadratic inputs independently of z. By telescoping the coordinate substitutions,

    F=F|_(z=0) + sum_(j=1)^d z_j R_j(z,y),

where each R_j has degree at most two. Computing this expression needs only the restricted inputs and the 2d additional inputs z_j,R_j, all of degree at most two. This proves (3). The telescoping version allows later z coordinates inside R_j; incorrectly requiring all R_j to depend only on y would omit cross terms. Affine origins cause no issue after recentering.

In particular conditioning the two prefix/suffix parities loses at most four inputs. Quadratic polar rank, separately, loses at most four units under that same conditioning.

## 5. Common Ramsey compression and the regular grid

Choose a large set of directions of bias at least epsilon with presentations (1). Padding controls to length r, color i<j by (C_i(e_j),C_j(e_i)). There are c=2^(2r) colors. A homogeneous M-set has, on every outside-coordinate fibre,

    C_i=d_i+bP_i+aS_i,

with fixed vectors a,b and the position-defined prefix/suffix parities P_i,S_i. All coefficient functions therefore depend only on two varying parity bits. Choose one outside assignment for which the mean sign bias on the M-set is at least epsilon. At least epsilon M/(2-epsilon) current directions have bias at least epsilon/2. Individual biases are not claimed to persist on every fibre.

All ranks below are computed on this fixed current Q_M, after the outside assignment. Put

    tau=min(epsilon/4,1/64),
    R_2=4+2ceil(log_2(1/tau)),
    R_3=B_3(tau)+4.

Call a direction regular if both conditions hold:

- every nonzero combination of its b quadratics has polar rank at least R_2;
- every mixed combination sum lambda_u F_iu+sum eta_v Q_iv with lambda!=0 has functional quadratic rank strictly greater than R_3.

Combinations with nonzero coefficients which cancel to constants or lower degree are included in these tests; they are not silently discarded.

Condition on the actual image of (P_i,S_i), of dimension d<=2. The branch probabilities are 2^-d and every coefficient becomes a constant. If all coefficients vanish, the branch sign is exactly plus or minus one. If the cubic coefficient vector is zero but the quadratic vector is nonzero, the Gauss formula and polar rank loss give absolute branch bias at most tau. If the cubic vector is nonzero, a branch bias at least tau in absolute value would give restricted rk_2<=B_3(tau), and then (3) would imply ambient rk_2<=R_3, a contradiction. Thus that branch bias is less than tau as well.

Deleting these small branch means leaves an integer multiple of one quarter, with total error at most tau. A regular current direction with mu_i>=epsilon/2 must therefore satisfy

    mu_i>=1/4-tau>=15/64,
    p_i>=79/128.

There are at most D-1 such directions. This also handles endpoints or dependent parity bits. If a=b=0 the grid is exact and both regularity conditions are vacuous.

## 6. Every irregular direction decreases the factor pair lexicographically

First classify any direction failing the quadratic condition as quadratic-irregular. A nonzero combination of its quadratics has polar rank less than R_2 and hence depends on at most R_2 linear parities, including a possible balanced linear term. Solve for one quadratic factor in the combination and substitute. Its multiple by the old arbitrary coefficient is absorbed into G of the old two controls and these new parities. The other coefficients remain arbitrary functions of those controls. The resulting presentation parameters are

    (a,b-1,2+R_2).                                      (4)

For every other irregular direction there is a mixed combination F with at least one cubic coefficient and rk_2(F)<=R_3. Apply Lemma 1 to F, using at most S_3=S_3(R_3) new linear controls and K_3=K_3(R_3) new quadratic factors. Solve the mixed relation for one cubic factor. Substitution changes coefficients of the remaining cubic and old quadratic factors by arbitrary functions of the old controls. Multiplying (2) by the old coefficient adds H_old*G_new to the new G, and introduces quadratic coefficients H_old*L_j. These are arbitrary functions of the enlarged controls, as permitted in (1). This gives parameters at most

    (a-1,b+K_3,2+S_3).                                  (5)

The number of quadratics may increase, but the number of cubics decreases. A mixed combination that is already quadratic or constant is harmless: Lemma 1 includes it, and one cubic factor still disappears. All new factors can ignore the own coordinate. These operations are exact and occur in the same current cube.

Arbitrary coefficient functions in (1) are essential. Their products with new linear controls need not be affine functions of the enlarged controls. Imposing affine coefficients during this step would leave a genuine closure gap.

## 7. Uniform finite lexicographic induction

Induct on the pair (a,b), with the cubic count primary. Assume all smaller pairs are handled for every r and epsilon. Set

    U_2 = T(a,b-1,2+R_2,epsilon/2)   if b>0, otherwise 0,
    U_3 = T(a-1,b+K_3,2+S_3,epsilon/2) if a>0, otherwise 0.

Choose an integer M>=2 with

    epsilon M/(2-epsilon) > D-1+U_2+U_3,

and define

    T(a,b,r,epsilon)=R_(2^(2r))(M)-1.

Here R_c is ordinary diagonal multicolor graph Ramsey and R_1(M)=M. If too many high directions existed, the Ramsey fibre of section 5 would have more than D-1+U_2+U_3 current high directions. The regular, quadratic-irregular and remaining cubic-irregular classes have the three respective upper bounds, by section 5, (4), (5), and the inductive hypothesis applied only to those represented directions. This is a contradiction.

For (a,b)=(0,0), use the same definition with U_2=U_3=0; the exact grid proves the base. The induction is well founded: quadratic removal decreases b with a fixed; cubic removal decreases a and may set b to any larger but finite value. Equivalently use an outer induction on a, proving the statement for every b by an inner induction. All thresholds and structure bounds are fixed before M is selected and are independent of ambient dimension.

Finally at most T directions have bias at least epsilon, so

    density <= 1/2+epsilon/2+T(a,b,r,epsilon)/(2n).

Fix epsilon, let n grow, then let epsilon decrease to zero. This proves the theorem. It is a class with bounded presentation complexity, not a proof that arbitrary quartic or Boolean phases possess such complexity.

## 8. Exact checks and limits

`verify.py` checks the balanced correlation lemma for all 256 truth tables of three nonuniform, dependent quadratic evaluations; the rank-restriction telescoping identity on all sixteen homogeneous cubic parts in four variables with a fixed lower-degree offset; and one factor-removal identity with explicitly nonaffine coefficient functions. All checks use integer or rational arithmetic. They validate finite identities, not the imported structure and density theorems or scientific novelty. No large scan, gauge search, or external publication was performed.
