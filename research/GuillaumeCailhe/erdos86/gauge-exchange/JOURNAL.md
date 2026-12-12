# Bounded exchange test

1. Success criterion fixed by parent: establish the exact symmetric-exchange axiom for admissible gauges or find a finite counterexample; do not mistake a positive-D maximizer for such a counterexample.
2. `python test_exchange.py`:first Q3 orbit already fails. Empty initial graph; X={1,2,3},Y={4},e=4. All four permitted f lead to an explicit full square. Search stopped immediately, after1427 triples; no Q4 sampling.
3. Checked the separately named lopsided/ample possibility rather than inferring it from delta-matroid failure. T={1,3,5} is shattered but not strongly shattered, with a direct square argument valid for all outside assignments.
4. `python verify_small_certificate.py`:independent direct-graph verification, eight positive shattering witnesses and16 negative outside completions. No numerical arithmetic or external solver.

No source outside this folder modified. No publication/contact. Computation tiny and bounded. The two requested mechanisms are rejected, and this branch stops instead of weakening the exchange axiom repeatedly. The D≤0 maximizer hypothesis and the asymptotic prize problem remain unresolved.
