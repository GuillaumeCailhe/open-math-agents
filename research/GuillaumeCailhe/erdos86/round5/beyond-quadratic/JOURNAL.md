# Bounded campaign journal

## Baseline and objective

Baseline: the parity-sunflower theorem excludes asymptotic density above1/2 for C4-free graphs with bounded parity dimension; quadratic Gauss sums extend this to all quadratic Boolean edge phases. Root requested testing degree3 or every fixed degree, isolated in this directory, with characteristic-two sources and explicit checks of nonlinear independence.

## Attempt1: replace linear parity rank by polynomial functional rank

Primary sources consulted: Kaufman--Lovett, ECCC2008/072, Definition2 and Theorem4; Haramaty--Shpilka, arxiv0908.2853, Theorem1; Carlet, author-hosted Boolean Functions book, Section5.2.1. Their relevant bias statements apply in characteristic two. The low-characteristic inverse-Gowers caveat does not invalidate those particular statements, but polynomial functional rank is not linear parity dimension.

Counterexample derived: P_r=z sum_tu_tv_t has bias at least1/2 and one linear-times-quadratic product, but no additive period. Its minimal parity dimension is2r+1. Taking translation closure produces dimension4r+4, still unbounded. This refutes the direct low-parity-rank reduction, without claiming a counterexample graph.

## Attempt2: apply sunflowers in polynomial coefficient spaces

Counterexample: xy,xz are linearly independent coefficient polynomials but dependent evaluation variables, even after conditioning on an independent nonlinear core. More decisively, the explicit Q3 graph obtained by deleting q_x=(1+y)(1+z),q_y=xz,q_z=(1+x)y has9edges and one deleted edge per face. Its three polynomial lines are jointly direct yet sum_i p_i=9/4 exceeds the supposed sunflower bound2. Translation stability also fails for these factors. Therefore that substitution is invalid.

## Attempt3: controlled perturbation of quadratic signs

Successful lemma: h=(-1)^Q g with g depending on s parities and bias delta>0 has Walsh-support span of dimension at most2s+2log_2(1/delta). Nonzero bias forces the quadratic's affine Walsh support to intersect the parity space, while Cauchy--Schwarz bounds its rank. This supplies an exact extension of the previous theorem to quadratic phases plus arbitrary fixed-parity-complexity perturbations. Root independently checked the Fourier derivation and the counterexamples before integration.

## Validation and frozen result

The standalone verifier passed18684 perturbation cases,8552 biased cases,178 gauge derivatives, cubic obstruction instances r1..4, and six exact face checks. Observed runtime0.440seconds; single CPU and BelowNormal priority; no large search. Source digest and outputs are stored in checks.json.

Best=latest: the successful intermediate theorem, finite bound, gauge corollary, and rigorous barriers above. No complete cubic/fixed-degree extension. Further progress would need a new theorem furnishing joint translation-compatible conditional factorization across many edge directions; existing bias structure alone is insufficient. Campaign stops here under the bounded task, with no external publication and no modifications to earlier directories.
