# The quadratic-factor bootstrap allows arbitrary control coefficients

The cycle9 bootstrap theorem remains valid for presentations

    q_i=G_i(C_i)+sum_(a=1)^k H_ia(C_i) Q_ia,

with at most r linear controls C_i, k quadratic factors Q_ia, and **arbitrary
Boolean truth tables H_ia**, rather than only affine H_ia. The counts k,r
are fixed, or uniformly bounded at each fixed positive bias threshold.
Consequently this class has asymptotic C4-free edge density at most1/2.

This is a small extension of the written cycle9 theorem, not an extension
to arbitrary functions of the quadratic factors. The dependence on those
factors is still affine over F2 when the linear controls are fixed.

The finite recursion T(k,r,epsilon) from cycle9 is unchanged. To verify the
extension, check each part of that induction:

1. Own-coordinate retraction preserves arbitrary truth-table functions of
   the projected linear controls and does not increase their number.
2. Ramsey compression gives C_i=c_i+bP_i+aS_i on each chosen fibre. Each
   H_ia(C_i) is constant after conditioning P_i,S_i, regardless of its
   truth-table degree. The same quadratic combination occurs on that
   branch, so the high-rank quarter-grid estimate is unchanged.
3. For a low-rank combination F=sum lambda_a Q_ia, solving for Q_ip
   changes each other coefficient to H_ia+lambda_a H_ip. This is again an
   arbitrary Boolean function of the old controls. The term H_ip F is
   absorbed into G on those controls and the bounded parity forms computing
   F. No affine-degree restriction was used in this step.
4. The k=0 Ramsey/grid base has no H coefficients. The same count of regular
   and irregular directions, with the same order of choices, closes the
   recursion. Other directions may still be arbitrary.

These are the only places the coefficient type enters the cycle9 proof.
Thus the stronger presentation class obeys its identical uniform bound.
The imported universal C4-free bound below5/8, quadratic Gauss identity
and finite Ramsey theorem are the same dependencies. No new numerical
bound or unrestricted Erdős86 solution is asserted.
