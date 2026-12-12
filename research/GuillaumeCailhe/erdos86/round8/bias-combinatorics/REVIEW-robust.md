# Independent review: robust finite-subcube closure

12 December 2026. Reviewed root-polynomial-factors/PROOF-robust-closure.md. **PASS for the averaging lemma, gated-class application and direction-threshold version.** No author file modified and no new numerical experiment run.

A uniform coordinate m-face preserves mean ambient density. Its mean disagreement count is exactly m2^(m−1)eta, because there are m2^(m−1) face edges and each ambient edge has equal sampling multiplicity. Markov controls the bad-face probability without assuming any independence. On a good face the two graphs coincide, so H restricted there inherits C4-freeness from G even if H globally has many squares. Closure under restrictions is therefore precisely the sufficient hypothesis; global admissibility of H is unnecessary.

For the natural normalization 0≤a_m≤1, the coefficient1−a_m is nonnegative and replacing the actual bad probability by its union bound has the correct sign. If an available a_m exceeds1, the displayed bound is merely trivial and may be replaced by1 before the proof. Fixing m before eta_n→0, then m→∞, justifies the asymptotic statement with no rate assumption. There is no hidden requirement eta_n to beat an exponential in n.

For a chosen direction set, the conditional face density averaged over outside bits is the mean of its original directional densities, and the mean discrepancy is its mean directional error. Thus the same bound applies. With a_m≤1/2+delta/2, the strict error condition makes the upper bound strictly smaller than1/2+delta, contradicting the hypothesized selected directions. This is a valid fixed-threshold statement, not an extraction result for arbitrary cubics.

One wording precision in the application paragraph: the quantity initially required to be invariant under its own-coordinate flip is the **total phase q_i=L_iQ_i+ell_i**, not necessarily the product L_iQ_i alone. Restricting ALL three factors to xi=0 preserves q_i by invariance of that total phase, even when the product and offset separately change. Replacing the two occurrences of 'product' in that explanation by 'total phase' would align it exactly with the proved class and avoid an accidental stronger hypothesis. This does not affect the generic lemma or its mathematical application using the total-phase interpretation.

No approximation to this class is produced for unrestricted extremizers; the note correctly retains that remaining gap.
