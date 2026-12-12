# Independent review: quartic-products/PROOF.md

Date: 2026-12-12. Read the complete manuscript independently of its checker.

Reviewed SHA256: `ef99916f54d1d832995930743614ae23f5362e2004d66d5185d55d06369cec22`.

Verdict: **PASS: no mathematical gap found** in the theorem for `q_i=U_i V_i+A_i` with arbitrary quadratic factors/offsets, or in its stronger bounded-number-of-high-directions formulation. This is an internal mathematical review, not external peer review or a novelty certification. The proof explicitly does not cover arbitrary quartics or unrestricted Erdős #86.

## Normal form and correlations

The exact identity (9) has coefficients (1,1,1,-1)/2. After multiplication by the quadratic-offset sign, its coefficient l1 norm is two. Thus mu(q)>=epsilon forces SOME S=A+uU+vV to have ABSOLUTE bias >=epsilon/2; it need not have positive bias. For a quadratic with nonzero bias, the radical's linear part vanishes, and it is determined by exactly its polar-rank number of affine parities, up to an offset constant. The rank is at most floor(2log2(2/epsilon)). Therefore (12) includes every relevant case, including constant S.

The completion identity `(U+v)(V+u)+(S+uv)=UV+A` is correct over F2. The new offset is an arbitrary bounded-parity function; q and its sign do not change. Own-coordinate retraction is carried out before selecting S, so the new factors and parity representation may ignore that coordinate.

## The regular-pair quarter grid

In the current cube, regularity tests ALL three nonzero combinations U,V,U+V. Conditioning the two actual parity controls loses at most four polar-rank units for every combination. Formula (9) therefore puts each conditional product bias within 3tau_P/2 of +1/2; the offset changes only its sign.

There are 2^d equally weighted branches, d<=2. For d=2 the four reference signs sum to an even integer. Dividing their +/-1/2 contributions by four yields an integer multiple of 1/4, not merely 1/8. For d=0 or 1 the resulting values are subgrids of the same quarter grid. The error remains bounded by 3tau_P/2 after averaging. Its bounds by 3/256 and 3e/16 ensure a high direction with current bias >=e/2 has a strictly positive reference grid value and density at least79/128.

This parity argument requires a product with coefficient identically one on every branch. It would not survive an arbitrary extra control coefficient multiplying UV: branch reference values could mix +/-1 and +/-1/2 and produce an eighth grid. The manuscript does not make that invalid generalization.

## Irregular pairs and recursion

If U or V is low polar rank, encode it with at most R_P affine parities. If U+V=F is low rank, the exact Boolean-function identity `UV=U(U+F)=(1+F)U` reduces the pair to one quadratic with an arbitrary control coefficient. This uses U^2=U as a Boolean function and is valid despite formal polynomial squares before multilinearization.

The auxiliary theorem allows precisely that arbitrary coefficient. Its high-rank branch has reference values0 or +/-1 and a quarter grid; its low-rank branch reduces to the parity-only theorem. It does not require affine coefficients. The extra control bound R+2 includes the two compressed old parities and the low-rank encoding, including a possible balanced linear term.

The proof chooses the outside fibre before recomputing ranks and before sorting regular/irregular directions. The positive current mean gives at least eM/(2-e) directions with bias >=e/2. Only the directions in the irregular subset need the successor representation when applying the prior theorem in that SAME current cube. The other directions may remain arbitrary. The recursions T0 -> T1 -> TP are finite and not circular, with every rank threshold selected before the Ramsey cube size.

The universal count D-1 of directions with density >=79/128 follows from coordinate-fibre averaging and the published unconditional asymptotic bound below39/64. It does not assume that ranks persist on that secondary coordinate fibre.

The final limit fixes epsilon before n. The prefix-linear signing provides the lower limiting density1/2 within the class, so the asymptotic value is exactly1/2.

## Stated obstruction for two products

The disjoint-block example in section6 is valid. Each Q_a has a private linear bit, hence the four Q_a are exactly independent uniform bits regardless of the paired-variable values. Every nonzero combination has polar rank at least2r. Each product sign has mean1/2, and the independent ps sign has mean1/2, giving total mean1/8 exactly. This obstructs the particular quarter-grid amplification; it does not assert a C4-free graph counterexample.

No redundant numerical checker was run for this review. The exact identities, branch weights, rank estimates and induction quantifiers were checked directly.
