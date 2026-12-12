# Independent review — localized influence and unate directions

Verdict: **PASS; minor domain clarification resolved.** Reviewed `work/prize-round19/erdos86/PROOF.md`, final reviewed SHA-256 `3eaaf68814a8882083f1f4ccc3e305323ef83a90d9f7ad4606d90f5fa37c9046`. The initial reviewed hash was `0a31719cf96b6265429434a4ecdfa2bc3660ee85f133ca0a8318aea827604b30`. No author files edited. No novelty, unrestricted Erdős86 solution, acceptance or prize claim is endorsed.

## Local inequality and normalization

For a face with parallel-edge pairs a,b and c,d, C4-freeness gives a+b+c+d<=3. Directly |a−b|+|c−d|>=a+b+c+d−2: the right side is nonpositive at counts <=2, and both sides equal one at count three. Own-coordinate invariance makes the first two terms precisely the cross-direction flip probabilities averaged over exterior assignments. Thus Inf_j f_i+Inf_i f_j>=2(p_i+p_j−1)=μ_i+μ_j. Summing unordered pairs in S counts every ordered cross influence once and every μ_i exactly m−1 times. Formula(1) is correct, including the vacuous m=0 and m=1 cases.

For h=2f−1 in {−1,+1}, flip probability is unchanged. Under unateness the half-difference across a coordinate has fixed sign, so its absolute expectation, the influence, equals the absolute singleton Fourier coefficient. There is **no extra factor two**. Cauchy–Schwarz and Parseval give I(h)<=sqrt(k(1−(Eh)^2)).

## Fibres, averaging and endpoints

The draft correctly applies this bound before averaging exterior fibres. Therefore unate orientations may change with both the direction and exterior assignment. Concavity of sqrt(1−u²) on [−1,1] first gives the global per-direction bound, then the bound with the average bias. This does not assume all orientations agree.

For m>=2 and μ_bar>0 it is legitimate to divide by m sqrt(m−1) and square, obtaining m μ_bar²<=1. For μ_bar<=0 the target upper bound is immediate; the draft handles this before squaring. m=1 is separately trivial. Thus p_bar<=1/2+1/(2sqrt(m)), and high directions obey M<=floor(1/(4δ²)). M=0 is vacuous and δ=1/2 gives the correct at-most-one fully present direction.

No condition on low directions or directions outside S is smuggled into the proof. Global unateness is sufficient, but the stated fibre-unateness assumption is weaker and also sufficient.

## Robust statement

The flip-disagreement event is covered by an f_i/g_i disagreement at either endpoint, so Inf_j f_i<=Inf_j g_i+2η_i. Summing m−1 coordinates and applying the elementary unate bound I_S(g_i)<=sqrt(m−1) yields formula(8) with error coefficient **one**, as stated. The comparators need not define a C4-free graph. The requirement that the original f_i are actual own-coordinate-invariant edge indicators remains necessary in formula(1).

## Remaining sections and scope

The sign Fourier influence identity and degree/tail bound in section4 are correctly normalized. **Formula(10) requires n>=2**, since it divides by n−1. The author added this explicit hypothesis at the start of section4; the correction was independently read and the hash above pins that version. n=1 is covered by the separate trivial full-density bound and is not evaluated through (10).

The tournament construction in section5 is valid: one direction's retention conjunction contains the other coordinate, so a whole face cannot survive. The selector test vertices realize all complementary data-label patterns and give VC dimension at least h for n=h+2^h. This is about the full direction family and does not assert many high-density directions. The credit to the earlier influence/curvature criterion is appropriate. The old round8 unate appendix was also read: it contains an influence-plus-F2-degree route and a barrier to automatic approximation, rather than this direct quantitative calculation.

This review checks the proof, not the cited papers' current status or bibliographic originality. No redundant large enumeration was run; the argument is all-dimensional and its finite edge cases were checked algebraically.
