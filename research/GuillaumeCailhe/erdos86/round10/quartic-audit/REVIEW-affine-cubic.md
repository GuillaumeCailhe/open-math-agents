# Independent manuscript review: affine-cubic/PROOF.md

Date: 2026-12-12. Read every section of `work/prize-round10/affine-cubic/PROOF.md` after its appearance on disk. This supersedes the manuscript-pending qualification in REVIEW-concept.md for this specific written version.

Reviewed SHA256: `22f6091d7f8ec63fc4261fad7a0a3e65153cf3e8072583ef4071a737828c35c8`.

Verdict: **PASS, no mathematical gap found**, within the stated bounded-presentation class and imported primary results. This is not independent human peer review, a novelty certification, or a solution to unrestricted Erdős #86.

- The class permits arbitrary bounded-control coefficient functions, which is exactly the closure needed when cubic elimination produces H_old times a new linear factor.
- Lemma 1's Fourier argument remains valid for dependent, nonuniform quadratic evaluations. It obtains absolute correlation; the cited cubic structure theorem uses absolute bias. Lower-degree degenerations are explicitly handled.
- Lemma 2's telescoping decomposition allows cross terms in the normal coordinates. It proves loss at most 2d in functional rank and therefore at most four for the two parity constraints. No false assumption about a quadratic remainder depending only on tangential coordinates is present.
- The proof fixes the outside fibre before selecting high current directions and before any rank test. This prevents the key rank-transfer gap encountered in the earlier bootstrap sketches.
- Mixed cubic combinations have a nonzero cubic coefficient and use functional rank. Pure quadratic combinations use polar rank. Cancellation of the cubic degree remains in the irregular test and allows elimination of a chosen cubic factor.
- Regular branches have means near 0 or exactly plus/minus 1, with uniform branch weights 1, 1/2 or 1/4. The resulting quarter grid and the 79/128 density amplification use tau<=epsilon/4 and tau<=1/64 correctly.
- The universal bound on the number of directions of density at least 79/128 follows by selecting D directions and averaging their coordinate fibres. No rank conditions need survive that secondary restriction.
- Quadratic irregularity is assigned first. Each such direction has parameters (a,b-1,2+R2). The other irregular directions have parameters (a-1,b+K3,2+S3). Both are strict predecessors in the stated outer induction on a and inner induction on b, for every finite control count and positive bias threshold.
- Both predecessor bounds refer to the same current cube and only to the directions in their own irregular class. The other directions need no presentation. All constants are chosen before M. The base (0,0) is the exact controlled quarter-grid case.
- The final density estimate follows from at most T directions having bias >=epsilon; fixing epsilon before n and then sending epsilon to zero is valid.

Scope: the separate QUADRATIC-PRODUCT-BARRIER.md exhibits fixed-positive-bias quartics requiring unboundedly many linear controls in this presentation class, regardless of the number of cubic factors. It does not invalidate a separate argument which treats products of quadratics directly.

Also read `coefficient-extension/PROOF.md`: its arbitrary-H extension of the round9 quadratic bootstrap is valid. The same Ramsey compression and low-rank substitution work with arbitrary bounded truth tables, and the published recursion is unchanged.
