# Shallit 9: exact coupled matrix reduction

12 December 2026. **No proof or counterexample for Shallit's conjecture.** The result here is an all-orders, division-free identity reducing the scalar Hankel to coupled half-order Hankel blocks and two borders. It includes a genuine parity recurrence. The missing part is proving nonvanishing of the resulting coupled expression. No novelty claim or external submission is made.

This branch is distinct from the companion integer-Mahler investigation. Its sparse-indicator factorizations are not reclaimed here. The source conjecture is the four-letter candidate in [Cora and Jeffrey Shallit, December 2026, §4](https://arxiv.org/html/2612.10148v2#S4); finite-order verifications do not resolve it.

## Definitions

Let a be the fixed point of 1→12,2→23,3→14,4→32 beginning with1. Put E=(1,2,1,3), O=(2,3,4,2), so a_(2j)=E(a_j) and a_(2j+1)=O(a_j). Let c_j=1[a_j=1]. Then

    E(a_j)+O(a_j)=5−2c_j.

For any sequence f, H_f(k,m)=(f_(k+i+j))_(0≤i,j<m), D_f=det H_f, and Δf_j=f_(j+1)−f_j. Empty determinants are1. Here H_E means H_(E∘a), not an independent sequence.

## Even shift, even order: unimodular congruence

For order2m at shift2k, permute both rows and columns by parity. The matrix becomes

    [[A,B],[B,C]],
    A=H_E(k,m), B=H_O(k,m), C=H_E(k+1,m).

The simultaneous permutation changes no determinant sign. Apply the congruence with S=[[I,I],[0,I]], which has integer determinant1. It produces

    [[A,A+B],[A+B,A+2B+C]].

Write X=H_c(k,m), let J be the all-ones m-square, and define

    M=[[A,−2X],[−2X,C−A−4X]],
    u=(1_m,0_m)^T, v=(0_m,1_m)^T, U=[u v],
    R=[[0,1],[1,2]].

Because A+B=5J−2X, the transformed matrix is exactly

    M+5 U R U^T.                                  (1)

This is a congruence identity for every m and k, not a fit to determinants. There is no multiplication of noncommuting Hankel blocks in the argument.

## Border expansion valid even when M is singular

For any square M and the two columns u1=u,u2=v define

    B_ij=det[[M,u_i],[u_j^T,0]],
    B_2=det[[M,U],[U^T,0_2]].

For an arbitrary, possibly nonsymmetric M,

    det(M+s U R U^T)
      =det M−s(B_12+B_21+2B_22)−s² B_2.             (2)

To prove it, first work with a generic invertible M. The determinant lemma gives detM times det(I_2+s R U^T M^(-1)U). The linear coefficient is tr(R U^T adj(M)U), which equals −(B_12+B_21+2B_22). The quadratic coefficient is detR times the double-border determinant; detR=−1. Both sides of (2) are polynomials in the entries, so the identity holds for singular M as well. Equivalently apply the proof to M+tI over the rational-function field and specialize t=0 after clearing the polynomial identity. Thus no actual auxiliary determinant is divided by.

For symmetric M, B_12=B_21. Combining (1),(2) gives the exact integer identity

    D_a(2k,2m)=det M−10(B_12+B_22)−25 B_2.          (3)

The reduced M genuinely can be singular even when the original matrix is not: k=1,m=1 (original shift2,order2) gives detM=0, B_12=B_21=0, B_22=−2, B_2=1 and D_a=−5. Therefore simply proving detM nonzero, or dropping the borders, is not a valid induction strategy.

## Odd order at an even shift

For order2m+1 keep the first m even coordinates and m odd coordinates in the preceding order, then put the final even coordinate last. Extend the same shear S by1. Define vectors e_i=E(a_(k+m+i)), s_i=c_(k+m+i), i=0,...,m−1 and h=E(a_(k+2m)). The new reduced matrix is

    M_odd=[[M, b],[b^T,h]],  b=(e,−2s)^T.

Extend U by the final row (1,0). The actual transformed border is (e,e+O_vector)=(e,5*1−2s), precisely the border supplied by the update5URU^T. Its final diagonal update is zero since (1,0)R(1,0)^T=0. Consequently (1),(2),(3) apply unchanged to this odd-order reduced matrix and its extended U. This includes m=0.

## Odd shifts: one asymmetric border

For original odd shift K and order n≥2, cyclically move its first row to the end. This contributes sign (−1)^(n−1). The leading (n−1)-square is H_a(K+1,n−1), whose shift is even. Its right border, left border and corner are

    r_i=a_(K+n+i), l_i=a_(K+i), h=a_(K+n−1),
    i=0,...,n−2.

Apply the already-defined parity permutation/shear to that leading square and the same linear transformation to r,l. Replace its square by its reduced M, retain the transformed r,l,h as borders, and extend U with a zero row. The whole transformed matrix is again M_ext+5U_ext R U_ext^T. Formula(2), now without assuming B_12=B_21, multiplied by (−1)^(n−1), gives the original determinant. Order1 is just the corresponding nonzero letter. This proves the reduction for all shifts and all positive orders.

## A smaller parity recurrence

For the even-order case let f_j=E(a_j). Modulo2 the coupled matrix in (1) is

    [[H_f(k,m),J],[J,H_Δf(k,m)]].

The off-diagonal block has rank1. Formula(2) or a direct double-border expansion therefore gives

    D_a(2k,2m)
      ≡ D_f(k,m) D_Δf(k,m)
         + det(barH_f(k,m)) det(barH_Δf(k,m))  (mod2),

where barH is the ones-border [[H,1],[1^T,0]]. Integer row/column differences show for every Hankel matrix

    det(barH_f(k,m))=−D_Δ²f(k,m−1).

Indeed subtract each preceding row from the next in descending order, then do the same for columns. Only the first row/column retain nonzero border entries, and expanding along the final border leaves −H_Δ²f. Thus the final recurrence is

    D_a(2k,2m)
      ≡ D_f(k,m) D_Δf(k,m)
         + D_Δ²f(k,m−1) D_Δ³f(k,m−1)  (mod2).       (4)

This is a proved half-order parity recurrence through four auxiliary Hankel determinants. It gives nonvanishing whenever exactly one displayed product is odd. It does not guarantee that condition, and does not by itself close the auxiliary families under further decimation. No such closure or higher-adic invariant is claimed.

## Exact validation and controls

`coupled_recurrence.py` uses the MSB automaton to generate a, directly constructs every matrix in (1), and checks equality entry by entry after the specified row/column operations. It then compares (2) against an independent direct determinant of the original Hankel, using exact integer Bareiss elimination. It checks all four shift/order parities: orders1,...,20 at shifts0,...,63, plus orders24,31,32 at eight further shifts, totaling1304 cells. There are326 separate bit-Gaussian checks of (4). All passed, latest runtime2.218s on one CPU at BelowNormal priority.

The script also verifies the negative control at shift0,order4: the false commutative formula det(AC−B²) gives7, whereas the actual determinant is2. The true reduction does not use that formula. The singular-M example above is preserved in the JSON so it cannot be silently lost in an invertibility-based rewrite.

## A quickly rejected positivity enlargement

The companion branch considered relabelling the four letters by (1,2,1+t,2+t), with original t=2, and already found singular values at t=8 and t=−2. This branch tested the stronger possibility that an interval of positive t around2 might be uniformly nonsingular. It fails close to2.

For shift56,order10, the exact determinant polynomial in t, with coefficients listed from constant to degree10, is

    (−27,28,12,−30,60,−91,−25,−1,43,−6,−4).

It is positive at t=1997365/10^6 and negative at t=1997370/10^6, but equals−3 at t=2. Thus there is a real singular weight in that short interval below2. This is not an integer counterexample and does not exclude an argument specialized to exactly t=2 or a smaller interval.

`pencil_probe.py` used generalized floating eigenvalues only to propose brackets. `fixed_pencil_certificate.py` independently certifies this fixed matrix polynomial using only Python's standard library: its degree is at most10, so eleven exact determinant values determine it rigorously. The two rational endpoint signs are then checked both by polynomial evaluation and by scaled integer determinants. This is a finite polynomial identity proof with an a priori degree bound, not an all-orders recurrence fit. The other proposed brackets are preserved separately and are unnecessary to this certificate.

## Remaining obstacle

The reduction makes the rank1 constants and singular auxiliary matrices explicit, but its coupled M and mixed borders are not yet a closed nonsingular family. Further decimation produces mixed functions and forward differences; I found no invariant controlling the cancellation in (3). A separate inverse-based or scalar-valuation induction would need to justify every division and all cross terms. Neither the matrix identities nor the parameter counterchecks settle the conjecture or earn the offered prize.
