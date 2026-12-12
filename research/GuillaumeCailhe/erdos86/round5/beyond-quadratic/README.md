# A bounded extension beyond quadratic edge phases

The asymptotic half-density theorem extends to signs

    h_i=(-1)^{Q_i+G_i(L_{i,1},...,L_{i,s})},

where Q_i is quadratic, the L are linear parities, G_i is an arbitrary Boolean truth table, and s is fixed independently of n. The graph must be C4-free. Functions and parity forms may vary with n and direction. A quadratic plus a bounded number of products of three linear forms is included. All cubic phases are not covered.

The main new estimate is elementary: if such a sign has nonzero bias delta, the span of its Walsh support has dimension at most 2s+2log_2(1/delta). The quadratic's affine Walsh support must meet the s-dimensional parity space. Its Gauss coefficient magnitudes and Cauchy--Schwarz then bound its bilinear rank. The parity-sunflower theorem applies to the high-bias directions, proving the asymptotic conclusion. Full derivation and the exact finite bound are in [PROOF.md](PROOF.md).

The theorem also covers gauges whose vertex exponent is a degree-at-most-three polynomial plus an arbitrary function of at most s parities, provided the resulting graph is C4-free. Polynomial vertex gauges of degree at most three alone already preserve the quadratic edge-phase class. Arbitrary Boolean gauges are not covered, and gauges need not preserve C4-freeness.

Two exact barriers explain the remaining gap:

* The cubic z sum_t u_t v_t has bias (1+2^{-r})/2 but requires 2r+1 linear parities and has translate-span dimension 4r+4. Thus bounded bias, even with a single linear-times-quadratic product, does not give the parity complexity needed by the existing theorem.
* Independent polynomial coefficient spaces do not imply independent evaluation variables. An explicit nine-edge C4-free Q3 graph even refutes the proposed polynomial-span analogue of the sunflower density inequality.

Primary sources Kaufman--Lovett and Haramaty--Shpilka do supply biased-polynomial structure over F2. Their lower-degree factors do not automatically have the translation compatibility and conditional independence required here. The distinction from low-characteristic Gowers inverse theorems is explicit in the proof. No extension to all cubics or fixed degrees has been established, and no unrestricted Erdos86 solution or prize claim is made.

## Exact reproduction

Run `python verify.py`; standard library only, no sibling imports or default file writes. On Windows it uses one processor and BelowNormal priority. [checks.json](checks.json) records the observed PASS in0.440seconds and source SHA256.

Checks:18684 quadratic-plus-truth-table cases in at most three variables, including8552 nonzero biases;178 parity-gauge derivatives; the cubic obstruction for r=1..4; and all six faces of the explicit Q3 graph. These bounded tests check the formulas and counterexamples. The all-dimension theorems are proved in the note rather than inferred from the tests.

Best/latest: the bounded-parity perturbation extension, with a precise obstruction to the attempted general cubic reduction. Work is frozen for independent review; no external publication was performed from this directory.
