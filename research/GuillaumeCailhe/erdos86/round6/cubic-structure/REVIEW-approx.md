# Independent review: approximate parity sunflowers

Reviewed `../approximate-parities/PROOF.md`, before its bounded checker was available. This is a mathematical review of that note, not an independent execution of its future checker. The proof file was not modified.

Verdict: the robust inequality, entropy compression, and mean-entropy asymptotic corollary are valid with the measurable rounding convention below. No unrestricted hypothesis is inferred.

## Robust estimate

Conditional on the common linear core, the approximate parallel-pair events are measurable in separate parity petals. Their independence is justified exactly as in the earlier theorem. The original indicators do not need that independence.

A full approximate square needs at least one of four edge errors, so E(a_i a_j)<=2eta_i+2eta_j. Summing ordered cross terms gives

    (E S)^2 <= E S^2 <= E S+4(m-1)sum_i eta_i
                         <= E S+4m(m-1)eta.

The nonnegative quadratic root is at most1+2sqrt(m(m-1)eta). Since sum_i E g_i <=(m+E S)/2, the approximate mean is at most1/2+1/(2m)+sqrt((m-1)eta/m), which implies the stated relaxed bound1/2+1/(2m)+sqrt(eta). Changing back to original indicators costs at mosteta. The threshold contradiction uses a strict inequality and is correct.

## Entropy and rounding

For C>0, discarding frequencies of squared weight below2^{-C/tau} loses at mosttau mass by the entropy sum. At most2^{C/tau} frequencies survive. Their linear span has dimension at most that count, and conditional expectation onto it can only retain more squared mass. The projection error is1-E h_V^2.

Choose a fixed rounding rule, for example sign(0)=+1. Then the rounded value depends only on V, and

    Pr(h != sign(h_V))=E(1-|h_V|)/2
                     <=(1-E h_V^2)/2 <=tau/2.

The words 'ties arbitrarily' should explicitly mean a V-measurable choice, or simply the fixed rule above. Arbitrary choices using information outside V would not justify the displayed equality or the claimed parity representation. This is a convention to state clearly, not an obstacle to the construction. For C=0 there is a single nonzero Walsh weight1; the same approximation conclusion is immediate.

## Growing parameters and quantifiers

If p>1/2+epsilon and q is the fraction of directions with p_i>1/2+epsilon/2, then

    p <= q+(1-q)(1/2+epsilon/2),

so q>epsilon/(1-epsilon). With K_n=max(1,2C_n/epsilon), Markov discards at mostepsilon*n/2 directions. At leastepsilon*n/2 high-density low-entropy directions remain, including the zero-mean-entropy case.

Fix m and eta depending only on epsilon so1/(2m)+sqrt(eta)+eta<epsilon/2. If C_n=o(log log n), then K_n=o(log log n), and r_n<=ceil(2^{K_n/(2eta)})=(log n)^{o(1)}. The exact recurrence satisfies

    F(r,m)<=2^{r(m-1)}F(r-1,m)

because F(r-1,m)>=m-1. Iteration gives the stated F(r,m)<=m2^{(m-1)r(r+1)/2}. For fixed m,

    log F(r_n,m)=O_m(r_n^2+1)=(log n)^{o(1)}=o(log n).

Thus F(r_n,m)=n^{o(1)}<epsilon*n/2 eventually. There is no illicit substitution of a growing rank into a fixed-r asymptotic theorem: the proof uses the finite sunflower bound directly. The limit order and constants are valid.

## Minor example convention and scope

For h_k=1-2AND_k, the displayed Walsh weights and entropy formula are correct. State k>=2 when saying every frequency is nonzero: at k=1 the constant coefficient vanishes. The asymptotic example is unaffected. Its algebraic-degree statement concerns the Boolean exponent AND_k, equivalently the {0,1} encoding of h_k.

The entropy assumption concerns edge signs, not square curvatures. Bounded mean entropy implies the stated little-o condition, while small curvature entropy supplies no such implication. The note preserves this distinction and does not claim the entropy hypothesis for arbitrary extremizers.
