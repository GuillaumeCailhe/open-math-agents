# Independent counter-review: common linear controls

Reviewed `../cubic-structure/PROOF.md` after the affine spectral obstruction. No author source was edited and no new computation was run. I found no mathematical gap in the stated restricted-class theorem or its strict-inclusion example. This is a proof review, not a formal verification or a priority claim.

## Retractions and compatibility

The retraction lemma is valid, including the deficient-rank pullback. For nonzero lambda_i, choose a_0 in U with (a_0)_i=1. On any U_i-fibre B, the map R_i(x)=x+(a_0.x+c)e_i preserves every equation defining B and lands in A=B intersect {a_0.x=c}. It fixes A pointwise, so it is onto A. The restriction of q to B equals the affine pullback of q|A because q is invariant under the i-edge flip. There is no unproved independence claim here. The zero-functional case correctly requires no retraction.

For a direction class I_lambda, every a in ker(lambda) has a_i=0 at every i in that class. Consequently each coordinate subcube with free directions I_lambda lies in one ker(lambda)-fibre. Each required q_i is therefore C_t on this whole subcube, by restriction of the retracted representation. The coordinate subcube preserves the original edges and C4-freeness; no unjustified linear change of cube coordinates occurs. Averaging its directional densities over the fixed outside bits recovers the ambient p_i exactly.

## Input bound and quantifiers

The quoted C_t input has the correct parity-dimension bound. Write the quadratic phase's affine Fourier support as a+K-perp, with dim(K-perp)=R, and let W be the span of the at most t individual parities. Nonzero bias of the product forces (a+K-perp) intersect W to be nonempty. Hence the product's support lies in W+K-perp, despite the possible affine offset, and its span dimension is at most t+R. Cauchy--Schwarz bounds its bias delta by 2^((t-R)/2), giving dimension at most 2t+2 log_2(1/delta). Thus r_t(m)=2t+ceil(log_2(m^2)) is a safe integer bound for the selected strict high-bias directions. This step does not assert independence of quadratic evaluation variables.

There are at most 2^s nonempty direction classes, so summing the additive C_t(m)/2 error once per class proves the displayed quantitative bound. For the asymptotic corollary, t and m are fixed while n tends to infinity; the term 2^(s_n) C_t(m)/(2n) vanishes under exactly the stated hypothesis. One may then let m tend to infinity. The controls, fibre representations, and graph may all vary with n without affecting this argument. Growing t is not covered by that corollary.

## Strict larger family

For r>=1, P_r=z Q_r(w), Q_r=sum u_a v_a, is quadratic on the two z-fibres. If P_r=Q+G(M_1,...,M_t), any vector annihilating all M_j has derivative of degree at most one. The displayed derivative formula is correct. If its z-component c is one, the quadratic term Q_r(w) cannot be canceled by the remaining terms; if c=0 and the w-component is nonzero, nondegeneracy of Q_r gives the nonzero quadratic term z B_Q(w,b'). Thus only the zero vector annihilates the M_j, forcing their span to have dimension 2r+1 and t>=2r+1. Adding an unused edge coordinate does not weaken the conclusion: fix that coordinate to recover the original representation. Deleting every other direction yields the claimed sparse C4-free graph example. It is correctly not advertised as a dense construction.

## Sources and scope

The primary [Haramaty--Shpilka paper](https://arxiv.org/pdf/0908.2853), Theorem 1 on printed page 3, does give the stated biased-cubic decomposition using boundedly many linear controls and quadratic factors; the abstract explicitly includes arbitrary prime fields. Its role in this note is contextual. The theorem proved here does not rely on deriving a common control space from that result. The Kaufman--Lovett download could not be fetched in this review, so that contextual citation was not independently inspected; it is not used in the common-control proof.

The remaining gap for arbitrary cubic edge phases is explicitly retained: separate bounded control spaces need not align into one common space with 2^s=o(n). The note does not prove that alignment, does not extend to arbitrary vertex gauges, and does not solve the unrestricted cube problem. The linear-norm counterexample in this workshop is compatible with the present result: this proof uses C4-freeness on compatible coordinate subcubes rather than an unconditional operator-norm bound.
