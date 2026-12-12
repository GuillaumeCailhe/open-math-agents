Current submission status (12 December2026): the Knolo Lane3 pack is
submitted in [organizer PR578](https://github.com/HiveForensics-AI/knolo-core/pull/578).
Its four workflows require maintainer approval (`action_required`). Local
tests and receipts passed; no organizer acceptance or award is confirmed.

# Research on prize problems — partial results, no prize earned

This is a research draft on GuillaumeCailhe's own fork. It is not a submission
of a complete solution to the upstream verifier, nor a claim for payment.
Historical offers do not guarantee payment. New results are checked locally,
but no external peer-review acceptance or bibliographic priority is claimed.

| Target | Original offer | Result here | Remaining requirement |
|---|---|---|---|
| [Erdos86](erdos86/README.md) | $100, original publication verified | Scoped construction barriers; new general-upper-bound diagnostics | Unrestricted asymptotic proof or a fixed positive excess in unbounded dimensions |
| [Erdos552](erdos552/RESEARCH.md) | $100 for the asymptotic question, original verified | Exact deletion/repair obstruction and conditional projective completion | Resolve the asymptotic minimum-order excess, not a finite Ramsey value |
| [Shallit9](shallit9/RESEARCH.md) | Personal GBP50 offer in official 2014 slides | All shifts certified for orders 1 through 65536 | One exact integer singular determinant or a proof for all orders |

Erdos payment remains discretionary under the
[Combinatorics Foundation policy](https://www.combinatoricsfoundation.org/erd%C5%91s-problems),
including its AI contribution rules. Shallit's original GBP50 amount is
documented, and the exact four-letter candidate is still unproved in his
10 December 2026 primary paper; current renewal and detailed claim procedure
have not been reconfirmed. The Foundation's policy does not apply to it.

## What changed in the latest campaign

Erdos86 changed from template construction to general proof attempts. The
current primary certificate's base score is already about .59088; its rare
charge adds only about .00000405, so optimizing that correction cannot reach
one half. An explicit maximal Q4 graph refutes several sign-defect shortcuts,
and an exact Q3 mixture prevents an argument based only on the first three
unrooted degree moments from reaching below .6. Neither is a dense asymptotic
counterexample. The general problem remains unresolved.

For Erdos552, the cut argument excludes bounded-degree repair of nearby
polarity seeds as a uniform bounded-excess construction. A geometric completion
is proved under an explicit clique-deficiency assumption; a verified external
Cayley48 graph shows why that assumption cannot be silently imposed generally.

For Shallit9, the authors' recent paper reports all shifts through order 4000.
Our finite-order certificate reaches 32768 by combining an exact modular
condensation scan with a proved finite-language covering lemma. Three zeros
modulo one prime were false positives, ruled out by another prime. No integer
zero was found. The completed single-CPU scan through order32768 checked
52613382144 nonzero residues in 2000.47 seconds (33 minutes20seconds),
with a peak working set of about207MiB. Its separate language certificate
covers every shift. This is a finite-order result, not an infinite-order proof.

The [independent audit](shallit9/audit/REVIEW.md) checks the language bridge,
overflow bounds and 192 Gaussian-elimination comparisons at shifts up to
128 bits. A [separate parity-series argument](shallit9/audit/NONHYPERQUADRATIC.md)
proves exact algebraic degree8 and rules out a simple Mobius/Frobenius cycle;
this obstructs one proof route, without settling integer Hankel determinants.

## Reproduce the checks

Earlier Erdos86 and the new upper-bound diagnostics have standard-library
verifiers. The Erdos552 graph checkers use NumPy. Shallit scanning uses NumPy
and Numba (see its pinned requirements); its integer Bareiss comparisons and
modular multiplication tests do not rely on floating-point arithmetic.

From this research folder:

```
python erdos86/round4/verify_diagnostics.py
python erdos86/round4/switch_orbit.py
python erdos552/check_independent.py
python shallit9/check_scan.py
python shallit9/coverage_certificate.py scan-all-shifts8192-second.json --order 8192
```

To independently recompute the completed scan, from the `shallit9` folder:

```
python -m pip install --target vendor -r requirements.txt
python hankel_scan.py --length 409600 --order 8192 --prime 2147483629 --tag audit8192
python coverage_certificate.py audit8192.json --order 8192
```

To replay the completed larger scan, use `--length 1638400 --order 32768
--prime 2305843009213693951 --tag audit32768`, then run the coverage checker
on `audit32768.json --order 32768`. The coverage checker audits the language
bridge and recorded completion; it does not independently rerun billions of
residues. No vendor packages or third-party manuscripts are redistributed
in this research folder. Full-script runs are computational evidence plus the
written argument, not a Lean proof.

The [private GPT tracking site](https://problemes-primes-guillaume.umberemery8.chatgpt.site)
separates research, technical authorization, scientific acceptance and payment.
Its snapshot is updated through publication, not a live multiuser database.

## Completed factor-class campaign

The independently audited factor-class scanner completed every order through65536 on the3276800-letter covering prefix. It evaluated30064312325 distinct-factor residues modulo2^61-1, all nonzero. The exact language bridge extends this finite-order result to every shift of the infinite word. Checkpoint provenance, canonical final-row digests and the coverage certificate are in `shallit9/factor-scan/`. The larger131072 covering prefix is prepared locally, but no condensation scan at that target has been run. No all-orders theorem or payment claim follows.

## A further exact Q5 test

For one Q5 signing obtained by flipping one edge of the fully frustrated signing, bipartite conditioning reduces the whole gauge orbit to65536 candidates. An independent enumeration of1048576 reduced cases certifies the maximum55 edges and all3632 maximizers; their square defect D ranges from-2 to0. The integrating agent reviewed both reductions and reran the independent checker. This supports the still-open gauge criterion in that one orbit only; it is not an exhaustive Q5 result or an asymptotic solution. See `erdos86/gauge-q5-one-defect/`.

## Round5: general proofs under explicit hypotheses, not a prize solution

The unrestricted problem86 remains open in this draft. A new all-dimensional
[cycle-incidence argument](erdos86/round5/spectral-repair/README.md) rules out
repairing arbitrary C4-free graphs into the odd-square class by deleting a
vanishing fraction of cube edges: level-pair graphs already require deletion
of at least1/16 of all cube edges, asymptotically at least1/12. These graphs
have density1/2 and both colors C4-free, so the obstruction does not refute a
different repair theorem into the larger two-color class or the global gauge
criterion. A separate agent reviewed the proof; the exact finite checker passed.

The [funding audit and fallback](erdos552/round5/README.md) recheck the original
100USD offer for552(ii) and the payer's current discretionary/AI policy. No
new easier alternative met all funding checks. A general irregular defect
identity is proved and checked; the regular specialization is credited to
existing work and is not a new solution. No claim or third-party contact was made.

### Quantitative positive proofs, with their hypotheses

[Constant and slowly varying curvature](erdos86/round5/entropy-proof/PROOF-curvature.md):
for constant pairwise square curvature, selecting the directions whose edge
density exceeds1/2 gives p<=1/2+1/(2sqrt(n)), removing the earlier Ramsey loss.
For general curvature an explicit random-face inequality shows that mean
normalized curvature influence tending to zero suffices for asymptotic1/2.
This hypothesis is not universal: an explicit family has p=1/2+1/(2n) and
normalized curvature influence tending to its maximum2/3, despite zero Fourier
entropy. It reuses a prefix/suffix construction as an obstruction to a proposed
regularity lemma, not as a new dense construction.

[Gauge proof workshop](erdos86/round5/gauge-proof/README.md): the global
criterion D<=0 is proved for every admissible maximizer in an orbit with ONE
edge defect from an all-odd orbit, in every dimension. A multi-defect estimate
retains its unproved energy-gap hypothesis explicitly. Hamming-code star forests
prove that even strict optimality under all admissible switches of sublinear
support cannot replace global optimality in general; these traps have density
tending to zero and do not refute a dense-extremizer statement.

The [Ramsey proof attempt](erdos552/round5/proof-attempt/attempt.md) audits
why its proposed moment argument stops: explicit positive real spectral weights
satisfy the stated relaxed moment and triangle conditions for any fixed linear
excess. This is a relaxation model, not a graph or a disproof of552(ii).

These proofs and countermodels narrow particular approaches. No unrestricted
conjecture, scientific acceptance or payment is asserted. Internal mathematical
review and exact regression checks do not constitute external peer review.

### All quadratic edge phases: a larger restricted-class theorem

The [parity-span proof](erdos86/round5/parity-sunflower/PROOF.md) uses a strong
subspace sunflower and conditional independence to prove asymptotic density
at most1/2 for all C4-free graphs whose edge functions depend on boundedly many
parities. Quadratic Gauss bias then extends the conclusion to ALL quadratic
F2 edge phases, allowing ranks and coefficients to grow with n: only the
positively biased directions need a bounded parity span. The proof states
an explicit finite-n bound with very large constants and takes n to infinity
before the auxiliary parameter. Balanced high-rank phases are not silently
treated as low-rank. A separate agent reviewed every step, and the integrating
agent reran the exact small checks. Arbitrary vertex gauges and general
higher-degree edge functions remain outside the theorem. No novelty priority
or unrestricted solution is asserted.

### Bounded parity perturbations and the cubic barrier

The [extension](erdos86/round5/beyond-quadratic/PROOF.md) allows each sign
to be a quadratic phase multiplied by an arbitrary function of at most s
linear parities, for any fixed s. A biased product has Walsh-support span
dimension at most2s+2log2(1/absolute_bias), so the preceding sunflower proof
still applies only on dense directions. The result includes gauges given
by a cubic polynomial phase times a bounded-parity function, provided the
resulting graph is C4-free. It does not include arbitrary Boolean gauges.
Two explicit counterexamples show why bounded cubic product rank or direct
sums of polynomial coefficient spaces cannot substitute for parity spans.
General cubic phases remain outside the proved result. An independent review
and exact small checks passed; no unrestricted solution or priority is claimed.

The [affine-curvature workshop](erdos86/round5/affine-curvature/README.md)
proves a quadratic normal form up to arbitrary vertex gauges. It states a
conditional Ramsey reduction for three homogeneous nonzero curvature patterns,
but the required uniform sublinear operator norm bound is unproved. The zero
pattern is explicitly excluded from that spectral hypothesis: its all-positive
matrix has norm n and must instead use C4-freeness. Finite fourth-power and
eigenvalue observations are not promoted to asymptotic statements. The affine
class therefore remains outside the solved classes.

## Round6: common controls, approximation, and a refuted spectral shortcut

The unrestricted prize problems remain unresolved. The new results are
all-dimensional proofs within explicitly delimited classes and exact method
obstructions, not extrapolations from larger finite searches.

* [Compatible common-control fibres](erdos86/round6/cubic-structure/PROOF.md):
  conditioning on a shared space of s_n linear controls can be made compatible
  with coordinate edge flips by an affine retraction. If every fibre has
  quadratic phases plus at most t individual parity perturbations, t fixed,
  and2^{s_n}=o(n), the asymptotic density is at most1/2. A sparse example proves
  this contains the earlier class strictly. The required common alignment
  does not follow from per-direction cubic bias theorems.
* [Approximate parity factors](erdos86/round6/approximate-parities/PROOF.md):
  an error-robust sunflower inequality bounds mean density by
  1/2+1/(2m)+sqrt(eta)+eta. It yields asymptotic1/2 when the mean Fourier
  entropy of EDGE signs is o(log log n). The entropy hypothesis is not
  automatic: an explicit admissible quadratic-gauge family has edge entropy
  about n and density tending to1/2. Curvature entropy is a different quantity.
* [Linear signed norm obstruction](erdos86/round6/affine-spectral/README.md):
  the homogeneous101 model with zero constants has a positive two-level
  compression with eigenvalue sqrt(k(n-k+1)), for even k. Thus liminf norm/n
  is at least1/2. This REFUTES the unconditional sublinear norm hypothesis
  proposed in round5. Its full positive graph has C4s: it is not a dense
  C4-free counterexample or a refutation of Erdős86.
* [Ramsey integrality barrier](erdos552/round6/RESEARCH.md): a family of
  characteristic polynomials has integer/Galois-compatible multiplicities
  and integer trace moments of every order, with an actual clique-defect
  graph. For d=6mod8, a binary realization would force a projective plane
  forbidden by Bruck–Ryser. This concerns one defect structure and one order,
  not all defects, irregular graphs, or the whole linear-excess band.

The integrating agent read the proofs and replayed the exact checkers.
Separate agents reviewed the common-control and approximation arguments.
Fixed ties in sign rounding and all asymptotic quantifiers are explicit.
Finite checks are regression evidence; the written proofs carry the infinite
statements. No novelty priority, external peer review, complete formalization,
unrestricted solution, or entitlement to a prize is asserted.

## Round7: compatible local controls and uniform near-Moore structure

Neither unrestricted prize problem is solved. These are scoped proofs and
method obstructions, with no claim of novelty or external acceptance.

* [Local-control criterion](erdos86/round7/alignment/PROOF.md): bounded
  residual parity complexity and an interaction graph of chromatic number
  o(n) imply asymptotic edge density at most1/2. A common accounting lemma
  only requires the sum of actual control-evaluation pattern counts to be
  o(n). Extracting such a partition for general cubics remains unproved.
* The same note gives an all-odd graphical quartic-gauge family requiring
  a linear-dimensional common control, even allowing fixed residual parity
  complexity. Its local interaction graph is a matching. All biases can be
  strictly positive, but most tend to zero: this does NOT refute alignment
  restricted to a fixed nonzero bias threshold.
* [Admissible spin energy](erdos86/round7/admissible-affine/README.md): the
  affine101 signed adjacency splits into unsigned interfaces B and a
  fermionic part of norm sqrt(n). The required uniform bound on admissible
  B energy remains unproved. Endpoint constraints alone allow density
  tending to3/4 in a graph with forbidden internal squares; uncoupled
  two-endpoint fibre recurrences give only5/8.
* [Uniform local graph structure](erdos552/round7/RESEARCH.md): exact
  subset pair-counting gives uniform variance and expansion bounds for
  arbitrary subsets and irregular C4-free graphs. Every root has bounded
  missing blocks outside epsilon N exceptions in the linear-excess band.
  A matching deletion in classical polarity graphs gives an infinite
  actual-graph obstruction to a pointwise bound, at excess3d-1. Completing
  the approximate blocks to geometry is still an unproved step.

The integrating agent read every proof and replayed all four new exact
checkers. Separate agents cross-reviewed each workshop. Review reports are
included. This is AI cross-review, not human peer review or formal proof.
No award, full solution, or scientific priority is asserted.

## Cycle8: a fixed-bias theorem for gated quadratics and an exact reduction

The unrestricted prize conjecture and the all-cubic case remain unsolved.
The current positive theorem has an affine offset, not an arbitrary quadratic
offset. No novelty priority, human peer review or award is claimed.

* [Gated-quadratic theorem](erdos86/round8/bias-combinatorics/PROOF.md):
  C4-free graphs with phases L_i Q_i+ell_i, L_i and ell_i affine and Q_i
  quadratic of arbitrary rank, have asymptotic density at most1/2. For each
  fixed positive density threshold only boundedly many directions exceed
  it, with explicit dimension-independent constants. Ramsey cross-gate
  patterns replace the unsupported global-alignment step for this class.
  This adds a class; it does not contain all earlier bounded-parity classes.
* [Robust closure](erdos86/round8/root-polynomial-factors/PROOF-robust-closure.md):
  the conclusion survives vanishing mean edge disagreement from that class,
  even when the approximation graph itself has C4s. No such approximation
  is asserted for general cubic phases.
* [Two ordered gates](erdos86/round8/cubic-curvature/REDUCTION-controls.md):
  the limiting extremal density for all cubic edge phases equals the limit
  for A_i+P_i B_i+S_i D_i, with quadratic A_i,B_i,D_i and ordered prefix/
  suffix parities P_i,S_i. Individual fixed-bias controls, finite Ramsey
  selection and outside-fibre averaging prove this reduction. Their common
  limiting density is NOT proved to be1/2.
* [Local affine certificates](erdos86/round8/fixed-bias-structure/PROOF.md):
  k quadratics without a simultaneous zero admit an affine partition of
  codimension at most k² on which some original XOR is constantly1.
  The four-edge case gives16 additional affine queries beyond individual
  controls. Certificates are pair-dependent and not globally aligned.
* [Translations and the remaining offset](erdos86/round8/cubic-curvature/README.md):
  exact conditional-TV bounds handle pair translations of regular quadratic
  factors. A proved normal form for LQ plus a quadratic offset retains a
  bounded-parity, positively biased offset, but its missing good-branch
  edges block the pure-gate matching argument. No removal of that offset.

The integrating agent read the proofs and independently replayed all three
workshop checkers plus the control-restriction checker. Separate agents
reviewed the positive theorem, ordered reduction and robust closure. The
fixed-bias graph examples distinguish individual parity complexity from
simultaneous alignment; none produces an asymptotic density gap.

## Cycle8 strengthening: the arbitrary quadratic offset is now proved

This supersedes the earlier unresolved status of the single-gate quadratic
offset in the initial cycle8 notes. Those notes are retained as a dated
record of the proof development. The all-cubic and unrestricted prize
problems remain unsolved.

**[New theorem](erdos86/round8/cubic-curvature/NEW-PROOF-quadratic-offset.md):**
C4-free graphs with phases q_i=L_i Q_i+A_i, L_i affine and Q_i,A_i arbitrary
quadratics, have asymptotic density at most1/2. For each fixed positive bias
threshold, only boundedly many directions exceed it, with constants
independent of ambient dimension and all quadratic ranks.

The proof uses positive-bias branch retraction to bound the offset's parity
dimension, then Ramsey-compresses the gate AND offset controls into two
ordered parity bits on a coordinate clique. Every Boolean function of those
bits is affine modulo one nonconstant gate. Each fibre is therefore in the
already proved affine-offset class, uniformly without preserving individual
conditional biases. This bypasses the failed direct matching extension.

[Vanishing mean edge-error closure](erdos86/round8/root-polynomial-factors/COROLLARY-robust-quadratic-offset.md)
also holds for this larger class, with no general approximation claim.
The elementary two-bit absorption checker passed all96 cases; separate
agents reviewed the written proof line by line. Review reports are included.

The remaining target is the ordered TWO-gate class, whose limiting extremal
density equals that for all cubic phases. It is not settled by the one-gate
theorem. No numerical unrestricted improvement, external acceptance,
scientific priority or prize is claimed.

## Cycle9: all cubic edge phases are now covered

This supersedes the earlier open status of the cubic and ordered two-gate
cases in cycle8. **Unrestricted Erdős86 remains open here. No prize earned.**

**[Cubic theorem](erdos86/round9/bias-bootstrap/PROOF.md):** every sequence
of C4-free Q_n graphs whose F2 edge phases have degree at most3 has limiting
upper density at most1/2. The cubic-class extremal limit is exactly1/2.
For every fixed positive bias threshold only boundedly many cubic directions
exceed it, independent of ambient dimension. Other directions may be arbitrary.

The proof imports the established unrestricted density bound strictly below
5/8 and the individual Haramaty--Shpilka biased-cubic structure theorem.
It proves a uniform induction for presentations G(C)+sum H_a(C)Q_a, with
bounded linear controls, arbitrary G, affine H and boundedly many quadratics.
Ramsey compression leaves two parity controls on a coordinate clique.
Ranks are tested AFTER choosing a dense outside fibre. High-rank directions
have bias near a quarter-grid, so positive ones would be too dense to occur
in unbounded number. Low-rank combinations remove a quadratic factor and
the induction closes. No nonlinear evaluation independence is assumed.

[Vanishing mean edge-error closure](erdos86/round9/bias-bootstrap/COROLLARY-robust-cubic.md)
also holds for approximation by the cubic class, without asserting that
arbitrary extremizers admit such an approximation.

Three separate agents reviewed the complete proof line by line, with no
mathematical gap reported; the integrating agent replayed four independent
exact checkers. The tests check the delicate algebra, not the infinite
theorem by finite extrapolation. The manuscript gives the full quantifiers
and finite recursion; one universal dimension threshold is existential
from the imported asymptotic bound, with no practical value claimed.

[Primary source and attribution correction](erdos86/round9/mandatory-edges/PRIMARY-BOUND.md):
arXiv1201.0209 is by Balogh--Hu--Lidický--Liu, not Baber as mistakenly named
in one cycle8 bibliography line. Their Theorem1 gives0.6068. The attribution
is corrected here without silently rewriting the frozen earlier document.

This is a proof draft with AI cross-review, not external human acceptance,
formal verification, an established novelty claim, or a solution for phases
of arbitrary degree. No new unrestricted numerical upper bound is claimed.

## Cycle10: two higher-degree classes, with a precise remaining frontier

The all-cubic theorem from cycle9 is preserved. **Unrestricted Erdős86 and
the case of all quartic phases remain open. No prize earned.**

* [One quadratic product modulo quadratics](erdos86/round10/quartic-products/PROOF.md):
  q_i=U_i V_i+A_i, with arbitrary quadratic factors, has asymptotic C4-free
  density exactly1/2 and a uniform fixed-bias direction bound. Completing
  the product yields a bounded-parity offset. Regular pairs have conditional
  bias near+/-1/2, whose four-branch average gives a quarter-grid. Irregular
  pairs reduce to one quadratic with an arbitrary control coefficient.
  No quadratic gate is assumed invariant under other coordinate flips.
* [Controlled cubic factors](erdos86/round10/affine-cubic/PROOF.md): phases
  G(C)+sum H(C)F_cubic+sum K(C)Q_quad have half-density for fixed factor and
  linear-control counts, with arbitrary control truth-table coefficients.
  This includes bounded sums of linear-times-cubic terms and cubic offsets.
  A balanced cubic of low functional quadratic rank first correlates with
  a quadratic phase, allowing the biased-cubic structure theorem to be used.
  A lexicographic factor-count induction then closes. It does not remove
  quadratic-product terms from the general biased-quartic decomposition.
* [A genuine frontier](erdos86/round10/coefficient-extension/FRONTIER.md):
  Q1Q2+pQ3+sQ4 has EXACT sign bias1/8 even when all nonzero quadratic
  combinations have arbitrarily high rank. It embeds as one direction in
  a C4-free quartic-phase graph. This invalidates quarter-grid amplification
  for that combined form, not a possible density theorem by other methods.
* [Bounded-linear-control barrier](erdos86/round10/quartic-audit/QUADRATIC-PRODUCT-BARRIER.md):
  a fixed-biased quadratic product needs at least r affine codimension to
  become cubic, for arbitrarily large r. Thus the two successful classes
  cannot simply be identified or added together.

Each positive proof received separate line-by-line agent reviews and an
integrating review. Both exact checkers were independently replayed; local
Python dependencies are included. These remain proof drafts with AI review,
not external human acceptance, formal verification or an established claim
of novelty. No unrestricted numerical bound or prize solution is asserted.


## Cycle11: biology and exact circuit components

The earlier cubic/quartic-subclass drafts are preserved. Unrestricted
Erdős86 remains open in our work; no award earned. New independent fronts:

* [1-Dollo audit](round11/biology-theory/RESEARCH.md): detailed reconstruction
  of the existing PR340 author's closure/recognition proof, explicitly
  credited, plus an independent exhaustive small oracle. No new competing
  priority, formal Lean completion or hosted acceptance is claimed.
* [HP folding](round11/biology-computation/README.md): published abstract
  H/P targets, exact independent certificate checking and bounded heuristic
  searches. See the report for scores versus existing best folds; no
  record or cash reward is inferred from a valid local fold.
* [Finite-field circuit](round11/quantum-circuits/README.md): exact
  GF(2^12) multiply-accumulate with42CCX,1236CX,36qubits,zero scratch.
  All16,777,216operand pairs checked by exact packed gate simulation for
  two accumulators, with an algebraic proof for arbitrary accumulator.
  No official full-decoder score or competition eligibility established.
* [Prize screening](round11/PRIZE-STATUS.md): distinguishes historical
  offers, closed/ineligible leads, unconfirmed cash and a conditional
  computational competition. No advertised pool is counted as money earned.

Cross-reviews are by AI agents, not external scientific acceptance. The
initial GF512 circuit is retained with the correction that DQI uses12bits.
Private participant eligibility context is not included in this tree.


## Cycle12: official runtime checks and a small-prize submission packet

* [GF12 component](round12/quantum-component/README.md): official kickmix
  parser/runtime acceptance,42Toffoli/1005CX/36qubits, opt-in control wrapper
  and measurement cleanup. Independent review and standalone-layout replay
  pass. Focused PR2 is open in this research fork; not a Qualtran/Kaggle entry.
* [Knolo Lane3 packet](round12/knolo-pack/README.md): five original
  Apache-2.0 notes and a pinned image, five actual MCP retrievals and portable
  receipt exports/verifications/citations. A separate Boolean ANF checker
  proves36wire identities for all2^36inputs, including arbitrary accumulator.
  Nine targeted tests pass, including corruption and abstention checks.
  **Submitted in [PR578](https://github.com/HiveForensics-AI/knolo-core/pull/578); CI requires maintainer approval.** The organizer advertises
  competitive100–400USD awards; a PR or merge alone earns no payment.
* [Small-prize audit](round12/small-prizes/RESEARCH.md): old low dollar
  amounts are not automatically easy or still payable. Kimberling changed
  to OEIS donations; several Shallit offers are solved/stale. Some current
  code bounties are collaborator-only and overlap existing contributions.
* [Finite-target scope corrections](round12/finite-targets/README.md):
  reproduce known unitary-perfect examples, not new discoveries. Erdős32's
  quoted reward asks for O(logN), stronger than a site's o(log²N) target;
  no reward corroborated for the infinitude variant of470.

No unrestricted math prize problem solved or award earned. Full Knolo
monorepo release gate could not run without workspace build dependencies
(`tsc` missing); it is not claimed green. The complete standalone published-
runtime pack workflow was independently replayed successfully. No code
was changed to weaken those checks, and no environment/vendor is committed.


## Cycle18: a different cube criterion and a minimizer lift obstruction

* [Directional VC criterion](round18/directional-vc/PROOF.md): for a C4-free cube graph, directional indicators satisfy an exact L1 separation inequality. Classical VC packing implies density at most 1/2 asymptotically if their joint VC dimension is o(log n). No polynomial degree assumption is made. A classical triangular construction has VC dimension floor(log2 n), so C4-freeness alone does not supply the missing hypothesis.
* [Minimizer lift obstruction](round18/minimizer-lift/RESEARCH.md): the specific alphabet lift from credited PR293 cannot attain the necklace lower bound at (w,k)=(3,7). For four symbols it forces at least 419446 charges versus 419434 in the baseline lower count. Other constructions are not excluded, and no best-known record is changed.
* [Integration review](round18/REVIEW-integration.md): independent mathematical review and exact bounded checker replays. No full prize problem solved, external acceptance or cash earned. The original RNA PR332 remains open; newer PR333 claims a stronger lower bound 0.35147, while PR303 claims upper 0.40682. Those other certificates are not independently certified by this notebook.


## Cycle19: quantitative localized bounds and a larger minimizer-family barrier

* [Selected unate directions](round19/localized-unate/PROOF.md): their mean density is at most 1/2+1/(2sqrt(m)) for m selected directions, including exterior-dependent unate orientations. A robust approximation version is proved. This is a quantitative improvement; the qualitative low-influence implication was already contained in the earlier curvature work. No unrestricted solution or optimal-rate claim.
* [Minimum-mask family](round19/minimum-mask/README.md): for (w,k)=(3,13), a compressed exact certificate improves our derived seed, but is not optimal and is not claimed as a literature record. A separate proof excludes attainment by the entire minimum-letter/occurrence-mask family, even allowing a different table per minimum letter. An independent fixed-weight necklace formula reproduces the strict gap. The earlier (3,7) target already has a construction in credited PR44.
* [Cyclic NK lemma](round19/nk-ring/PROOF.md): exact small Rayleigh certificate and classical spectral theory give a relative finite-ring correction below 7^(-N) for every N>=2 in uniform K=1. It is not a new lambda precision record or a registered-target solution.

All three results have independent mathematical review and checker replays. They are research notes, with no external acceptance, novelty priority or cash earned. No new scientific-catalogue solution PR was opened for these partial results.
