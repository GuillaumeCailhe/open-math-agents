# Cycle19 — forward sampling at (w,k)=(3,13)

13 December 2026, Bangkok. This is abstract word combinatorics. No organism, biological experiment, external submission, account or reservation was involved. No cash offer was verified for this target; money earned is zero.

## Frontier read before computation

All twelve currently matching minimizer PRs were inspected at their current head SHAs, including their relevant README and claim files. `frontier-summary.json` records the pins. The searched source is [the biology repository PR search](https://github.com/lefttosolve-bio/left-to-solve-biology/pulls?q=is%3Apr+minimizer). This bounds the scope of the frontier check; it is not a literature-wide completeness claim.

| Pair (w,k) | Existing claim |
|---|---|
| (3,4) | PR3 (closed), PR26, PR293 |
| (4,5) | PR41, PR96 |
| (3,7) | PR44 |
| (5,6) | PR45 |
| (6,7) | PR46 |
| (3,10) | PR83 |
| (4,9) | PR84 |
| (7,8) | PR107 |

PR175 is closed and has only a generic [1,1] enclosure note for this target, not a useful construction. The other entries are claims in PRs, not declarations of independent acceptance.

In particular, [PR44](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/44), pinned at `a600ea2492f598c704373cbb6f18e8b554e79c63`. Its README already repairs the periodic-mask defect at (3,7): 1,284 changed entries, 419,434 charges, table SHA `c352d43c1f3b48095c0c3a48fd0eec14c2f5944dc42690aa669823d6ae513a7b`. The cycle18 lift obstruction therefore identifies an already repaired mechanism, not an unsolved (3,7) case.

The next tested pair was (3,13), context length N=16, absent from those twelve PR claims. A targeted literature search found no explicit result for this pair, but that does not establish a new world record. The original lower bound and conjecture are due to [Kille et al., Bioinformatics btae736](https://academic.oup.com/bioinformatics/article/41/1/btae736/7922553). The primary author discussion [Optimal sampling schemes for w=2 and odd k](https://curiouscoding.nl/posts/optimal-sampling/) concerns a different parameter family. The money interpretation remains as in cycle18: the word “prize” in the problem text has no verified monetary sponsor or amount.

## Candidate and measured iterations

For a fifteen-letter window u, let a=min(u), and encode the indicator u_j=a as a fifteen-bit integer M, most significant position first. Return byte h[M] from `candidate-table.bin`. The 32,768 bytes are the complete deterministic rule. The table preserves h[100...0]=0 and h[000...1]=2.

The initial rule was derived from the binary ten-mer ORDER of [PR83](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/83), author **sobrien032**, commit `22f9bde41491c01c56b8007098ff8c4aeacbef8f`. To rank a thirteen-bit word x, use the tuple (old_rank[x>>3], -(x & 7)); in each fifteen-bit window choose the leftmost least-ranked thirteen-mer. This baseline is our extension of that existing order, not the original PR83 construction or a literature baseline.

| Variant | Exact charged count / 4^16 | Density |
|---|---:|---:|
| Derived baseline | 1,688,307,856 | 105519241/268435456 |
| Single-window legal moves, 100 seconds | 1,633,231,130 | 816615565/2147483648 |
| Neighbor-pair moves, 60 seconds; final/best | **1,622,832,670** | **811416335/2147483648** |
| Simple leftmost-minimum position modulo3 | 1,867,226,536 | 233403317/536870912 |
| Universal necklace lower bound | 1,610,612,770 | 805306385/2147483648 |

The best candidate improves our derived baseline by 65,475,186 charges. It remains 12,219,900 charges above the universal bound and is not an optimal scheme. Its SHA-256 is `be0ff4e8d4c5f415761d8a0b28e473b6aff8cdc0907aad84638648e0ad5fe91a`. `claim.json` pins its bytes and count and explicitly disclaims optimality and a literature record. The last single-move iterate was slightly worse than its retained best; the pair-move final equals its best. Logs keep those distinctions.

## Why the exact verification covers all 4^16 contexts

Let h be a binary rule of length N-1 taking offsets in {0,...,w-1}. Suppose (i) h is forward on every binary context of length N, (ii) h[10...0]=0 and h[00...01]=w-1. The least-letter-mask lift is then forward over every finite ordered alphabet.

Indeed, on a context with at least two occurrences of its global minimum, both windows contain that minimum, and the binary forward condition applies to its mask. If the unique minimum is internal, it is still in both windows. If it is the first letter, the prefix offset is0, so the transition is always forward and charged whatever the suffix does. If it is the last letter, the suffix offset is w-1, with the same conclusion. The corresponding binary transition has exactly the same charge status because h's singleton endpoint values are0 and w-1. Thus the actual charge indicator equals the binary-mask charge indicator even when one window changes its minimum.

For a nonempty mask of length N containing s marked positions, the number of q-ary contexts having precisely this global-minimum mask is

    W_s(q) = sum_{t=0}^{q-1} t^(N-s),

where 0^0=1. Choose the minimum a; every other position can independently be any of the q-1-a larger letters. Summing gives W_s. These classes partition all q^N contexts: summing their sizes gives the telescoping identity sum_t[(t+1)^N-t^N]=q^N.

Therefore the exact charge count is the sum over nonempty binary masks of W_s(q) times the binary charge indicator. `verify_mask.py` implements this independently of the search by rotation-orbit enumeration, checks the binary inequalities and endpoint values, verifies total weight 4^16, and compares the count and SHA against `claim.json`. It does not enumerate four billion DNA contexts and does not claim to satisfy the hosted checker automatically. Acceptance of this compressed proof/certificate under that contract would require maintainer review.

## A proved barrier for the whole least-letter-mask family

More generally allow a separate table h_a for each possible minimum letter a, and impose no singleton endpoint normalization. Assume only that the resulting q-ary rule is forward. Then its charge count is at least

    B(q,w,N) = sum over nonempty binary rotation orbits O
               W_s(q) * ceil(|O|/w),

where s is the number of marked bits in a length-N representative. This statement is a class restriction, not a claim about all forward rules.

If s>=2, every window sees the same global minimum, so offsets depend only on that minimum and the rotating mask. They repeat with the mask's least period p=|O|. A period-p cycle needs at least ceil(p/w) charges: each uncharged transition lowers the offset by one, hence there cannot be w consecutive uncharged transitions. Every filling of the unmarked positions shares these offsets. Summing over minima gives the displayed contribution W_s ceil(p/w).

If s=1, the mask period is N but one window can change its minimum. Every actual context nevertheless has a unique minimum and hence least period N. The q-ary forward condition itself gives at least ceil(N/w) charges per actual rotation orbit. There are W_1 such actual orbits for the single mask orbit, producing the same lower contribution. This handles the case in which the direct mask-charge identity need not hold. For s=N the words are constant and the contribution is q.

For (q,w,N)=(4,3,16), exact orbit counting gives

    B = 1,610,885,670 > 1,610,612,770,

an excess of **272,900 charges** over the universal necklace bound. Consequently **no rule depending only on the minimum letter and its occurrence mask can attain the conjectured bound at (3,13)**. Changing the binary seed, or allowing different tables for different minimum letters, does not remove this barrier. This does not refute the general conjecture: a successful optimal scheme must use additional letter information, as PR44/107 already do in other cases. No literature-priority claim is made for this barrier.

## Reproduction and limits

Run `python verify_mask.py` (standard library). It independently checks 4,115 nonempty binary mask orbits representing all 4,294,967,296 DNA contexts by the proved partition. Six direct q-ary enumerations at smaller N/q agree with aggregation. Search scripts never import or execute the downloaded PR code; only the literal ORDER was parsed via ast.literal_eval. The searches attempted BelowNormal priority and one-CPU affinity with an initially unchecked Windows ctypes call; successful scheduling during those completed searches was not independently established. The final verifier and reproduction scripts now use checked HANDLE-safe calls in windows_priority.py. Seeds and measured wall times are in the two result JSONs.

The searches are bounded heuristics, not exhaustive optimization. The improved table does not meet the exact-attainment contract and must not be submitted as solving the target. No hosted run, PR, payment or new-record validation occurred. The useful next construction must distinguish fillings hidden by the same periodic minimum mask; further tuning inside this mask-only class cannot reach the universal bound.
