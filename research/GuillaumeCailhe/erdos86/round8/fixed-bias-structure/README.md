# Fixed-bias cubic structure: local certificates, global gap

This campaign proves an exact certificate useful on the control fibres of cubic edge phases. It does not prove the requested global fixed-bias extraction or solve Erdos86.

The main theorem: if k Boolean quadratics have no common zero, their affine domain has a partition into at most2^{k²} affine parts of codimension at most k², on each of which a nonempty XOR of the original quadratics is constantly1. The proof repeatedly finds a low-rank combination from the zero-atom formula and quadratic Gauss bounds. At dimension d of the remaining polynomial span, at most2d-1 affine parity queries are needed; summing gives k².

For a pair of cubic edge directions whose phases have individual quadratic-control spaces of dimension at most r, fix those controls. The four translated edge exponents are quadratic and have no common zero by C4-freeness. Hence they admit the preceding certificate with additional codimension at most16, for a total at most2r+16. At fixed positive bias, Haramaty--Shpilka supplies a dimension bound r depending only on that bias. This statement is uniform in ambient dimension and uses no independence of nonlinear evaluations.

A second exact lemma gives sharp local alignment: if two quadratics have disjoint zero sets and both polar ranks are at least6, they are complementary, A+B=1. Rank4 does not suffice. An explicit rank4 pair yields actual cubic C4-free graphs with two directional sign biases exactly3/8. Padding gives an infinite family, but only two retained directions; it is a sharp local counterexample, not a counterexample to global fixed-bias extraction.

The primary regularization source Khodabandeh--Shinkar arxiv2605.00995, Theorem5.2, was read. Its refined sunflower factors have strong regularity, but edge-coordinate invariance and closure under the relevant translations do not automatically follow. Coordinate projection preserves high ranks of combinations with nonzero origins up to a controlled loss, yet splits shared cores into factors with low-rank differences. An explicit algebraic example verifies that obstacle. Full statements, proofs and precise remaining gaps are in [PROOF.md](PROOF.md).

The new local certificates are pair-dependent. No mechanism has been proved to align them into o(n) compatible classes or o(n) total evaluation patterns. No universal cubic theorem, unrestricted bound improvement, priority claim or prize entitlement is made.

## Reproduction

Run `python verify.py`; Python standard library only, no sibling imports or default writes. Windows runs explicitly use one processor and BelowNormal priority. [checks.json](checks.json) records PASS in0.201seconds and the source SHA256.

Checks: all16384 ordered quadratic pairs on three variables;1200 sampled three-/four-equation systems on four variables;1926 empty systems with9751 affine certificate leaves; sharp rank4 graphs on n6,7,8 with2704 square faces; complementary ranks6,8,10; and the projected-core rank obstruction. The all-dimension result is established by the written proof, not extrapolation from finite checks.

Best/latest: bounded affine certificates for missing quadratic atoms, the controlled-cubic pair application, and the sharp two-factor lemma. Work is frozen for independent review. No external publication or earlier-file modification was performed.
