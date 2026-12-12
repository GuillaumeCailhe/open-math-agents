# Biology theory: inventory and an independent 1-Dollo algorithm audit

12 December 2026. Only abstract public mathematical models were considered. No organism, pathogen, experimental sequence, clinical intervention, or laboratory procedure was used. No account, message, submission, or external modification was made. The historical RNA submission PR332 and all earlier RNA/DNA files were left untouched.

## 1. Inventory, rewards and avoiding duplicate work

The [biology catalogue](https://lefttosolve.com/biology) and its [source repository](https://github.com/lefttosolve-bio/left-to-solve-biology) contain 49 problem identifiers, matching the existing local mirror: 36 certified-computation contracts and 13 Lean contracts. The fetched directory index, including current Git blob identifiers, is saved in `catalog-index.json`. The local descriptions were used for triage, then current problem files and pending PRs were consulted for the selected target. Catalogue text alone is not a current frontier: many important claimed results are in open PRs.

All 49 problems have mathematical formulations. The principal accessible fronts are:

| Front | Relevant targets and feasible theoretical output |
| --- | --- |
| Abstract network dynamics | Two and-net questions; CTLN clique counterexamples; exact Moran fixation probabilities on graphs; abstract ESS counts. Finite graphs, exact algebra and proofs, without biological implementation. |
| Phylogenetic combinatorics | 1-Dollo recognition; maximum-parsimony state count; four-state compatibility obstructions; six-state defining characters; ranked-SPR diameter; tanglegram crossings. Algorithms, proof certificates and finite combinatorics. |
| Abstract words and geometry | Constant-composition/edit-distance codes; forward samplers; LCS/RNA constants; lattice animals; HP lattice walks; transposition diameter and knots. Exact word, graph and walk models. |
| Probability and population models | NK peak-count operators, Lea--Coulson threshold sequences, contact process, first-passage percolation, random-edge AUSO walks. Exact inequalities, operators and certified bounds. |
| Polynomial/delay dynamics | The remaining ODE, delay, mass-action, coagulation and stability questions. Potentially analytic proofs or exact certificates; several require substantial reviewed Lean statements or validated numerics. |

Prior work was read before selecting a target. The earlier DNA workshop plateaued at its original GC8/GC10 baselines, and the RNA work already has PR332. Repeating those searches was excluded.

Current PR checks also excluded several tempting apparent openings:

- The and-net attractive-cycle implication already has a 12-dimensional counterexample claim in [PR56](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/56) and a minimum-dimension/classification claim in [PR318](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/318). The fixed-point companion has extensive newer exclusions and structural notes, including PR168, PR246 and PR354.
- The maximum-parsimony state conjecture has a proof note in PR112 and a claimed Lean completion in PR247.
- The uniform/Gaussian NK targets have multiple pending certificates, including high-precision PR276 and PR341; the catalogue warm-up is not a fresh target.
- Tanglegram bounds and small exact values have extensive pending work (for example PR129 claims the exact 16-leaf maximum). Group-testing has several improved cutoff claims. These were not treated as untouched problems.

These are descriptions of public claims, not independent endorsements of each PR.

**Money:** no explicit monetary offer was verified for the selected biology problem. None of the 49 mirrored problem files has a dedicated prize/reward field; the only money-like keyword found in their text is an unspecified use of “prize” in the forward-sampling problem. The [site's prize page](https://lefttosolve.com/prizes) describes offers paid by third parties; it does not establish payment for this biology audit. Amount, participant eligibility and payment conditions are therefore **unknown**, not inferred from accepting a contribution.

## 2. Selected target and existing claim

Target: [`persistent-phylogeny-1-dollo-complexity`](https://lefttosolve.com/biology/p/persistent-phylogeny-1-dollo-complexity). Given an abstract binary taxa-by-character matrix, decide whether its columns can be realized on a rooted event tree, with a single gain and at most one later loss per character. The requested global classification is polynomial time versus NP-completeness.

The primary [Feng--El-Kebir paper, *Dolphyin* (2026)](https://link.springer.com/article/10.1186/s13015-026-00303-2) describes the general complexity as open and proves a polynomial result for linear phylogenies. [Bonizzoni et al., arXiv:1611.01017v2 (2025)](https://arxiv.org/pdf/1611.01017) claims a polynomial general algorithm. These are different levels of publication status and should not be conflated.

There is also a new [PR340](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/340), by zxcipo753, claiming a deterministic laminar-closure algorithm. The inspected note is pinned to commit `966b12a4f9931dd1f8e7c35215e4d4f15c2aeb1b`, path `notes/persistent-phylogeny-1-dollo-complexity/zxcipo753-1.md`. This workshop audits that specific mathematical mechanism rather than claiming an independent new resolution or duplicating its submission.

**Result:** I found no counterexample to its central closure mechanism. I reconstructed the complete closure proof and the greedy-recognition argument below. A separately written exact checker matched an exhaustive paired-clade oracle on 10,956 small instances and constructed 10,468 event-tree witnesses. This is substantive mathematical verification of the proposed abstract algorithm; it is not a Lean proof, hosted acceptance, or a priority claim. The unrelated criticisms of the older Bonizzoni algorithm in PR340 were not audited here.

## 3. Paired clades and the precise model

Let U be the finite taxon set, and S_i its nonempty column supports. A paired-clade completion chooses B_i subset U\S_i and A_i=S_i union B_i, with every A_i and B_i jointly laminar. Two sets cross when their intersection and both differences are nonempty. A laminar family has no crossing pair.

The event interpretation is direct. A_i is the clade below the gain, B_i the clade below the optional loss. Conversely a laminar family can be completed by U and all singleton taxa to a hierarchy. Put the gain and loss on the corresponding incoming clade edges, subdividing edges to order multiple events. The resulting leaf states are exactly S_i. Hierarchy refinements and mutation-free edges allow ordinary taxon leaves. A stem above all taxa permits a gain on U, as needed even for an all-one column with a zero initial root.

Write Phi(F,Q) for existence of a completion of supports F compatible with prescribed clades Q. Prescribed clades also describe loss sets of specified initially-active characters. Empty supports can be omitted for at-most-one-gain feasibility. If a formal convention requires exactly one gain even for an unobserved character, insert a gain/loss pair on the unobserved root stem; it changes no observed state. Duplicate supports may share the same clades but use their own event labels.

These conventions must be matched to a final Lean statement. The proof below is for the paired-clade/event-tree model just defined; it does not silently resolve restrictions forbidding stems, unary event vertices or mutation-free edges.

## 4. A full proof of the closure-extension theorem

Start with Q. Reject if it is not laminar. Whenever a currently required D crosses a support S, insert

    D union S,       D minus S,

and reject if a crossing appears. Stop at the fixed point H_0. This is the closure operation proposed in PR340.

The forcing rule is valid: in any compatible completion, A=S union B meets D and has an element outside D, so laminarity forces D subset A. Thus B contains D\S. It meets D but omits D intersect S, forcing B subset D. Therefore B=D\S and A=D union S. Inductively every successful witness contains every set inserted by closure.

This proves necessity in

    Phi(F,Q) iff Phi(F,empty) and closure(F,Q) succeeds.   (1)

For sufficiency suppose closure succeeds and an unconstrained witness exists. Add U and every singleton to H_0, obtaining a laminar hierarchy H. Those added sets cannot cross a support, so all needed forcing consequences are already present.

If a support crosses some H-member, choose its forced gain/loss pair; both sets belong to H. All such chosen pairs are mutually compatible because H is laminar. If a support equals an H-member, choose that member as gain and the empty loss.

Every remaining support S crosses no H-member. Assign it to the smallest H-member W containing it. It is a union of maximal proper H-children of W: any child meeting S must be contained in S, since crossing is excluded and S cannot be contained in a proper child by minimality. The children partition W because H contains every singleton.

For each W, choose one representative per child. Restrict the single unconstrained witness to these representatives, retaining the pairs of characters assigned to W. Intersection preserves laminarity and differences. Expand each projected event set by replacing its representatives with their entire child blocks. This yields exactly S as gain minus loss, and preserves containment and disjointness among these pairs.

Pairs assigned to different hierarchy nodes are compatible. If one node is below another, every upper event is a union of whole children, so it contains the lower node entirely or avoids it; disjoint nodes are immediate. The same argument gives compatibility with H and hence with all forced pairs and Q. This constructs a witness and proves (1), with no independence or search assumption.

This completes rather than merely tests the proof sketch in PR340. It is the author's closure theorem, with an independent detailed derivation here.

## 5. Why the greedy algorithm is correct

Maintain remaining supports F and active required clades Q. Hyperedges are all their nonempty sets; split the taxa into connected hypergraph components. Feasibility decomposes across components: restrict any witness to each component and combine the resulting laminar families on disjoint sets. No event spanning separate components is needed.

Choose a component W containing a remaining support. If W itself belongs to Q, remove it from the active list: it is universal in that component and imposes no extra condition on a componentwise completion. Keep the original prescription for final witness bookkeeping.

Otherwise, if this component is feasible, some character must have gain clade exactly W. Indeed take the maximal members of the witness's gain/loss clades together with Q, all restricted to W. They partition W. Every support and every required clade lies within one such member. More than one maximal member would disconnect the hypergraph, contradicting the definition of W. The sole maximal member is W; it is not prescribed by assumption and cannot be a proper loss clade of a nonempty support. It is a gain A_i=W. Its loss is necessarily d=W\S_i.

Try each S in this component and test closure(F_W,Q_W union {W\S}). At least one passes on a feasible instance by the preceding witness argument and the necessary direction of (1). Moreover **any** passing choice is safe: current feasibility implies unconstrained feasibility, so (1) gives a witness compatible with the new loss prescription. Forget the selected character, leaving a feasible smaller problem. Record its gain W and loss W\S, remove its support, and add that loss to the active clades.

Conversely a completion of this smaller problem yields a completion of the original one: take componentwise witnesses, add the recorded gain W (universal in this component) and its already prescribed loss. Thus a completed run is sound even when the original instance was not known feasible. Dropping a universal active clade is equally reversible. When F is empty, a laminar Q is feasible. Backwards reconstruction supplies the event tree.

These equivalences establish soundness, completeness and the absence of a backtracking requirement. A rejection means no candidate passes on a component where a feasible witness would force one to pass. The feasibility assumption used for safe commitment is an invariant in the completeness proof, not a test available to the algorithm or a circular oracle.

For m characters and n taxa, use a work-list implementation of closure which processes each newly inserted clade once. One call then processes at most 2n-1 distinct nonempty sets in any successful laminar family, testing at most m supports and checking new sets against O(n) others. Using explicit n-element set operations gives O(n^3 m) work per call. There are at most m candidate calls per commitment and O(m) commitments/universal-clade removals when initial prescriptions number at most m. This gives the claimed coarse O(n^3 m^3) bound. Incidence-set storage is O(nm+n^2); indexing and output representation should be specified separately in a bit-complexity formalization. No claim that the code's big-integer operations are unit-cost is needed for polynomiality. The small independent checker below deliberately uses a simpler repeated-snapshot closure, not that optimized work list, and is not asserted to attain this precise bound.

## 6. Independent exact check and what remains

Run `python checker.py`. It imports no reference implementation. Its oracle enumerates **every** possible loss set B_i subset U\S_i and tests the entire gain/loss family for laminarity. It compares that oracle with (1) and a separately written greedy recognizer. On every accepted case it constructs a clade hierarchy and traces gains/losses from the root to each taxon leaf; prescribed clades are also interpreted as losses of initially-active characters.

Coverage: all distinct nonempty-support families of size at most three on at most four taxa; all laminar prescribed families of size at most two for n<=3; every single prescribed clade for n=4; additionally the full six-pair support family on four taxa. There are 10,956 instances, 488 infeasible cases, and 10,468 traced witnesses. All checks passed in about one second, as recorded in `checks.json`. This is not an exhaustive verification for arbitrary taxa or characters; the all-dimensional argument is sections 3--5.

The result should be treated as an independent mathematical audit of the specified PR340 claim, not a new competing submission. Its translation to the exact reviewed Lean contract, a detailed computational cost model and broader expert review remain outstanding. The catalogue's other open phylogeny questions are not settled by this algorithm. No money was verified or earned by this workshop.
