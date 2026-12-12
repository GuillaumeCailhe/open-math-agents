# Independent audit of exact factor-class condensation

Verdict: **PASS for the stated target word, prime M61, finite-order campaign and trusted self-produced checkpoints**, subject to completion of the actual campaign. No infinite-order result or prize solution follows. No source, cache, checkpoint or result in the live factor-scan directory was modified by this review. The script loads source in memory, changing only Numba cache=True to cache=False, and writes exclusively here.

Audited source SHA256:

- factor_scan.py: `4760176323d661e64ee6e698a7dff09884fae838e707ae811035873d0450443a`
- campaign.py: `d14622506244c8d1469947b330cd49f2c726e9a3546b65c1d1328817fd7f139a`

## Partition and expiration proof

At row n the relevant factor length is ell=2n−1. In suffix-array order, suffixes sharing this prefix form one interval, and exactly the adjacent boundaries whose LCP is less than ell separate these intervals. A boundary with LCP h first activates at n=floor((h+1)/2)+1, the formula used by events(). LCP zero boundaries are present already in the initial one-letter classes. Integer prefix doubling uses a sentinel rank zero and positive suffix ranks; pair keys are injective because the second rank is at most m and the radix is m+1. There are no factor hashes.

All boundaries of one old interval are contiguous in sorted boundary order and processed as one group before labels in that interval change. Each cut creates exactly one additional interval. Retaining the ID of a globally largest child changes no equality class: every other child receives a fresh ID, and all its positions are relabelled. Thus 4 plus the number of activated boundaries is sufficient capacity for this word, which contains all four symbols.

An expired suffix with fewer than ell letters cannot share an ell-prefix class with any valid suffix: their LCP is bounded by the expired suffix's length and hence their separating boundary has already activated. Consequently choosing the first suffix-array representative of each class and skipping it if it is too short cannot skip a valid factor. An inactive suffix never becomes valid again as n increases. Initializer assumptions are specific: symbols 1..4, all four present. This is not an arbitrary-alphabet public API.

## Ancestry and condensation proof

A fresh child's parent is its old class and its birth row is the current row. The retained ID keeps the prior row's residue. Because all children are split together, no same-row parent chain is introduced. Following parents while birth exceeds r therefore returns exactly the class which contained that position at row r, even when some IDs have repeatedly been retained as largest children. An old ID represents its retained descendant now but still indexes the old class's value in older row buffers; no residue lookup confuses these time levels. At most two birth edges are needed to go back two rows.

For H_n(k)=det(a[k+i+j])_{0<=i,j<n}, Desnanot–Jacobi gives

`H_n(k) H_(n−2)(k+2) = H_(n−1)(k) H_(n−1)(k+2) − H_(n−1)(k+1)^2`.

The code uses the three row n−1 ancestors at k,k+1,k+2 and, crucially, the row n−2 ancestor at **k+2** for pp. Row 2 has denominator H_0=1. These factors depend only on substrings of the current factor, so any representative suffices. Only nonzero prior rows may be inverted. The scanner stops on the first modular zero, and a zero checkpoint is prohibited from resuming. Batch inversion is valid over the prime field when all denominators are nonzero. The known M61 backend and prime were independently audited earlier; this review additionally checks its outputs by ordinary Python-integer Gaussian elimination.

No stale array cell is needed: a valid row n substring belongs to a valid class at both preceding rows, whose residue was computed then. Newly allocated IDs are mapped to these older IDs through ancestry until their first computed value exists.

## All shifts and checkpoint scope

The nine legal bigrams are certified by closure of the letter images and the boundary map (x,y)→(last(mu(x)),first(mu(y))); all occur in the 25-letter prefix. For L=2^t, any factor of length at most L+1 lies in two adjacent aligned L-blocks, and therefore occurs in mu^t of one of those bigrams. Hence the first 25L letters contain every such factor. With L>=2N−2, every length 2n−1 factor for n<=N is covered. One nonzero modular determinant for each factor implies nonzero integer determinant at every shift, but only through finite N. This bridges the finite prefix to all shifts; it does not bridge finite orders to infinitely many orders.

Checkpoint files preserve every partition, ancestry and residue buffer plus source hashes. Restoring requires unchanged source hashes and no recorded zero. Chunk endpoints do not affect the row invariant. The audit saves and restores its own small checkpoint, then compares every state array after completion with a fresh uninterrupted run. The loader assumes a trusted intact checkpoint; it does not validate hostile modifications of metadata or every array. That is an operational limit, not a mathematical gap for the campaign's own files.

Production parameters N=65536 and M61 avoid unrelated CLI edge cases (order 1 can leave campaign progress undefined; arbitrary composite or large non-M61 moduli are outside the proven arithmetic contract). None requires modifying the live run. The live result must be read only once it actually completes; intermediate progress is not completion evidence.

## Independent finite tests

See audit.py and audit-result.json. Tests include 128 exhaustive binary tails after an initial full alphabet, 100 random four-symbol words, deliberately periodic words and the target fixed point: 248 words, 8,193 suffixes, 131,696 position/partition checks and synthetic recurrences, 134,014 expired-class checks, and 13,910 independent Gaussian determinant checks. Gaussian checks include the stopping zero row; no modular zero is declared an integer zero.

Synthetic previous rows are freshly assigned nonzero class values to exercise deep partition/ancestry paths past zeros in periodic words. Expected formulas use saved POSITION labels from the preceding two rows, never ancestor(). Structural forced numerator zeros are handled explicitly in this synthetic harness; its artificial continuation is not claimed to be a valid continuation of real determinant condensation. Real determinant tests always stop at the first zero. All-shifts coverage follows the proof above, not random testing.
