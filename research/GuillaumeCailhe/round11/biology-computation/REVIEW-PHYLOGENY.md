# Independent review of the 1-Dollo audit

Reviewed the complete `../biology-theory/RESEARCH.md`, especially sections3-5, and read checker.py in full. No author files were modified and no duplicate run was made. The author subsequently clarified that the stated efficient closure bound uses a work-list implementation; the small independent checker uses repeated snapshots instead.

Verdict: PASS for the explicitly defined paired-clade/event-tree model. This is a review of the credited PR340 mechanism, not a new competing polynomial-time claim or a Lean proof. Its compatibility with any more restrictive formal phylogeny convention remains a separate obligation.

## Model and forcing

A gain clade A and its optional loss clade B give the support A minus B, with B subset A. A jointly laminar family extends to a taxon hierarchy by adding the universe and singletons. Identical clades for different characters can carry ordered distinct events. A root stem permits an all-taxa gain; stems/unary events/mutation-free edges are explicitly allowed. Empty supports can be omitted for at-most-one-gain feasibility or realized by a gain/loss pair on the unobserved stem under the stated alternative convention. The proof correctly flags that these conventions need to match a final formal statement.

If a required D crosses a support S, any gain A=S union B meets D and has points outside D. Laminarity forces D subset A. Hence D minus S lies in B. Since B meets D but omits D intersect S, laminarity forces B subset D; therefore B=D minus S and A=D union S. This validates every closure insertion and the necessary direction of the extension theorem.

## Closure sufficiency

After successful closure, adding the universe and singletons preserves laminarity and creates no new crossing with a support. A support crossing a hierarchy member has a valid gain/loss pair already in the hierarchy. A support equal to a member is realized without loss.

Every remaining support S is a union of whole maximal proper children of its smallest containing hierarchy node W. A child meeting S must be contained in S: otherwise it crosses S or contradicts the minimality of W. Restricting ONE unconstrained witness to one representative per child preserves laminarity and the gain-minus-loss identities. Expanding representatives back to full child blocks therefore realizes all supports assigned to W simultaneously.

Supports assigned to distinct nodes remain compatible. Events at an upper node are unions of its whole children and hence contain or avoid an entire lower node; disjoint nodes are immediate. This also proves compatibility with all prescribed/forced hierarchy members. Thus the sufficient direction is constructive and not an independence assumption.

## Greedy recognition

Hypergraph components use all remaining support sets and active required clades. Every hyperedge belongs to one component, so witness restriction to components and disjoint union give feasibility decomposition. Dropping a prescribed clade equal to the full current component is reversible: later clades remain within that component, and it can be restored as a universal clade during reconstruction.

For a feasible nonempty component W not itself prescribed, maximal witness clades partition W. Each support and prescription lies in one maximal clade. More than one would disconnect the hypergraph; hence one maximal clade is W. It cannot be a proper loss clade for a nonempty support, so it must be the gain of some character, whose loss is W minus S.

At least that character passes the closure test. Moreover ANY passing candidate is safe on a feasible instance, by the proved extension theorem: an unconstrained witness exists, and successful closure supplies one compatible with the proposed loss. It is not necessary that this witness already use W as that character's gain. Forgetting the character leaves a feasible smaller problem; conversely restore it with universal gain W and the prescribed loss. This yields sound reconstruction and a completeness invariant without backtracking or a circular feasibility oracle.

## Complexity and checker

A successful laminar closure has at most2n-1 distinct nonempty clades. Process each newly inserted clade once in a work-list, test it against m supports, and compare new sets against the O(n) existing ones. With explicit n-element set operations the stated coarse O(n³m) bound per closure is safe. There are O(m²) candidate calls, giving O(n³m³), with at most O(m) active-clade additions/removals under the stated initial-prescription bound. The independent checker is a simpler repeated-snapshot implementation and is not claimed to attain that exact work-list bound.

The oracle enumerates all loss subsets of the complement of each support and tests the full gain/loss family directly, without the closure rule. Its bitmask subset enumeration is exhaustive. The separate recognizer only persists the selected loss, not every temporary closure set, matching the proof's active-clade accounting. The explicit hierarchy reconstruction correctly traces gains/losses for each character and the initially active prescribed characters. Duplicate supports can share clades while retaining distinct event labels; the finite suite itself uses distinct support families as documented.

I found no discrepancy in these implementations or in the reported bounded test scope. The10956 finite instances do not establish the all-dimension theorem by extrapolation; the proof above is what supports that conclusion. Credit to PR340, absence of a new priority claim, and the outstanding Lean/model-convention work are stated appropriately.
