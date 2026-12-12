# Cycle8 research journal

## Objective and baseline

The unresolved target is simultaneous extraction for cubic C4-free edge phases with a FIXED positive bias threshold. The cycle7 graphical obstruction has vanishing biases in almost all directions and therefore cannot refute that target. This campaign did not reuse it as such a counterexample.

## Approach1: individual linear controls and Ramsey patterns

Haramaty--Shpilka gives bounded individual linear controls for each fixed-bias cubic, not a bounded common union. A sunflower of control spaces does not constrain how the arbitrary quadratic factors depend on the other petals. Finite coloring of cross-evaluation patterns can select uniform patterns, but those can still have dense interactions; no o(n) coloring follows. This approach produced no valid global extraction. No polynomial-factor independence was assumed.

## Approach2: the new pairwise regularization source

Read Khodabandeh--Shinkar, arxiv2605.00995v1, Section5 Theorem5.2 and the factor/refinement definitions. This is genuine regularization, unlike a coefficient-space independence heuristic. However functional refinements can introduce factors depending on an edge's own coordinate. Projection to that coordinate's zero slice restores a representation of the invariant edge function and changes a two-factor quadratic combination by at most four linear-functional-rank units. Shared cores can cancel in the original combination, producing new low-rank projection differences; thus full union regularity is not preserved automatically. The example C=Q_r+sa+tb has projected ranks2r+2 but difference rank4 for arbitrarily large r.

## Approach3: exact local quadratic alignment

For two quadratics with no common zero, the atom identity forces the sum of their three sign biases to equal-1. Polar ranks at least6 imply the third bias below-1/2, forcing the XOR to be constantly1. A rank4 counterexample shows sharpness. It produces real cubic C4-free graphs with two biases3/8, but cannot refute an extraction on many fixed-bias directions. This limitation is explicit.

## Approach4: bounded affine certificates for all local quartets

Generalized the atom argument to k quadratics. Unless an odd constant relation already certifies the missing zero, a nonconstant combination has polar rank at most2d-2, where d is the current span dimension modulo constants. It depends on at most2d-1 affine forms. Fix those values; either obtain an odd relation or decrease d. Total codimension is at mostk² and the partition has at most2^{k²} leaves. For four translated cubic edge phases on fixed individual-control cells, this yields16 additional codimension, with no independence assumption. Before refinement, the low-rank witness lifts to ambient rank at most6+4r.

## Validation and outcome

Standalone exact verifier PASS in0.2006363seconds, CPU1 BelowNormal. It examined all16384 ordered quadratic pairs in n3 and1200 sampled systems in n4. The1926 empty systems gave9751 checked affine leaves. The sharp local graph family passed2704 square checks on n6,7,8; ranks6,8,10 complementary examples and the projected-core rank formulas passed. Source digest and outputs are in checks.json.

Best=latest: the all-dimension local affine certificate theorem, its fixed-bias controlled-cubic pair application, and the sharp two-factor alignment lemma. The global challenge remains aligning the pair/cell-dependent affine witnesses. No complete fixed-bias extraction, no global counterexample, no unrestricted improvement, no publication, and no writes outside the assigned directory. Stop at this bounded result for root review.
