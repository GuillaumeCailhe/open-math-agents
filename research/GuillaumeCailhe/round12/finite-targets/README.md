# Small-prize audit: no cash result

Checked 12 December 2026. This branch found no new solution, counterexample, new unitary perfect number, or earned prize. Its useful result is a verified distinction between several mathematical targets and the advertised historical rewards, plus a tiny exact arithmetic baseline. No upstream submission or external contact was made.

| Target | What the cited reward actually requires | Decision |
|---|---|---|
| Erdős #1052, $10 historical | Settle finiteness of unitary perfect numbers. The registry reports only ten cents per new example. | Reject as a quick finite-search route to $10. |
| Erdős #32, $50 historical | Registry attributes the reward specifically to achieving O(log N) for an additive complement to the primes. LTS's main target asks only o((log N)^2). | Solving the displayed weaker target does not, by itself, establish the stronger rewarded statement. Do not promise $50 for that target without further evidence. |
| Erdős #470 part i, $10 historical | Existence of an odd weird number (a finite positive witness would suffice). | Genuine finite-witness possibility, but no easy scan: Fang already excludes n<10^21. No redundant scan launched. |
| Erdős #470 part ii | Infinitely many primitive weird numbers. LTS displays $10, but its linked registry explicitly associates that amount with the odd-existence question. | Reward for this separate infinitude question remains unverified. |
| Erdős #661, $50 historical | An asymptotic improvement for cross-distances of two planar point sets. | A finite configuration alone does not establish the target. |

These are scope discrepancies or missing evidence, not allegations about a payer's intentions. In particular, an additional theorem might connect a weaker result to a rewarded one; no such connection was proved here.

The current [Combinatorics Foundation policy](https://www.combinatoricsfoundation.org/erd%C5%91s-problems) requires documentation in an Erdős publication, community acceptance and publication in a reputable peer-reviewed mathematical journal. Awards are discretionary. Its AI policy distinguishes the human share of the contribution. A checked Lean file or GitHub PR alone is not a cash entitlement. For the small offers here, the original Erdős prize announcement has not been independently located; Guy's reported offer is therefore not promoted to a fully verified guaranteed payment.

## Actual bounded work

Two different approaches were completed for #1052:

1. Exact arithmetic validation: all five known examples verified by prime factorization and by enumeration of their unitary-divisor subsets; an independent gcd/divisor-pair implementation agrees on all 5000 integers from 1 to 5000.
2. A size-independent factorization argument classifies all examples with at most three distinct prime factors as 6,60,90. [PROOF.md](PROOF.md) gives the argument and states its prior-art limitation. This elementary special case is already implied by known stronger results.

Run `python verify_unitary.py`. The checker uses only the Python standard library, integer arithmetic, and no network. `checks.json` records the executed result. Its bounded 1..5000 cross-check is a verifier test, not a search campaign and not an improved exclusion bound. Wall's 1975 paper already establishes a vastly larger exclusion interval between the fourth and fifth examples. No large Shallit, #86, or HP-folding run was repeated.

Baseline = the five known unitary perfect numbers. Best = unchanged. Last = exact PASS; zero new examples; zero prize claims. The branch is stopped because neither a new finite witness nor an unverified payment assumption should be represented as easy income.

## Sources checked

* [Current LTS #32 target](https://lefttosolve.com/p/Erdos32.erdos_32) versus [registry #32 reward scope](https://www.erdosproblems.com/32).
* [Current LTS #470 part ii](https://lefttosolve.com/p/Erdos470.erdos_470.parts.ii) versus [registry #470 reward scope](https://www.erdosproblems.com/470).
* [Registry #1052](https://www.erdosproblems.com/1052), explicitly separating the finiteness offer from the ten-cent example offer.
* W. Fang, [*Searching on the boundary of abundance for odd weird numbers*](https://arxiv.org/html/2207.12906), Theorems 1.1–1.2. These are literature results, not reproduced here.
* C.R. Wall, [*The fifth unitary perfect number*](https://doi.org/10.4153/CMB-1975-021-9), pp.115–116, primary source for the existing examples and preceding exclusion results.

The Erdős registry was available through search-index text; direct fetching was blocked by robots.txt. LTS pages, Foundation policy and Fang/Wall primary papers were opened directly. Search-index timestamps should not be mistaken for a guarantee that no later solution exists. `sources.json` preserves this distinction.
