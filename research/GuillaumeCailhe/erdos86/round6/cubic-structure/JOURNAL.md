# Campaign6 journal

## Baseline

Round5 proved a half-density barrier for quadratic phases plus functions of a fixed number of individual parities. Biased-cubic structure alone could not give bounded parity dimension, and replacing parity spaces by polynomial coefficient spaces was already refuted. This campaign therefore sought a compatible conditioning mechanism rather than repeating that false substitution.

## New hypothesis and mechanism

The useful intermediate hypothesis is a common linear control space U whose fibres make all edge exponents quadratic, or more generally members of the earlier class C_t. Individual bounded control spaces are not assumed to align automatically.

Initial concern: conditioning on U may not be preserved by selected edge flips. Resolution: if q is invariant under flip_i and a_0 in U has coefficient_i1, the affine map x->x+(a_0.x+c)e_i retracts each ker(a->a_i) fibre onto a full-U fibre while leaving q unchanged. C_t is closed under affine pullback, including rank-deficient maps. Thus the unstable parity can be removed for that direction.

Directions with the same evaluation functional on U share the same stable kernel. There are at most2^s such classes. Restrict to their coordinate subcubes, apply the already-proved finite C_t bound, and sum. This yields the stated2^s/n error; the control dimension may even grow if2^s=o(n). Root independently reviewed the retraction and finite-bound summation before freezing.

## Comparison with the earlier class

Taking U=0 recovers all of round5's C_t class. A single common control z permits zQ with arbitrarily high quadratic rank. For P_r=z sumu_av_a, every nonzero directional derivative has degree exactly2. If P_r were a quadratic plus a function of t linear parities, the annihilator of those forms would have only derivatives of degree<=1; therefore t>=2r+1. This proves strict inclusion rather than merely another presentation of the old class. The proof includes a sparse C4-free family demonstrating class separation, with no density claim attached.

## Sources and remaining gap

Re-read primary Haramaty--Shpilka arxiv0908.2853, Theorem1 and its introduction: characteristic two is included in the relevant bias structure. Kaufman--Lovett ECCC2008/072 supplies general lower-degree functional rank over prime fields. Neither source supplies a common linear control space across an unbounded family of different edge functions. Their union can be too large, and independent linear petals do not make arbitrary quadratic evaluations independent. No extension to all cubics has been inferred.

## Exact validation and frozen state

Standalone verify.py PASS in4.3105424seconds, one CPU and BelowNormal priority. Counts:69420 exhaustive n<=4 edge-function/linear-space pairs;184844 exact intrinsic fibre-degree equalities;7108 retraction-map points;300 general affine pullbacks of C_3;1026 direction classes and88176 stable-subcube checks; strict-comparison examples r1..4. Full output and source SHA256 are in checks.json. The checker does not replace the mathematical all-dimension proof.

Best=latest: the common-control theorem and its verified finite bound, containing the earlier class. All-cubic extension remains open here because the required simultaneous alignment is additional. Campaign stops at this exact result; no large enumeration, publication or edits outside this assigned directory.
