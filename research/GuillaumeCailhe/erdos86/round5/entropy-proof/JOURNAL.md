# Curvature/Fourier proof journal

Objective: an effective mathematical lemma toward a general upper bound, with proofs or tiny counterchecks rather than another construction search or large finite optimization. Work stays in this folder.

Baseline: the primary arXiv2611.27284v2 reports p<0.59088405; this branch does not improve that unrestricted bound. Earlier rounds excluded constant curvature asymptotically using Ramsey, and ruled out several gauge-exchange mechanisms. Those families are not reopened as candidate counterexamples.

Best result: exact finite bound1/2+1/(2sqrt(n)) for arbitrary direction-dependent constant curvature, plus an effective general density bound in terms of mean curvature influence. Validation: original standard-library run PASS in0.219s; root's independent replay PASS in0.234s. Main infinite problem remains unsolved.

1. Read upper86, global-gauge, exchange-counterexample and one-defect notes. Reconfirmed that the missing gauge-existence/exchange theorem cannot be assumed. Read primary coordinate-face and fully-frustrated sources.
2. Initial edge-function influences give a direct density/influence tradeoff, but no universal small-influence property: even natural half-density signings have linear edge influence. Changed to gauge-invariant curvature influence instead of trying to force the wrong regularity assumption.
3. Derived the random-face conditional bound using the previous Ramsey barrier as an initial ingredient. Bianchi parity gives alpha=(2/3)beta exactly; expected bent3-faces in a q-face is binom(q,3)2^(q-3)beta. No independence assumption is used.
4. Improved the constant-curvature ingredient: directions p_i>1/2 form an odd-curvature clique, so the signed-fibre argument applies directly. This removes Ramsey entirely and gives the sharp-form finite upper bound1/2+1/(2sqrt(n)) for this class. Integrating agent independently checked the conceptual argument.
5. Wrote self-contained proof, q=3/4 edge cases, asymptotic alpha→0 corollary and optional logarithmic rate. No claim that alpha→0 follows from C4-freeness or extremality.
6. Falsified the tempting automatic-regularity/low-entropy shortcut with an explicit old-mechanism example: both colors C4-free, density1/2+1/(2n), normalized curvature influence tending to2/3 and curvature Fourier entropy exactlyzero. Credit clarifies that this reuses the prefix/suffix-weight idea, not a new family search.
7. Exact checker:4096 Q3 fields;2902 legal and730 constant-curvature;4164 signed-square identities;36 small greedy examples used only as regression inputs;3516 sampling tests; explicit formulas n3..10. PASS. No floating-point optimum or large enumeration is used.
8. Independently reviewed root's spectral-repair double count: odd-outside3-faces give middle hexagons; each deleted edge covers k(n-1-k), yielding deletion fraction at least1/16 and limit1/12. Review sent to parent; no edits made outside this folder.

Stopping boundary for this batch: the conditional proof is complete and validated. It does not control arbitrary high-influence extremizers. The explicit counterexample prevents silently inserting a false universal alpha-small assumption.
