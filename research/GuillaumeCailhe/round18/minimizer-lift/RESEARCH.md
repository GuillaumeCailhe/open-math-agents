# Biology revisit — current frontier and a precise obstruction

13 December 2026 (Bangkok). Abstract finite words/graphs only. No biological experiments, organism manipulation, clinical advice, external contact or submission. Earlier RNA PR332, DNA searches and the 1-Dollo audit credited to PR340 remain untouched.

## Money and current status

The current [biology catalogue](https://lefttosolve.com/biology) lists 49 problems. The [prize page](https://lefttosolve.com/prizes) distinguishes third-party awards and lists Clay, Erdős, Beal and Collatz offers; it does not provide a monetary award for the two biology problems examined here. The current minimizer JSON says “full prize” but gives no amount, payer, financial terms or payout mechanism. This wording is not evidence of a cash bounty. **No biology cash offer was verified; amount and payment eligibility remain unknown, and gains are zero.** No reservation-gated bounty implementation was undertaken.

Two approachable mathematical fronts were checked against current PR metadata rather than treated as untouched:

1. **Forward sampling schemes**: explicit finite lookup tables and exact charge counts. The catalogue's smallest cases (3,4) and (4,5) already have claims in PR26/41/96/293, among others. PR293 by **bigdegenenergy**, pinned at `0b3d8483e92d08c48053bdbc0b9ce4dabeb0e160`, gives a binary-seed alphabet-lifting construction. Its README already supplies the arbitrary-alphabet lifting mechanism; it is not our discovery. The original lower bound and conjecture are due to [Kille et al., Bioinformatics 41(1), btae736](https://academic.oup.com/bioinformatics/article/41/1/btae736/7922553).
2. **CTLN target-free cliques**: exact linear systems and Hurwitz certificates. The stale catalogue question is substantially advanced by current claims: [PR138](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/138) and [PR222](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/222) claim minimum nine at standard parameters; PR63 and others claim minimum six across all legal parameters. These are reported claims, not independently endorsed proofs. Repeating their finite searches is not justified here.

Current problem files and query results are saved alongside this note. Their presence in an open PR does not establish acceptance or cash entitlement.

## Result: the same alphabet lift cannot solve (w,k)=(3,7)

This is a proved obstruction to a specified construction, **not** a counterexample to the optimal-forward-scheme conjecture, not an improved density record, and not a claim of literature priority.

Fix q >= 3, let the new symbol be c=q-1, and retain 0 as distinguished old symbol. Let f be any old (3,7)-forward scheme on q-1 symbols. Consider any proposed lift F on length-nine windows with the following property:

- outside windows composed entirely of {0,c}, F(u)=f(pi(u)), where pi replaces c by 0 and fixes old symbols;
- on the exceptional {0,c} windows, F may be assigned arbitrarily.

This is the lifting rule used by PR293, now attempted at (3,7). Assume F itself is a valid forward scheme. Then

    density(F) >= g_q(3,7) + 6(q-2)/q^10.

In particular, for the four-symbol alphabet,

    density(F) >= 209723/524288 > 209717/524288 = g_4(3,7).

### Proof

For each old nonzero symbol B, form cyclic contexts of length ten alternating B with five symbols in {0,c}, using a nonconstant binary pattern in those five slots. There are 2*(2^5-2)=60 distinct contexts for each B, including the two orientations. Since five is prime, a nonconstant five-slot pattern has no proper rotational period. Hence these contexts form exactly six orbits of size ten. Different B give disjoint orbits.

Every length-nine window in these contexts contains B. Consequently no exceptional rule is ever used. Projection pi produces the period-two context B0B0B0B0B0. The lifted offset sequence around every length-ten orbit is therefore (a,b,a,b,...,a,b), where a and b are the old scheme's values on the two projected windows.

Each of the two transition types occurs five times. At most one type is uncharged: both a=b+1 and b=a+1 cannot hold over integers. Thus every such orbit has at least five charges, irrespective of the exceptional-window rule or the old scheme's other values.

For a general period-p rotation orbit, an uncharged transition lowers the offset by one. Offsets lie in {0,1,2}, so three consecutive uncharged transitions are impossible. Every orbit therefore has at least ceil(p/3) charges. Summing these orbit minima gives the necklace lower count of Kille et al. Our six(q-2) identified length-ten orbits each exceed their minimum four by at least one, proving the displayed global inequality.

The obstruction is intrinsic to projecting a primitive length-ten orbit to period two. It cannot be repaired merely by choosing a better binary seed or changing values on the exceptional two-symbol windows. A successful construction at (3,7) must change some nonexceptional windows as well, or use a different mechanism.

## Exact check and limits

Run `python check_lift_obstruction.py`. The independent standard-library checker enumerates the context families, canonical rotation orbits and projected windows; tests all seven forward-compatible offset pairs; recomputes the necklace count using primitive-word recursion; and checks q=3,4,5. No reference implementation is imported or executed. Results are in `checks.json`.

For q=4 it finds 120 contexts, 12 length-ten orbits, minimum five charges versus the orbital lower bound four, necklace lower count 419434, and forced lifted count at least 419446 out of 1048576. This is a small exact obstruction rather than a large simulation. The general proof above covers every q>=3. It does not show a best attainable count for this lifting class or exclude other schemes attaining g_q.

## Next meaningful experiment

If further search is authorized, encode the full (3,7) table with constraints repairing at least one transition on every identified orbit; do not freeze all nonexceptional windows to the projected seed. First inspect all twelve minimizer PR contents for an existing (3,7) construction before running any solver. That full frontier check and search were not performed in this bounded revisit. No novelty or payout should be inferred.
