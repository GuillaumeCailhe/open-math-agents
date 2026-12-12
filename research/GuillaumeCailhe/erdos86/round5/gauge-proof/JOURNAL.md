# Proof journal

Scope: only this directory; round4 sources remain frozen. No publication/contact or broad finite campaign. Parent requested a general argument or a rigorous obstruction, with precise limits.

1. Re-read the global gauge criterion and the exact bipartite reduction. Kept the outer/global optimization requirement explicit; the2-CNF formulation alone is not a proof.
2. Derived a positive one-defect theorem. An initial odd-dimension-only argument was strengthened using the simultaneous switch of both endpoints of a retained edge. This proves D≤0 for every new maximizer after one edge reversal in every dimension, and shows the new maximum is M or M−1. The proof is analytic; the Q5 computation is not an induction base.
3. Investigated extension to arbitrary defects with the root. Identified a gap in the suggested M_new≥M−k: toggling absent defects adds them, so deleting all defects from an old maximizer is generally outside the correct orbit. The root withdrew the unconditional O(k²) conclusion. Retained the proved estimate with the actual old deficit delta and the floor(delta/2) refinement.
4. Constructed an infinite Hamming-code obstruction. Its star forest has D~n²2^n/8, yet is strictly edge-optimal against every admissible switch of support<(n+1)/2. Density tends to zero; its orbit's true global optimum has D≤0. This obstructs the local shortcut, not the dense/global theorem.
5. `python verify.py`:small exact functional/defect regressions and Hamming blocking certificates. It does not scan a new large cube or infer an all-dimension result numerically. Proofs are in README; captured output is `verification.json`.

Best positive result: unconditional one-edge theorem. Best obstruction: all sublinear-support local searches can be trapped with non-negligible normalized D. Last result: multi-defect inequality with delta explicit. Missing: control of delta or a genuinely global norm argument for arbitrary flux. No general/asymptotic solution, bibliographic priority or cash award is claimed. The Hamming-code construction is classical; the present arguments were developed collaboratively with the root and require ordinary mathematical review.
