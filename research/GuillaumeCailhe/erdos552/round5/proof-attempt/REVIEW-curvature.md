# Independent counter-review: curvature and high influence

12 December 2026. Read-only review of entropy-proof/PROOF-curvature.md and HIGH-INFLUENCE.md. **PASS: no mathematical gap found in Theorems 1–2, the normalization, or the explicit family.** This is a written proof audit, not a new numerical test and not a claim that Erdős86 is solved. No reviewed source was modified.

## Theorem 1: high directional density selector

For a pair with c_ij=+1, square parity gives 0,2 or4 positive edges; C4-freeness removes4. Averaging the four edges gives 2p_i+2p_j≤2, so two globally high directions cannot have c_ij=+1. The selector S is global, but this causes no conditioning error: curvature is constant in the entire cube, so every S-fibre has all pairwise square curvatures −1, regardless of its individual directional densities.

On an h-fibre, A is symmetric. Every off-diagonal entry of A² is either zero for lack of a length-two walk, or the sum of exactly two products whose signs are opposite. Its diagonal is h. Thus A²=hI and its operator norm is sqrt(h). With v the all-ones vector, v^TAv≤||v||²sqrt(h)=2^h sqrt(h). Since v^TAv=4E−h2^h, the retained-edge count is bounded as stated. Averaging fibres returns exactly the sum of the ORIGINAL p_i over i∈S, and the remaining directions each contribute at most1/2. Cases h=0 and h=1 are handled correctly. No Ramsey-homogeneous set or implicit gauge restriction is needed.

## alpha=2beta/3

For each coordinate triple, multiply its three opposite-face ratios. This is the product of all six square curvatures, equal to +1 because every cube edge occurs twice. The number of unequal opposite pairs is therefore even and at most3: exactly0 or2. Conditional on a uniformly chosen coordinate3-face, its three tested pairs average to 0 on an unbent face and 2/3 on a bent face. Sampling (i,j), then k outside that pair and a uniform base point weights each3-face equally and each of its three pairs equally; ignored i,j coordinates and repeated k bases contribute identical factors. Hence the exact stated normalization follows, for n≥3. There is no independence assumption.

## q-face sampling and union bound

Every ambient edge has the same inclusion multiplicity in a uniform q-face, so average density is preserved. A q-face contains exactly binom(q,3)2^(q−3) coordinate3-faces; symmetry gives the stated expected bent count. Markov/union bound controls bad-face probability even with arbitrary dependence. If no3-face is bent, then for every ij-pair each allowed single-coordinate change of base point preserves c_ij; connectivity of the remaining(q−2)-cube proves constancy on that face. Theorem1 applies to that face, whose subgraph inherits C4-freeness.

The replacement of actual bad probability by eta has the right inequality direction because 3/4−b_q≥0 for q≥4. q=3 is separately reduced to the direct3/4 bound; q=4 has coefficient zero. The stated theorem q≥5 avoids a sign issue. Fixing q before the n→∞ limit correctly proves the low-influence corollary. The explicit finite-q bound is the precise assertion behind the rate discussion; its q≤n scope is explicitly stated.

## Explicit high-influence family

Each s_i is independent of its own coordinate. For i<j, the j-flip reverses s_i, so both colors occur on every square, including j=n. The unused x_n bit balances each i<n direction, while s_n=+1 yields density1/2+1/(2n).

For i<j<n, the mod2 exponent of the curvature is the sum of derivative_j f_i=1 and derivative_i f_j=Σ_(l<j,l≠i)x_l. Thus its influence is exactly j−2. For j=n, the curvature is constant−1. Summing (j−1)(j−2) gives the numerator in the note and alpha=2(n−3)/(3n).

Independent direct combinatorial check of beta: a triple a<b<c<n has exactly its ac and bc opposite pairs unequal, whereas every triple containing n has all three opposite pairs equal. Thus beta=binom(n−1,3)/binom(n,3)=(n−3)/n directly, consistent with alpha=2beta/3. Every curvature is a single Walsh character, so normalized Fourier entropy is zero despite large influence. This verifies the advertised entropy obstruction without relying only on the normalization identity.

## Limits preserved

The excess density is 1/(2n), tending to zero. This family disproves the asserted implication from merely positive finite-n excess to low influence, but does NOT disprove a claim requiring a fixed positive asymptotic excess or one restricted to unrestricted global extremizers. The notes explicitly retain this distinction. Gauges preserve alpha but need not preserve C4-freeness; the final gauge-orbit sentence only uses invariance of alpha and remains true even when restricting to gauges that keep C4-freeness. No conclusion about existence of globally dense extremizers is being smuggled in.

The conditional result is valid; the missing step remains an independent hypothesis on curvature of unrestricted extremizers. No contradiction with the known high-influence family occurs.
