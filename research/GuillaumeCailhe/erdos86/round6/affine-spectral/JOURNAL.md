# Measured workshop journal

Objective: prove a uniform sublinear norm lemma for the three nonzero affine-curvature models, or find a rigorous asymptotic obstruction. Scope was this directory only; round-five files were not edited.

Baseline: round five had the exact normal forms, a conditional density reduction, and no proved norm estimate. Only the 011 model had exploratory eigenvalue values through n=14; those did not establish an asymptotic conclusion.

New argument: in the untested middle model 101, b=0, a_i=L_i R_i. At every even Hamming level k, the edges to level k-1 all have phase zero, because the other bits have odd total weight. Their unsigned biregular inclusion graph has eigenvalue sqrt(k(n-k+1)). Taking k even nearest (n+1)/2 proves a linear lower bound on the full signed adjacency norm.

Best and latest result: a proved all-dimensional obstruction, liminf ||A_n||/n>=1/2, to the proposed norm lemma. This does not provide a C4-free dense construction; the full positive-edge graph has explicit fully positive squares. No asymptotic upper density result or prize is claimed.

Validation: standard-library exact verifier, dimensions at most ten, square identities, incidence degrees, and integer norm certificates. No floating point eigenvalues or external theorems were needed. The route is stopped after this decisive obstruction; no weaker norm conjectures or large finite campaigns were started.
