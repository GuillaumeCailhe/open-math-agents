# Research toward Erdős 86 — verified prize, unresolved full target

**Status: partial research only. The unrestricted conjecture is not solved, and no prize is claimed.** This folder is a draft on the contributor's own fork, not a proof submission to the upstream checker. No Lean theorem for the prize statement is supplied.

## Exact target and prize conditions

For every epsilon>0 and all sufficiently large n, must every subgraph of Q_n with at least (1/2+epsilon)*n*2^(n-1) edges contain C4? Equivalently, is the asymptotic C4-free edge density 1/2? A counterexample route needs one fixed positive epsilon and arbitrarily large dimensions. A small graph above density1/2 is insufficient.

The historical **100-dollar offer for proof or disproof** was visually verified in Paul Erdős, *Some problems in number theory, combinatorics and combinatorial geometry*, Mathematica Pannonica5/2 (1994),261–269, section2.8, printed pages266–267. [University-library scan, PDF pages120–121](https://pea.lib.pte.hu/server/api/core/bitstreams/1976b9df-4842-4a0e-b726-fb8c3ebc599d/content#page=120). This concerns C4 and the asymptotic statement. A stronger additive O(2^n) assertion mentioned afterward had already been refuted and is not the target.

The [Combinatorics Foundation's current policy](https://www.combinatoricsfoundation.org/erd%C5%91s-problems) requires documentation of Erdős's original offer and a first solution accepted by the mathematical community, at minimum published in a reputable peer-reviewed mathematics journal. Payment remains discretionary. Its AI policy says a minimally involved human whose AI performs the solution would receive only a small portion; no fixed percentage is stated. These partial notes establish no entitlement to payment.

## Results in this draft

1. **Direction-dependent constant square parity.** If every pair of directions has the same retained-edge parity on all its squares, a Ramsey partition into homogeneous direction blocks, even-face double counting, and the odd-fiber identity A^2=kI prove asymptotic density at most1/2. This excludes arbitrary gauges of linear sign systems, not just the fully frustrated special case. The proof allows the parity pattern to change with n. See `constant-curvature.md`.

2. **Prefix/suffix Hamming-weight rules.** If retention of direction i depends only on the number of ones before and after i, the exact C4-free maximum is (n+1)*2^(n-2). The rule may change with n. A threshold/path decomposition and a binomial weighted-independent-set identity give an all-n proof. Some extremizers have nonconstant square parity, so this barrier complements the first. See `PROOF-prefix-suffix.md`.

The underlying fully frustrated spectral method and the suffix-parity construction are established ideas. These notes record our derived search barriers; bibliographic priority for the restricted statements is not asserted. They should not be presented as a solution of the original problem.

## Exact reproducibility

From this folder, using Python3.12 or later, standard library only:

```
python check_constant_curvature.py
python verify_prefix_theorem.py
```

The first enumerates all4096 edge patterns of Q3, identifies2902 C4-free patterns and730 with direction-dependent constant square parity, and verifies128 exact odd signed-matrix identities. These are finite regression checks; the Ramsey and fiber arguments supply the all-n theorem.

The second verifies236 extremizers over dimensions2–60, exact path and binomial identities, saved small feasible witnesses and every corresponding square, and rejection of a full-Q3 negative control. The included `results.json` is proposal data; no floating-point optimum is trusted. The proof supplies the general upper bound.

No outside data or package installation is needed for these checks. Passing them does not amount to a Lean proof or external human peer review.

## Next sufficient route

An asymptotic counterexample must escape both proved classes. In particular it must use genuinely base-point-dependent square parities beyond the shared prefix/suffix-count rule. Another possible route is a general upper-bound argument that removes those restrictions; neither has been achieved here. Further finite searches require a proved dimension-lifting mechanism before they can resolve the prize statement.

## Attribution

Research and code were developed with Codex for GuillaumeCailhe. The prefix/suffix proof and polynomial certificate were produced in one research subtask and checked by the integrating agent; the constant-parity Ramsey proof was produced by the integrating agent and reviewed in the other subtask. External references include Erdős's original problem, the standard diagonal Ramsey theorem, and Lujia Wang's arXiv:2611.14906 for the distinct fully frustrated hypercube setting. No cash result, upstream acceptance or novelty priority is asserted.

## Round 3: outside the previous classes

The unrestricted target is still unresolved. Three independent subtasks explored
noncommutative automata, local/global phase coupling, and asymptotic layer gluing.
The integrating agent reviewed the proofs and reran the exact checks.

- [Automata](round3/automata/README.md): 79 generator-pair experiments, 85 exact
  witnesses, no asymptotic density above 1/2 found. The standard-library audit
  independently rebuilds multiplication, verifies periodic Markov limits with
  absorption, checks every square clause, and verifies all 47 right-zero
  certificates. Eighteen witnesses fail BOTH prior rule-class tests on Q6;
  noncommutativity alone was not used as evidence of escaping those classes.
  Numerical MILP upper bounds are not certified theorems.
- [Synchronizing obstruction](round3/automata/PROOF-right-zero.md): a fixed
  monoid with a right-zero word of length L forces density at most 2L*2^L/n,
  under the stated all-products square certificate. This does not exclude
  arbitrary dimension-specific tables or all growing-state automata.
- [Local phases and blocks](round3/constructions/README.md): explicit finite-n
  upper bounds for local windows plus weight modulo m, and for block rules
  controlled by exterior parity. The all-n Q3 gadget only gives
  1/2+3/(4n), so its finite improvement does not refute the target.
- [Layer gluing](round3/literature/bridges-and-barriers.md): the public Wrona
  construction is credited. A positive mean matching deficit is the exact
  sufficient asymptotic criterion. A proved perfect-matching lemma blocks
  immediately reusing the new-coordinate reflection after an optimal lift.
  Three chains Q4 to Q11 tested 735 automorphisms and 21 selected lifts, with
  seeds directly verified outside BOTH earlier classes. No invariant yielding
  a fixed positive excess was found.

Standard-library reproduction from the corresponding subfolders:

```
python round3/automata/verify_saved.py
python round3/constructions/evaluate_local.py
python round3/constructions/block_attempt.py
python round3/constructions/check_independent.py
python round3/literature/check_lifting.py
python round3/literature/search_matching_invariant.py
```

The proposal-search scripts additionally need NumPy and SciPy; reproducing
their optimizer choices is unnecessary for auditing saved certificates.
External full manuscripts are cited rather than copied into this draft.
See [iteration journal](round3/JOURNAL.md) for the measured decisions and
the unresolved next criterion. No cash entitlement or novelty is asserted.

## Round 4: a genuinely different general-upper-bound approach

See [round4/README.md](round4/README.md). This round investigates unrestricted
square counts, degree moments, switching optimality and invariant limits,
rather than another construction template. It audits the base-score bottleneck
in the recent primary bound, provides exact counterexamples to proof shortcuts,
and records where the proposed approaches stop. No improved general upper
bound is claimed. The integration corrected a transcription factor in the
double-count explanation; the displayed final identities and verifier were
already correct. The standard-library checks were rerun by the integrating agent.

## A global optimization criterion, still open

[The gauge-existence investigation](gauge-global/README.md) asks whether each
switching orbit with a C4-free member has a maximum-edge C4-free member with
nonpositive square defect D. A proof in every dimension would imply the
desired asymptotic bound. It is not assumed true here.

Exact enumeration found this property in all32 Q3 orbits and all131072 Q4
orbits (covering all2^32 Q4 edge sets). The compressed per-orbit data are
included. The independent checker validates every saved witness, replays
eight whole orbit optima, and recounts all1226436381 legal Q4 graphs by a
different deletion/contraction computation. This finite result is not a
general theorem or a prize solution. The source audit also corrects an
unpublished memory error: the known Q6 extremal value is132, not134.
