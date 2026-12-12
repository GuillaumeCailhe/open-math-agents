# Independent review: stable IDs and larger-cover transfer

12 December 2026. Verdict: **no mathematical or transfer-indexing gap found** in the reviewed implementation. The limited independent tests below passed. This is not a replay of the large determinant campaign, a validation of its eventual completion, or a proof of Shallit's infinite-order conjecture.

Reviewed sources: the companion `factor-scan/README.md`, `EXTENSION.md`, `factor_scan.py`, `campaign.py`, `extend_checkpoint.py`, and its extension regression script. The live core was read only and not modified. The optional `--prepared` branch was reviewed statically; this audit's test builds the small factor partitions normally rather than loading a prepared archive.

## Stable IDs really preserve historical classes

At row r the class key is the exact factor of length2r−1. Shorter suffixes are inactive singleton classes. A new row refines each old class by all of its newly activated suffix-array cuts at once. The largest child retains the old ID; every other child receives a fresh ID whose parent is the old ID and whose birth is r. Because all cuts of that old class are processed together, no parent and child have the same birth row. Following parent pointers while birth exceeds a historical row h therefore terminates, with strictly decreasing births.

The subtlety is that a retained ID now names only one child, whereas its previous-row residue slot still represents the entire class before splitting. This is correct, not stale-data corruption: lookup first chooses the historical ID, and then the matching historical **buffer**. Newly born children use their parent's old slot. Retained children use their own old slot. The current output is in a different buffer and cannot overwrite an input during the row. Rotation then leaves exactly pp=row−1, prev=row, and an older spare.

This also explains why the parent ID need not currently describe a superset of the new child's positions: after reuse it can describe a sibling largest child. Its value in the earlier buffer nevertheless describes the common parent at the historical row. No assumption that current ID meanings stay unchanged across rows is needed.

The birth threshold b(h)=floor((LCP+1)/2)+1 is correct, since a boundary activates at the first odd factor length2r−1 strictly exceeding its LCP. The prefix-doubling keys and the suffix/LCP construction were already separately tested by the author; this audit did not repeat those tests.

## Why the two-row transfer is complete

Let the checkpoint be at R≥2 with no modular zeros and a prefix containing every length2R−1 factor. The new word extends that same old prefix and has its own exact partition rebuilt through R. At every old valid row-R position, old and new current labels describe the identical word. Copying the old row-R value into the new current class is therefore correct. Repeated assignments must agree, and the program checks this.

For row R−1, both labels must first be mapped through their own histories. There is no reason for old and new IDs to agree numerically: larger occurrence counts can change which child is largest. The code correctly transfers via shared positions, not by ID number.

Only row-R-valid old positions are traversed. This still supplies every row-(R−1) class: any length2R−3 factor in the infinite right-sided word has a two-letter right extension; the old prefix already contains that length2R−1 extension at a valid row-R position. This includes the two boundary positions that are valid only at row R−1. Their shorter factors need not be copied at those particular occurrences; their classes are filled from other occurrences. The explicit post-transfer completeness check also verifies them.

The total class-count equality used by the code is justified. Both covers contain the same full row-R factor language, and both have exactly2R−2 inactive shorter suffixes, each an isolated class. Stable-ID allocation adds one ID for every split and never leaves a deleted class, so the number of allocated IDs equals the number of current classes. Since the old word is a prefix of the new word, equal current counts also guard against a lost old-language class after excluding the identical number of inactive suffixes.

Clearing the four seed entries of the new `prev` buffer is necessary and is present. Otherwise the nonzero-assignment sentinel could confuse row-one seeds with row-R data. New `pp` starts zero; unused old slots are never valid inputs. The spare output buffer needs no historical row R−2: the next row uses prev=R and pp=R−1, then rotates as usual. Cumulative distinct-factor residue counts remain unchanged because the complete factor language at every earlier row is already covered as well.

## Independent test design

`verify_history_transfer.py` tests the actual `refine_only` and `transfer` routines, but its reference is literal factor bytes, not the source's suffix ranks, a hash, or another condensation recurrence.

For every tested final row R it reconstructs every historical partition h=1,...,R by following the actual parent pointers, then checks both directions of the equality relation against direct length2h−1 factors at every position. Inactive short suffixes are checked as separate classes. It additionally checks that every parent birth is strictly smaller.

To test transfer values without equal determinants masking a wrong class, every distinct word is assigned a unique positive synthetic value, with a separate row tag. Unused old residue slots deliberately contain poison−1. The transfer must recover those exact per-word values at **every** new valid row-R and row-(R−1) position. This exercises the retained-ID case, newly born IDs, both histories, and the extra historical boundary positions. No numerical determinant arithmetic is involved in this test.

Seven cases passed: old target32 extended to64 at rows2,3,8,15,16,31, and old target64 extended to128 at row48. Totals are820800 historical position checks and50750 synthetic-value checks. The latest run took4.765s, one CPU at BelowNormal. Newborn IDs are present in every tested transfer row, so historical lookup is actually exercised rather than bypassed.

The JSON records source hashes at import and AST hashes for ancestor/refine_only/transfer, checking that these kernels did not change during the test. Caches are confined to this audit directory and no live source file or checkpoint is written.

## Prepared archives and limits

The new prepared-cache loader checks the archive's streamed SHA256, target order, frozen core source hashes, cover length and word SHA256 before using its arrays. Once the same correct word/SA/LCP/events/offsets are supplied, the transfer proof is unchanged. This audit did not independently verify the large prepared suffix array or run the actual65536→131072 transfer. Memory fit remains a measurement required before continuing that larger campaign; the code checks process peak working set after preparation and transfer.

The checkpoint contract is the author's fixed-M61 campaign, stopped only at a completed nonzero row with matching source hashes. Arbitrary edited checkpoints, incorrect prepared archives, or a different modulus do not inherit correctness from these tests. Metadata and hashes record provenance; they do not turn a numerical computation into a formal proof object.

## Reproduction

With the scanner dependencies available, run:

    python verify_history_transfer.py --source path/to/factor-scan

The default also supports an audit subdirectory next to `factor_scan.py`, or the original sibling `factor-scan/` layout. This test deliberately avoids rerunning the author's suffix-array, LCP, Bareiss, modular multiplication and full positional-condensation suites. Its independent contribution is the historical-class and cross-cover transfer check.

Baseline: static proof review. Best/latest: the same proof review plus all seven collision-free transfer tests passed. No core correction was required, and no conclusion beyond the stated finite software invariants is claimed.
