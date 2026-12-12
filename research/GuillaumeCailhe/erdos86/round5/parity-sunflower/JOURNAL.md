# Research journal

## Objective and baseline

Study a proof route for Erdos86 outside the earlier constant-curvature and finite monoid searches. The prior round5 result was conditional on small curvature influence; there was no general reason for that hypothesis to hold. Root proposed exploiting bounded-dimensional parity information using subspace sunflowers and requested a separate proof and bounded verifier. Work is isolated to this directory.

## Iteration 1: parity-span sunflower

Hypothesis: a common parity core is unchanged by selected coordinate flips, and direct petals give independent conditional variables. Verification: the core is contained in every selected direction's coefficient hyperplane, hence has zeros at all selected coordinates. Translated edge events stay measurable in their original parity spaces. The union bound gives positive probability for a retained parallel pair whenever its conditional directional density exceeds1/2. Independence of two such pairs contradicts C4-freeness. This proves the finite sunflower inequality, with no assumption of unconditional independence.

The required sunflower extraction follows by maximal direct sums, a repeated nonzero intersecting vector, and quotient induction. The explicit recurrence handles spaces of dimension at most r and repeated indexed members. Primary-source check found the strong sunflower definition and the same standard proof framework in Ihringer--Kupavskii, arxiv2505.03671v2. Consequently no novelty is claimed for that input.

## Iteration 2: quadratic phases

Potential obstacle: arbitrary quadratic phases do not have uniformly bounded rank, and their linear terms can destroy bias. Resolution: only directions whose density exceeds1/2+1/(2m) require a low-dimensional parity representation. Their nonzero bias forces invariance under the radical of the quadratic bilinear form, and Gauss averaging bounds rank by a constant depending only on m. Balanced high-rank directions have density exactly1/2 and need no representation bound. Carlet's author-hosted book, Section5.2.1 Proposition55, verifies the Gauss facts with affine terms included. Proof uses the original cube coordinate directions, not a general linear coordinate change.

## Exact bounded validation

`verify.py` passes in0.489seconds on the observed machine, with one processor and BelowNormal Windows priority. Counts and source SHA256 are stored in checks.json. Every polynomial of degree<=2 in n<=4 variables is tested, including all linear and constant coefficients. All Q3 graphs and relevant conditional sunflower fibres are checked. The extraction is checked on73 indexed families including thresholds through F(3,3)=10523; this is a test of the recursive implementation, not enumeration of all ambient families.

## Best and latest state

Best=latest: complete self-contained fixed-r parity-span theorem and all-quadratic-phase asymptotic half-density corollary, conditional only on belonging to those classes. No unrestricted upper-bound improvement, prize claim, publication, or arbitrary-gauge extension. The theorem remains valid for n-dependent rules; r is fixed in the first theorem, while the quadratic reduction fixes m before n tends to infinity. Any extension beyond quadratic degree would require a new bias-versus-structure theorem and a compatible independence argument; none is presumed here.
