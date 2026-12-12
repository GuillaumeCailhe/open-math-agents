# A quartic product theorem and the next grid obstruction

For C4-free hypercube graphs with edge exponents

    q_i=U_iV_i+A_i,

where all three factors are arbitrary quadratics over F2, the asymptotic extremal edge density is exactly1/2. Quadratic ranks, supports and coefficients may vary with dimension. The proof also bounds uniformly the number of directions with any fixed positive sign bias; only those directions need the displayed representation.

The self-contained argument in [PROOF.md](PROOF.md) uses finite Ramsey, quadratic Gauss facts and the published unrestricted C4-free density bound below5/8. It does not use Haramaty--Shpilka to prove this particular theorem. The latter's quartic structure theorem is cited only to identify the larger unresolved class.

The key normal form comes from a four-term Walsh identity. A positively biased UV+A has a quadratically shifted offset S=A+uU+vV with nonzero absolute bias, hence bounded parity dimension. Completing the product yields(U+v)(V+u)+S+uv. Ramsey then compresses those offset controls to two ordered parity bits. Regular pairs of quadratics have branch means near plus or minus1/2; their average lies near the quarter-grid, allowing the same density-gap bootstrap. Irregular pairs reduce to one quadratic with an arbitrary bounded-control coefficient, treated in a separate exact lemma.

This does not settle all quartics. A function with TWO products, Q1Q2+Q3Q4+ps, can have exact sign bias1/8 while all nonzero combinations of its four quadratics have arbitrarily high rank. The construction uses private linear bits to make those factors exactly independent. It is a function-level obstruction to the same quarter-grid amplification, not a C4-free graph counterexample.

The proof was independently read by the scout, whose report is in the sibling quartic-audit directory. No priority, external human acceptance, unrestricted Erdos86 solution or prize entitlement is asserted.

## Exact reproduction

Run `python verify.py`; Python standard library and the same-folder quadratic_algebra.py only. Default execution writes no files. Windows runs use one CPU and BelowNormal priority. [checks.json](checks.json) records PASS in0.490seconds and both source hashes.

The helper was copied function-by-function from the independently checked cycle9 exact quadratic-bias engine; its provenance is in its header. No imports depend on previous work directories. Checks include5296 triples and1747 positive normal forms (269 chosen offsets with NEGATIVE mean),10784 completion identities,144 regular product grids in24 variables,2304 arbitrary-coefficient cases including1152 nonaffine ones, and30720 low-rank product identities. The two-product obstruction is verified algebraically up to134 variables and rank32 without enumerating the full cube.

The finite checks support the algebra and edge cases. The all-dimension theorem rests on the written argument and its named external input. Best/latest is the proved single-product theorem plus the explicit two-product grid obstruction. No publication or earlier-file modification was made here.

[REVIEW-affine-cubic.md](REVIEW-affine-cubic.md) is a separate independent review of the sibling bounded-cubic-factor theorem, with no duplicate run or author-file edit.
