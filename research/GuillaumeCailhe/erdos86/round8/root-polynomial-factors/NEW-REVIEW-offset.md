# Integrating review of the quadratic-offset extension

The original gate-plus-affine theorem has already received independent AI
review and exact replay. Read the new quadratic-offset proof in full.

The high-bias normal form is valid: a quadratic gate fibre has positive
sign mean at least epsilon, so its canonical parity support is bounded by
floor(2log2(1/epsilon)). Affine retraction extends that branch without
changing its mean or own-coordinate invariance. The residual is divisible
by the gate and has quadratic quotient. Include the gate and offset
parities in the local control list before the Ramsey selection.

On a homogeneous coordinate clique every one of these controls is affine
in just prefix and suffix parity. The bounded-parity offset becomes a
two-bit Boolean function, irrespective of its original truth table size.
The realized image may have dimension0,1 or2. If the gate is nonconstant
there, its zero hyperplane has dimension at most1; the offset restricted
there is affine. Subtract an affine extension and divide by the gate,
obtaining an affine quotient. Constant gates yield a quadratic phase.
Thus every restricted graph is genuinely in the already proved class.

The fibre bound is uniform; no retention of individual biases after
conditioning is assumed. The chosen constants give excess at most
epsilon/4, less than the original high-direction excess epsilon/2. Fix all
constants before taking n to infinity. No gap found in this extension or
in its robust-closure corollary. It covers one cubic gate modulo all
quadratics, not two gates or all cubics.

This is written AI review, not independent human review or a priority claim.
