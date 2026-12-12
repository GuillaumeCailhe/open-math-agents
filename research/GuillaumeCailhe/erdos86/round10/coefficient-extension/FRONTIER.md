# Why the two positive extensions cannot simply be added

The mixed-factor theorem treats phases affine in boundedly many cubic and
quadratic factors after fixing bounded linear controls. The separate
quadratic-product theorem treats one product UV plus a quadratic offset.
Neither conclusion asserts closure under adding these phases together.
C4-freeness is a condition on the full sign graph, not on separate summands.

There is also an exact obstruction to the quarter-grid step for a proposed
combined presentation. Let r>=1 and take four disjoint variable blocks with

    Q_a=w_a+sum_(j=1)^r u_aj v_aj,    a=1,2,3,4,

with an independent private bit w_a in each, and two more independent bits
p,s. Each Q_a is exactly uniform, independently of the others, because of
its private bit. Every nonzero linear combination has polar rank at least
2r, however large r is. Define the quartic

    F=Q_1 Q_2+p Q_3+s Q_4.

The three summands use disjoint random blocks, so

    E(-1)^F=(1/2)(1/2)(1/2)=1/8.                       (1)

Equivalently, conditioning the two linear controls p,s leaves branch bias
1/2 on their00 branch and zero on the other three. The mean is exactly1/8,
not near an integer multiple of1/4 even at arbitrarily large quadratic
combination rank. The positive directional density is9/16, below the
79/128 threshold used by the bootstrap.

This is a bounded-complexity biased quartic, so the example directly blocks
using the old quarter-grid assertion for a mixture of one quadratic product
and controlled linear quadratic terms. It does not disprove a density bound
for that mixed class; a different argument could still work.

It can be realized in one direction of an actual C4-free graph. Add a first
coordinate t, put vertex phase R=tF, and use edge phases

    q_i=sum_(j<i)x_j + Delta_i R.

The four edge phases around every square XOR to1: the prefix contribution
is1, and every contribution from R occurs twice. Thus the positive graph
is C4-free. The t-edge phase is F and has fixed sign bias1/8. All edge
phases have degree at most4. Only one high direction is prescribed, so this
does not contradict a uniform bound on the number of high quartic
directions, and does not create an asymptotic density gap.

The independent bounded-control barrier for Q_1 Q_2 in
`../quartic-audit/QUADRATIC-PRODUCT-BARRIER.md` explains why simply discarding
the product type in the general biased-quartic structure theorem is also
unjustified. The remaining general quartic case needs a new step; neither
positive class settles unrestricted Erdős86 or its prize.
