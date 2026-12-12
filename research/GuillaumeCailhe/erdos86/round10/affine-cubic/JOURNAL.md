# Workshop journal

Goal: extend the rank-grid bootstrap to bounded cubic factors with bounded linear controls, without editing earlier workshop sources.

Approach 1, balanced functional-rank removal: a cubic may have zero bias despite small functional quadratic rank. Fourier expansion of its defining truth table gives a quadratic modulation with fixed nonzero correlation; Haramaty--Shpilka then yields bounded linear controls and quadratic factors. This bypasses the missing direct balanced-cubic bias hypothesis. The proof uses the pointwise Fourier identity and does not presume independent quadratic evaluations.

Approach 2, rank under the current two-control restriction: telescoping along at most two normal coordinates represents the discarded cubic part as at most two products of a linear and a quadratic. This costs at most four functional-rank inputs. Requiring the quotient quadratics to be independent of both normal coordinates would be false; the actual telescoping permits later coordinates.

Closure audit: arbitrary coefficient truth tables are retained, because multiplying an old coefficient by a new linear control need not remain affine. Low quadratic relations remove a quadratic factor. Low mixed cubic relations remove a cubic factor and introduce boundedly many quadratics. Lexicographic induction closes with cubic count primary. All rank tests occur after choosing the outside fibre.

Best/latest: a complete all-dimensional restricted-class proof is written in PROOF.md, with finite quantifiers and named published inputs. It covers bounded sums of linear-times-cubic terms with bounded linear-control remainders and quadratic factors. It does not automatically cover Q1*Q2 products or all quartics and is not unrestricted Erdős86. Independent parent review remains appropriate before integration. No novelty or prize claim.

Validation: small exact rational and Boolean identity checks, no large computation or external publication. All work is restricted to this directory.

Second review: read ../quartic-products/PROOF.md line by line and wrote REVIEW-products.md, with no gap found and no checker rerun. Its regular branch references are all +/-1/2, whose even number gives the quarter grid; combining that class with presentations admitting zero branch references is not justified. Parent independently reviewed the mixed-factor proof. The present directory is frozen after the review.
