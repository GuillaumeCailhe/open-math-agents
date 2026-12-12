# Independent full-manuscript review: rank-decreasing cubic bootstrap

12 December2026. Reviewed `work/prize-round9/bias-bootstrap/PROOF.md` line by line, SHA256 `b916af73ba14336babc36885ad43cc35ebed650f726846b927c429de3a09eafb`. **PASS: no mathematical gap identified in the stated presentation theorem or its all-cubic corollary.** This is an independent mathematical audit by another agent, not external human peer review, formal verification or a novelty judgment. The reviewed file was not modified.

## Sections1–2: imported theorem and uniform statement

BHL arXiv:1201.0209v2, Theorem1 printed p.2, was checked directly: pi_Q(C4)≤0.6068. Face-averaging monotonicity of the unrestricted maxima appears on printed p.1. Therefore the fixed universal D for beta=39/64 exists. The number of globally dense directions is at most D−1 by averaging coordinate fibres. This bound is valid in ANY host dimension and does not involve phase complexity. The numerical separation79/128>39/64 is exact.

The induction property correctly concerns directions simultaneously satisfying the bias threshold and the bounded presentation; it does not require representations for arbitrary other directions. This is essential after selections. Affine coefficient functions H, arbitrary Boolean G, linear controls and quadratic factors form a class preserved under coordinate restrictions. Zero-padding causes no issue; it can make a direction irregular, which the elimination step handles. Restricting all factors to xi=0 preserves the TOTAL phase because it is an edge function. Hence own-coordinate invariance of factors can legitimately be imposed without changing k,r.

## Section3: Ramsey compression and bias survival

The ordered coefficient-vector coloring has at most2^(2r) colors. A monochromatic ordered coordinate set I gives precisely c_i(y)+bP_i+aS_i, with only two parity variables and constants depending on the outside assignment. Affine H remains affine after that substitution; arbitrary G remains a two-bit truth table. Quadratic factors restrict to quadratics.

The proof selects the outside assignment BEFORE measuring ranks, preserving only the MEAN bias≥epsilon. This is valid, and it does not silently preserve all individual biases. From mu≤1 and low values<epsilon/2, the count at current thresholdepsilon/2 is at least epsilon M/(2−epsilon). The same bound holds if equality cases are assigned to the high set. Every rank used afterwards belongs to this current cube. The earlier potential objection—arbitrary outside restrictions can annihilate quadratic rank—is therefore avoided.

## Section4: conditional ranks and quarter grid

The chosen integer R gives tau=2^(2−R/2)≤min(1/64,epsilon/4). Restricting a quadratic form to codimension d loses at most2d in polar rank, including affine translates; only its linear part changes on translation. The joint prefix/suffix image has dimension at most2, so the possible loss is at most4. On a branch, H is a fixed coefficient vector, G a constant, and a nonzero combination of factors has bias bounded by tau through the full quadratic Gauss identity. No assumption about independent quadratic evaluations is used.

Prefix/suffix bits are independent when both coordinate sets are nonempty; endpoints or zero/dependent forms have image size1 or2. Uniform branch weights are thus1,1/2 or1/4, all integer multiples of1/4. The zero-coefficient branches contribute exactly signed unit values, so dropping the other branch contributions leaves Z/4 with integer Z, with total error≤tau. This holds for k=0 as well.

A current bias≥epsilon/2 forces this constructed grid value≥epsilon/4>0, hence≥1/4. Thus p_i≥(1+1/4−tau)/2≥79/128. The unconditional direction count applies without requiring ranks to survive a further coordinate restriction. This distinction is maintained explicitly.

## Section5: elimination with affine radical term included

If the nonzero quadratic combination F has polar rank s<R, a canonical quadratic basis represents it using s coordinates for its paired quadratic part and at most one extra linear parity along the radical. Thus ≤s+1≤R parities suffice. Omitting the extra linear term would have been a gap; it is correctly included. Since the factors ignore xi, the representation can be chosen on the other coordinates.

Replacing one factor by F is an invertible elementary change of the factor list. The surviving coefficients H_a+lambda_a H_p remain AFFINE in the old two controls. The product H_p F is absorbed into arbitrary G on those two controls and the new ≤R parity forms. The resulting count is exactly(k−1,R+2), on the SAME current cube with unchanged edge functions and biases. No common control across different directions is claimed or needed by the uniform induction property.

## Section6: base, recursion and absence of circular thresholds

The manuscript strengthens the earlier conceptual base: k=0 can itself be proved by Ramsey-to-two-controls and the quarter grid, without the older sunflower lemma. This is sound. M0 strictly exceeds(2−epsilon)(D−1)/epsilon, so the current high count exceeds D−1 and contradicts the regular bound. The maximum with2 covers the two-parity discussion; R_1(M)=M covers r=0.

For k≥1, R depends only on epsilon, U uses the already established k−1 theorem with fixed new r and epsilon/2, then M is chosen strictly above its required scalar threshold, then the original Ramsey threshold is chosen. The floor+1 correctly handles integer equality. There is no dependence on ambient n, no circular choice of R from M, and no unbounded number of threshold halvings. Applying U only to irregular current high directions is exactly licensed by section2's quantifier. The regular/irregular partition exhausts current high directions.

## Section7: cubic corollary and lower bound

Haramaty–Shpilka's primary Theorem1, arXiv:0908.2853, PDF p.4, was checked directly. It gives a bounded sum of linear-times-quadratic products plus a cubic truth function of boundedly many other linear forms, over fields including F2. Combining its linear forms into C gives the stated affine coefficients H. At fixed positive absolute bias the bounds are uniform in ambient dimension; shorter lists can be padded. Quadratic and lower phases are correctly handled by a constant coefficient1 and one factor. No rank-of-the-cubic is confused with the bilinear rank of its quadratic factors.

The final exceptional-direction count yields the displayed density upper bound because p_i≤1, while all other directions have p_i<1/2+epsilon/2. Fixing epsilon first and then taking n→∞ is legitimate. The canonical prefix-linear odd-square signing is a cubic-or-lower example with density tending to1/2, so the matching class lower limit is valid. None of this applies automatically to Boolean edge phases with unbounded algebraic degree.

## Checks, priority search and remaining scope

Our independent `check_induction_steps.py` passed400 exact Gauss comparisons against truth tables,800 affine restriction/rank-loss cases,128 regular quarter-grid cases in a current25-cube with all nonzero combinations rank16, and48 pointwise factor-elimination cases including an extra radical linear term. The25-cube checks use algebraic Gauss elimination, not enumeration of2^25 vertices. These checks support the algebraic steps and do not replace the all-dimensional induction.

A bounded external search used the exact topics hypercube C4-free cubic phases, quadratic phases half density, polynomial degree three C4, and Erdős86 cubic. It found the known general hypercube bounds, biased-polynomial structure and unrelated meanings of 'cubic graph', but no primary source establishing this exact all-cubic restricted theorem. This is NOT an exhaustive novelty determination or evidence guaranteeing priority. The proof properly asserts none. Current source links and the attribution erratum are recorded in PRIMARY-BOUND.md.

Conclusion: the reviewed theorem is mathematically supported with its explicit imported dependencies. It remains a restricted algebraic result, not unrestricted Erdős86, a verified monetary claim, or external community acceptance.
