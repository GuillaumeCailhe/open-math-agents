# Erdős86 — localized influence and unate directions

The bounded workshop proves a direct quantitative bound for every selected set S of m directions in a C4-free cube graph:

    sum_(i in S) I_S(f_i) >= 2(m-1)(sum_(i in S) p_i-m/2).

Here f_i is the incident-edge indicator, p_i its uniform directional density, and I_S sums flip probabilities in S except the own coordinate. The proof is an exact inequality on the fifteen legal square patterns.

If each selected edge function is unate on each exterior fibre, then

    average_(i in S) p_i <= 1/2+1/(2sqrt(m)).

Orientations may differ between directions AND exterior fibres. In particular the number of globally unate directions with p_i>=1/2+delta is at most floor(1/(4delta^2)), irrespective of the other directions. A robust version for mean approximation error eta gives average p_i<=1/2+1/(2sqrt(m-1))+eta for m>=2. Arbitrary direction-dependent linear threshold functions are included in the exact unate case, without a polynomial-degree assumption over F2.

This is a quantitative improvement in our notes, not a newly established unrestricted density result or a bibliographic priority claim. Low edge influence already implied half-density through the round5 curvature criterion; unateness implies low edge influence, so its qualitative consequence was already implicit there. The present selected-direction estimate avoids Ramsey and gives explicit constants and error dependence. No optimality of its rate or constant is claimed.

[PROOF.md](PROOF.md) includes the full argument, a separate explicit real-Fourier-tail bound, primary classical references, and a monotone tournament example with directional VC dimension Theta(log n). That low-density example distinguishes the hypothesis from cycle18; it makes no claim about many HIGH directions. The unrestricted conjecture and the historical100-dollar target remain unresolved here.

## Bounded reproduction

`python verify.py` uses only Python3 standard library and writes nothing by default. Windows priority/affinity APIs have declared prototypes and checked return values; execution uses one CPU and BelowNormal priority. Optimized Python with assertions disabled is rejected.

Exact checks cover all4096 Q3 edge patterns, all2902 C4-free members,20314 selected-direction inequalities,19148 fibre-unate subset bounds,2902 robust nearest-unate checks,1344 endpoint-error derivative inequalities,144 Fourier-tail checks, and three tournament shattering examples. The forbidden full square is a negative control. These checks are finite algebra regression evidence; the all-dimension result is the written proof.

An independent scout read the proof and found no mathematical gap; a missing n>=2 precondition in the Fourier-tail subsection was clarified. No author/reviewer external publication, prize claim or payment is asserted. The integrating agent will decide any publication after review.
