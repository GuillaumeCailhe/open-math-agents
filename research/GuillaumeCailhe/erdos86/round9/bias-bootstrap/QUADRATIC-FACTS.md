# Quadratic facts used in the bootstrap

These are standard facts; the elementary derivations here include affine
terms and balanced quadratics. They do not supply an unrestricted graph
bound or a novelty claim.

Let q:F2^n->F2 have degree at most2, and let
B(x,a)=q(x+a)+q(x)+q(a)+q(0) be its alternating polar form. Write K for its
radical and s for its rank, so dim K=n-s.

For k in K, q(x+k)+q(x)=q(k)+q(0), independent of x. The right side is a
linear function ell(k) on K. Its kernel K0 has codimension at most one in
K. The function q is invariant under all translations in K0, so it factors
through the quotient F2^n/K0, of dimension at most s+1. Thus at most s+1
linear parity forms compute q. Constants use no nonconstant forms.

For mu=E_x(-1)^q(x), changing variables between a pair of points gives

    mu² = E_a (-1)^(q(a)+q(0)) E_x (-1)^B(x,a)
         =2^(-n) sum_(a in K) (-1)^ell(a).

The sum is either zero, if ell is nonzero, or |K|. Consequently mu=0 or
|mu|=2^(-s/2). This proves the Gauss bound, including balanced offsets.

Finally, in a basis adapted to a codimension-d linear subspace, restriction
of B deletes d rows and d columns. Deleting each row or column decreases
matrix rank by at most one, so the restricted rank is at least s-2d.
An affine translation of that subspace changes only the affine terms of
the restricted quadratic and not its polar form. These arguments establish
all three rank/bias facts used in the current-cube induction.
