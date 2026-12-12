# Primary bound strictly below5/8, and attribution correction

Checked 12 December 2026 directly in the original paper PDF:

József Balogh, Ping Hu, Bernard Lidický, Hong Liu, *Upper bounds on the size of4- and6-cycle-free subgraphs of the hypercube*, arXiv:1201.0209v2 (9 May2012), **Theorem1, printed page2**:

`pi_Q(C4)≤0.6068`.

[Primary PDF](https://arxiv.org/pdf/1201.0209), [primary arXiv record](https://arxiv.org/abs/1201.0209). The author list is on page1. The existence of the limit and monotonicity of a_n=ex(Q_n,C4)/(n2^(n−1)) are stated on printed page1, following directly from coordinate-face averaging.

Consequently, since 39/64=0.609375>0.6068, there exists a finite D such that every C4-free graph in Q_s, for every s≥D, has density≤39/64. This is uniform in the graph and does not require an explicit numerical D. It follows from the definition of the limit; monotonicity also allows one fixed witness dimension once below39/64. No stronger recent theorem is necessary for this consequence.

Direction version: if S is a direction set of size s≥D and each global directional density is at least79/128, average the densities of all S-coordinate fibres. The mean is at least79/128>39/64, while each individual fibre is C4-free and has density≤39/64, a contradiction. Thus fewer thanD directions can have those GLOBAL densities, independent of representation or rank. It is not legitimate to replace these global directional hypotheses by low-dimensional conditional branch values without an averaging step.

## Erratum affecting an earlier attribution only

The round8/bias-combinatorics/RESEARCH.md line attributing arXiv:1201.0209 to Baber is incorrect. That identifier belongs to Balogh–Hu–Lidický–Liu, named above. The statement0.6068 is their Theorem1; the paper records independent work of Baber separately. This note corrects the attribution without changing the frozen round8 file. No proof in round8 uses a result unique to Baber, and its gated-quadratic theorem does not rely on an unconditional hypercube bound at all.
