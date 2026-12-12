# Independent review of the mixed-class frontier

Date: 2026-12-12. Reviewed `coefficient-extension/FRONTIER.md` and the complete short `coefficient-extension/PROOF.md`.

Verdict: **PASS, no gap found.** The example is an exact obstruction to the stated quarter-grid argument, including in one direction of a genuine C4-free quartic-phase graph. It does not disprove a half-density theorem for the combined class.

For each a, fixing its paired variables leaves Q_a equal to its independent private bit w_a plus a constant. Thus the four Q_a are exactly independent uniform bits. Every nonzero combination has a block-diagonal polar form of rank 2r times the number of selected blocks, in particular at least2r. The private linear bits affect uniformity but not polar rank.

The three terms Q1Q2, pQ3, sQ4 use disjoint independent random blocks. A product of two independent uniform bits has sign mean1/2. Their sum therefore has exact sign mean(1/2)^3=1/8. Equivalently, the conditional mean given p,s is1/2 on00 and0 on01,10,11. Its distance from the nearest quarter-grid point is exactly1/8, independently of r. Its retained-edge density is(1+1/8)/2=9/16, strictly below79/128. This blocks the claimed amplification even though all nonzero quadratic combinations have arbitrarily large polar rank.

For the graph realization, t is first, R=tF has degree at most5, and Delta_i R ignores coordinate i and has degree at most4. The sum of the canonical prefix phases around each coordinate square is1. The four gauge differences sum to0, since each vertex value occurs twice. Thus every square has phase xor1 and cannot have all four phases0: the positive graph is C4-free. In direction t, the canonical prefix is empty and Delta_t R=F exactly. Only one such biased direction is prescribed. No growing positive density gap follows.

The short arbitrary-coefficient extension is also valid: after Ramsey compression all coefficients are constant on the two-parity branches; low-rank elimination changes H_a to H_a+lambda_a H_p and absorbs H_pF into the arbitrary new G on the enlarged linear controls. Arbitrary coefficient truth tables are closed under these operations. The old recursion and its high-direction-only quantifier remain unchanged.

The two positive theorems therefore cannot simply be added by the existing proof. This review makes no claim that the union or sum class is mathematically impossible to handle by another argument, and no novelty or prize claim. No numerical calculation was needed for these exact identities.
