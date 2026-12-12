# Workshop journal

Initial objective: attack ordered two-gate cubics by eliminating a gate using C4-freeness. The root agent then supplied a stronger candidate based on a rank grid and induction on the number of quadratic factors, so the workshop switched to counter-review before pursuing a narrower construction.

Independent checks: reconstructed the representation class, rank-grid calculation on a fixed coordinate fibre, high-direction counting, low-rank factor substitution, base case, and induction quantifiers. The branch-image dimension can be zero, one, or two, always giving quarter-grid values. Rank tests must take place after outside bits are fixed. A rank strictly below integer R requires at most R parity controls, including balanced quadratic offsets. Representations are required only on the current high directions; otherwise direct induction would have an unnecessary gap.

Primary source checked externally: Balogh--Hu--Lidicky--Liu Theorem 1 gives asymptotic cube density at most 0.6068. Only existence of a finite dimension with density bound 0.6245 is used. No finite-dimension claim at 0.6068 was made.

Best/latest: no gap found in the reconstructed rank-count induction, conditional on the named established inputs. The new candidate concerns all cubic edge phases, not arbitrary edge functions and not the full prize conjecture. No external publication was attempted. Files are confined to this folder.

Validation: exact rational bounded grid example, no eigenvalue computation and no gauge search. The proof is the algebraic induction, not an extrapolation from the check.

Final candidate review: read bias-bootstrap/PROOF.md line by line after the root agent replaced the older parity-sunflower base by the exact k=0 grid and simplified constants to beta=39/64, tau<=min(1/64,epsilon/4), p_regular>=79/128. REVIEW-bootstrap.md records the independent review, with no gap found. The earlier REVIEW-grid-induction.md is a valid preliminary reconstruction with weaker constants and an unnecessary older base input; it should not be confused with the final candidate's dependency list. No old workshop or author proof was edited.
