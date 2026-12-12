# Erdős86: a quantitative curvature-influence criterion

Two all-dimension conditional results are proved here. No unrestricted improvement of the reported0.59088405 bound, full solution, or prize claim is made.

For a C4-free graph with square parity constant for each direction pair, the finite density bound is

    p <= 1/2 + 1/(2sqrt(n)).

The proof chooses directions whose individual density exceeds1/2. Every pair of them must have odd square parity, so their fibres satisfy the signed-adjacency identity A²=hI. This removes the Ramsey loss in the earlier constant-curvature note, rather than searching again inside that excluded construction class.

For an arbitrary C4-free graph, let beta be the fraction of coordinate3-faces whose opposite square curvatures are not all equal. For any5<=q<=n, put b_q=1/2+1/(2sqrt(q)) and K_q=binom(q,3)2^(q-3). Then

    p <= b_q+(3/4-b_q)min(1,K_q beta).

Equivalently beta=(3/2)alpha, where alpha is the normalized sum of coordinate influences of the square-curvature functions. Thus alpha_n→0 is a sufficient condition for asymptotic density at most1/2. Choosing q about(1/2)log2(1/alpha) gives the optional explicit logarithmic estimate in the proof.

This condition is **not automatic** at density above1/2. A simple reuse of the earlier prefix/suffix-weight mechanism gives both colors C4-free, p=1/2+1/(2n), and alpha=2(n-3)/(3n)→2/3, the largest possible limit. Its curvatures each have one Walsh coefficient and Fourier entropy zero. Low entropy cannot be substituted for low mean Fourier level.

Files:

* `PROOF-curvature.md`: self-contained proofs, normalization, random-face union bound, Fourier interpretation and exact scope;
* `HIGH-INFLUENCE.md`: explicit all-n counterexample to the tempting regularity/entropy shortcut, with prior-family credit;
* `verify.py`: bounded standard-library exact regression checks;
* `checks.json`: saved results;
* `JOURNAL.md`: baseline, tried hypotheses and stopping boundary.

Run `python verify.py`. It checks all4096 Q3 edge patterns, the2902 C4-free patterns and730 constant-curvature patterns,4164 exact signed-matrix identities,3516 random-face sampling identities on36 small C4-free examples, and the explicit high-influence formulas for n=3..10. Runtime approximately0.23s, one logical CPU at BelowNormal on Windows. These are regression checks; the written arguments, not enumeration, prove the all-n results.

## Provenance

The earlier Ramsey proof is `../../constant-curvature.md`, produced in the integrating branch and reviewed in an earlier campaign. The present density-selector improvement and low-influence reduction were developed in this round and reviewed conceptually by that branch before this note was finalized. The counterexample deliberately reuses the prefix/suffix mechanism; it is not advertised as a new candidate construction.

Primary literature consulted:

* [Zhou et al., arXiv2611.27284v2](https://arxiv.org/html/2611.27284v2): current reported general upper bound and coordinate-face flag method. Its full certificate was not replayed in this branch.
* [Lujia Wang, arXiv2611.14906v1](https://arxiv.org/html/2611.14906v1): fully frustrated signings, signed adjacency and the larger class of two-colorings without monochromatic squares; its introduction attributes the classical bound to Bialostocki1983. Our slowly varying curvature criterion is not asserted to be a theorem of that paper.
* [Balogh, Hu, Lidický and Liu, arXiv1201.0209](https://arxiv.org/abs/1201.0209): earlier coordinate-face flag-algebra bounds, consulted for methodological context.

No literature search establishing novelty or priority is claimed. No message, issue or publication was sent externally by this branch.

The remaining gap is precise: unrestricted extremizers may have mean curvature influence of order n, and the explicit example shows that neither being above half density nor having zero curvature Fourier entropy eliminates that possibility. A new argument controlling extremizers or the high-influence case is still required.
