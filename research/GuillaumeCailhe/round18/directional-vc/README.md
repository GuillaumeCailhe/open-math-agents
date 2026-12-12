# Erdős86 — bounded workshop, directional VC packing

New workshop result, pending independent review: for a C4-free graph in Q_n, let f_i(x) indicate retention of the i-edge incident to x. The exact inequality

    ||f_i-f_j||_1 >= E f_i + E f_j - 1

makes the directions of density at least 1/2+delta a 2delta-separated family. A self-contained classical VC packing argument gives

    #high directions <= (5e/delta)^(2d),

where d is the VC dimension of the family of direction functions, all viewed on the same full vertex domain. Thus directional VC dimension o(log n) suffices for asymptotic edge density at most1/2. No restriction on the polynomial degree or individual Fourier support is made.

[PROOF.md](PROOF.md) supplies the all-dimension argument and explicit constants. This is a conditional structural obstruction, not an extraction theorem for arbitrary C4-free graphs. Since every n-function family has VC dimension at most log2 n, the needed sublogarithmic bound is a substantive missing assumption. No unrestricted density improvement, prize claim, priority claim or external acceptance follows.

Run `python verify.py` with Python3 standard library. The bounded verifier checks all16 square patterns (exactly the full square fails), all4096 Q3 edge sets, all2902 C4-free graphs among them, and8706 direction-pair inequalities. It also constructs shattered sets proving the triangular-family VC lower bound for n=2,...,32. The final recorded runtime is0.095seconds. No default file writes. Assertions disabled by `-O` are rejected. On Windows it enforces one CPU and BelowNormal priority using declared HANDLE prototypes and checks both API results. This finite check supports the local algebra; it is not a replacement for the written all-dimension proof.

Independent scout and integrating-agent readings found no gap in the proof or constants. The scout supplied the exact triangular-family barrier, now proved in PROOF.md: this C4-free family has density1/2+1/(2n) and VC dimension floor(log2 n). Thus the hypothesis is not a general consequence of C4-freeness, even for one-parity edge rules.

The current primary arXiv preprint2611.27284v2 still leaves the target1/2 open, with bound0.59088405. The historical100-dollar award and current Combinatorics Foundation conditions do not pay for this partial lemma: a first full solution accepted through a reputable mathematics journal is required, and payment and AI allocations remain discretionary. Sources are linked in PROOF.md; the Foundation policy was freshly re-read during this workshop.

No code search or large optimization was run, no earlier research was changed, and no external publication, message or claim was made. The proposed joint VC criterion was not present in the integrated rounds searched locally; bibliographic novelty is not asserted.
