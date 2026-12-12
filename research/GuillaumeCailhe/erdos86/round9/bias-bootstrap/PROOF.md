# Half density for cubic edge phases: a rank-decreasing bias bootstrap

All algebraic phases and polynomial degrees are over F2. Retain the edge in
direction i precisely when h_i(x)=(-1)^{q_i(x)}=+1. Its phase is invariant
under x->x+e_i. Write mu_i=E h_i and p_i=(1+mu_i)/2.

The proof below establishes asymptotic half-density for **all cubic-or-lower
edge phases**, using a known unconditional hypercube bound strictly below
5/8 and the known biased-cubic structure theorem. It does not establish
half-density for arbitrary Boolean edge phases, whose degrees may grow
with dimension. Thus it is not a solution of unrestricted Erdős86.

No bibliographic novelty, external human acceptance or prize is asserted.
Independent review and exact finite checks are recorded separately.

## 1. An external input, and a uniform directional consequence

Let a_n be the maximum density of an arbitrary C4-free subgraph of Q_n.
Uniform coordinate-face averaging gives a_n<=a_m for n>=m, so its limit
exists. We use only the established inequality

    lim a_n < 5/8.                                      (1)

A primary source stronger than needed is Balogh--Hu--Lidický--Liu,
[*Upper bounds on the size of 4- and 6-cycle-free subgraphs of the
hypercube*, Theorem1](https://arxiv.org/pdf/1201.0209), proving the limiting
upper bound0.6068. This is an imported theorem, not a recomputed certificate.
In particular, with

    beta=39/64=0.609375,

there is a fixed integer D>=2 such that every C4-free graph in every Q_d
with d>=D has density at most beta. We do not assert the bound beta for all
finite dimensions or give an explicit numerical D.

Consequently every C4-free cube graph, in any ambient dimension, has at most
D-1 directions with

    p_i >= 79/128 = 0.6171875.                            (2)

Indeed, if s>=D such directions existed, restrict to their coordinate set.
The average over outside assignments of its s-dimensional fibre densities
is the mean of those p_i, hence at least79/128>beta. Some fibre would violate
the definition of D. This argument uses no preservation of phase rank or
directional bias on individual fibres.

## 2. A class of presentations and the uniform induction statement

A phase has a presentation of parameters (k,r) if

    q_i(x)=G_i(C_i(x))
           +sum_(a=1)^k H_ia(C_i(x)) Q_ia(x),             (3)

where C_i is a list of at most r linear parity forms, G_i is an arbitrary
Boolean function of their values, H_ia are affine Boolean functions of those
values, and Q_ia are quadratic polynomials. Constants in affine controls can
be absorbed into G_i and H_ia. Lists can be padded by zeros. Everything may
depend on direction and ambient dimension; no rank or support bound is
imposed on the quadratics.

For fixed integers k,r>=0 and epsilon in (0,1], we prove:

    There is a finite T(k,r,epsilon) such that, in any C4-free cube
    graph, at most T(k,r,epsilon) directions simultaneously have
    mu_i>=epsilon and a presentation (3).                 (4)

Other directions of the graph are arbitrary. This last quantifier lets the
induction be applied directly to a selected set inside the current cube.

All displayed factors can be made invariant in their own edge coordinate:
substitute x_i=0 into the entire identity (3). Its left side is unchanged,
and the restrictions of its factors still have the same kinds and counts.
Hence every control annihilates e_i, and all Q_ia ignore x_i. No change of
hypercube coordinate directions is made.

## 3. Ramsey compression, with averaging in the correct order

Suppose many directions have mu_i>=epsilon and presentations (3). Choose an
ordered, zero-padded control list C_i of length r for each. Color an unordered
pair i<j by

    (C_i(e_j), C_j(e_i)) in F2^r x F2^r.

There are at most c=2^(2r) colors. If the high-direction set has at least
R_c(M) members, ordinary finite graph Ramsey yields an M-element subset I
with one color (a,b), where R_c is the diagonal c-color Ramsey number and
R_1(M)=M. Keep the coordinate order inherited by I.

Fixing an outside-coordinate assignment y gives exactly

    C_i|_y = d_i(y)+b P_i+a S_i,                         (5)

where P_i and S_i are the prefix and suffix parities within I, excluding i.
Thus all linear controls on this fibre are functions of these two bits.
The Q_ia restricted to the fibre are still quadratic.

The average of the fibre's mean sign bias equals the mean of the original
mu_i over I and is at least epsilon. Choose **one** outside assignment whose
mean bias is at least epsilon, and work henceforth in that current Q_M.
The restricted graph remains C4-free. At least

    epsilon M/(2-epsilon)                               (6)

of its directions have current bias at least epsilon/2. This follows by
bounding each bias by1 and each bias below the new threshold by epsilon/2.

All ranks used below are computed **after** this outside assignment has
been fixed, in the current Q_M. No rank from the larger ambient cube is
assumed to survive a large-codimension restriction. The next rank loss is
only for conditioning the two forms P_i,S_i in that current cube.

## 4. Regular directions have a quarter-grid bias

For the chosen epsilon set

    R=4+2 ceil(log2(max(64,4/epsilon))),
    tau=2^(2-R/2) <= min(1/64,epsilon/4).                 (7)

Call a current direction regular when every nonzero F2 combination of its
k current quadratics has polar bilinear rank at least R. For k=0 this
condition is vacuous. The polar rank of a quadratic F is the rank of
B_F(u,v)=F(u+v)+F(u)+F(v)+F(0).

Recall two elementary quadratic facts. Restricting to a codimension-d affine
space reduces polar rank by at most2d (delete d rows and d columns in an
adapted matrix). The quadratic Gauss identity says its sign bias is either
zero or has absolute value2^(-rank/2), with all affine terms included.

For a regular direction condition on the joint values of P_i,S_i. Their
rank d is at most2, so their realized image has2^d equally probable values.
On each nonempty branch, (3) and (5) become

    q_i = constant + sum_a h_a Q_ia,

with fixed bits h_a. If all h_a vanish, its sign mean is exactly+1 or-1.
Otherwise the Gauss identity and the rank loss of at most4 bound that
branch's absolute sign mean by tau. Ignoring these small terms leaves a
multiple of1/(2^d), and hence of1/4. Therefore

    distance(mu_i, (1/4)Z) <= tau.                       (8)

This includes dependent or identically zero prefix/suffix forms, and all
endpoints. For k=0 the grid statement is exact, since every branch is
constant; no quadratic rank assertion is needed.

If in addition the current mu_i>=epsilon/2, the nearest grid value provided
by the preceding construction is at least epsilon/2-tau>=epsilon/4>0.
It is therefore at least1/4. Hence

    mu_i>=1/4-tau>=15/64,
    p_i>=79/128.                                        (9)

By section1 there are at most D-1 regular directions above this threshold.
This bound applies to current directional densities before making any new
restriction. We never try to transfer the rank hypothesis into that further
subcube: only the universal C4-free density bound is used there.

## 5. Irregular directions lose a quadratic factor

For k>=1 an irregular direction has a nonzero lambda in F2^k for which

    F=sum_a lambda_a Q_ia

has polar rank<R. A quadratic of polar rank s depends on at most s+1 linear
parities, including any linear term along its radical. This follows by
splitting into its s-dimensional nondegenerate quadratic part and at most
one remaining linear form. Thus F depends on at most R parity forms.
Constants and the zero polynomial are included. These parity forms can be
chosen to ignore the own coordinate, because F itself ignores it.

Choose p with lambda_p=1. In the current presentation, already using only
the two linear controls P_i,S_i, substitute

    Q_ip=F+sum_(a!=p)lambda_a Q_ia.

The new coefficients H_ia+lambda_a H_ip remain affine functions of the old
two controls. The term H_ip F is a Boolean function of those controls and
the at most R new parity forms, so it is absorbed into the arbitrary G.
This gives a presentation of parameters

    (k-1, R+2)                                          (10)

for that direction in the **same current cube**. There is no need to
condition again or to align the new parity spaces across directions: the
inductive assertion (4) is uniform over all such spaces.

## 6. The finite recursion closes the induction

For k=0 choose

    M_0=max(2, floor((2-epsilon)(D-1)/epsilon)+1),
    T(0,r,epsilon)=R_(2^(2r))(M_0)-1.

If more such high directions existed, section3 gives a current cube with
more than D-1 directions above epsilon/2. Every direction is regular when
k=0; sections4 and1 forbid this. This proves the base without any assumption
about independence of arbitrary polynomial evaluations.

For k>=1 assume (4) for k-1, for every r and epsilon. Fix R from (7), set

    U=T(k-1,R+2,epsilon/2),
    M=max(2, floor((2-epsilon)(D-1+U)/epsilon)+1),
    T(k,r,epsilon)=R_(2^(2r))(M)-1.                       (11)

The inductive constant U is fixed before M, and M before Ramsey selection.
If too many high directions existed, section3 would yield more than
D-1+U current directions with bias at least epsilon/2. At most D-1 are
regular by (9). Every remaining one has presentation (10), contradicting
the induction bound U applied directly to these directions of the current
C4-free graph. This proves (4).

The recursion is finite: k decreases by one; epsilon is halved only a
finite number of times; R and each new number of controls are finite and
independent of M and of all original ambient dimensions.

## 7. Cubic phases follow from the individual bias theorem

[Haramaty--Shpilka, *On the Structure of Cubic and Quartic Polynomials*,
Theorem1](https://arxiv.org/pdf/0908.2853) applies to prime fields including
F2. For every fixed epsilon>0, any cubic with absolute sign bias at least
epsilon is a sum of boundedly many linear-times-quadratic products plus a
function of boundedly many linear forms. Its bounds depend on epsilon,
not dimension. Combining all these linear forms into C gives a presentation
(3) with finite uniform parameters k(epsilon),r(epsilon). Quadratic and
lower phases are included with one quadratic factor and coefficient1 if
necessary. Apply the theorem on the n-1 variables excluding the own edge
coordinate, or use the retraction in section2.

Consequently, in every C4-free cube graph whose high-bias directions are
cubic-or-lower, the number with mu_i>=epsilon is at most

    T(k(epsilon),r(epsilon),epsilon).

In particular, for graphs all of whose phases have degree at most3,

    density(H_n) <= 1/2+epsilon/2
                    +T(k(epsilon),r(epsilon),epsilon)/(2n).

Fix epsilon first, take n->infinity, then epsilon->0. The limiting upper
density is at most1/2. The prefix-linear odd-square signing supplies the
matching limiting lower bound, so the asymptotic extremal density of the
cubic class is exactly1/2. The ordered two-gate class, being cubic, is
covered as well.

## 8. Limits of the conclusion

This uses an existing unconditional upper bound as a bootstrap input; it
does not improve that bound for arbitrary phases. Arbitrary Boolean edge
functions need not have presentations (3) with k,r bounded at a fixed bias.
The proof therefore does not settle unrestricted Erdős86 or earn its
prize. It does not claim a practical finite-dimension bound, external peer
review, formal verification, or scientific priority. The named external
results, rank arguments and uniform induction are explicit dependencies.
