# Iteration journal — 12 December 2026, round 3

Success criterion fixed before this round: a proof of the unrestricted Erdos86
statement, or one fixed epsilon>0 attained in unbounded dimensions by an exact
C4-free construction. Finite density gains, solver upper bounds and restricted
family results do not satisfy it. The historical $100 offer and discretionary
payment policy are documented in the parent README, not earned by this draft.

Independent tasks used separate folders: monoid automata; local/phase and
block compositions; literature and exact dimension-lifting criteria. The main
agent reviewed proofs, supplied an independent automaton verifier, strengthened
the gluing seed filter, reran checks, and integrated only scoped results.

| Iteration | Measurement | Decision |
|---|---|---|
| A1 | 69 generator pairs in initial scan | No density>1/2 found; change group size |
| A2 | 8 larger group experiments, bounded per solve | Weak/no incumbents retained as limitations, not upper theorems |
| A3 | 2 explicit length-phase experiments | No positive asymptotic excess; stop repeating solver search |
| A4 | 85 exact witnesses audited, 18 outside both old classes, 47 right-zero certificates | Feasibility and limit checks pass; only right-zero argument is an upper theorem |
| B1 | Local phase compatibility and exact binomial TV bounds | Exclude fixed m and sublinear r under explicit assumptions |
| B2 | Block exterior-parity composition | At most one exceptional block; large-block escape remains circular |
| B3 | Q3 gadget, all-n proof, direct graphs through Q12 | Preserve finite construction; excess tends to zero |
| C1 | Public gluing bridge and exact normalization | Need strictly positive mean matching deficit |
| C2 | Perfect-matching lemma; 100 glued graphs and reflection tests | Immediate new-coordinate reflection gives zero next gain |
| C3 | 735 automorphisms, 21 selected lifts in 3 chains outside both old classes | No asymptotic invariant found |

Best established results are the written restricted-class theorems and exact
lifting criterion, not the latest solver incumbent. No unrestricted density
bound improved, no epsilon construction, no prize claim. The plateau warrants
changing mechanism rather than extending the same finite search indefinitely.

Open sufficient route: construct a coherent sequence of gluing automorphisms
whose normalized intersection matching deficits have positive limiting upper
mean. Intersections must retain macroscopic relative degree heterogeneity;
the new-coordinate reflection and automorphisms stabilizing an inherited
perfect matching cannot deliver it. Alternatively, derive a general upper
bound that removes all template restrictions. Neither route was achieved.

All published files were reviewed as research notes. No external human
peer-review, Lean proof or novelty certification is represented by local checks.
