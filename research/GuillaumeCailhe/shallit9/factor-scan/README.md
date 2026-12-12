# Exact condensation by factor classes

This implementation computes one modular Hankel determinant per distinct factor, rather than once per occurrence in a covering prefix. It is an optimization of a finite certificate, not an all-orders proof of Shallit9. A modular zero is only a candidate; the run stops before using it as a denominator.

The word is the fixed point of 1→12,2→23,3→14,4→32. For order n, D(k,n) depends only on the factor of length2n−1 at k. The implementation uses an exact suffix array and LCP array; no factor equality is inferred from a probabilistic hash.

## Why the compression is exact

1. Prefix-doubling sorts suffixes by exact integer pairs of ranks, with a distinct zero sentinel for missing characters. Once all ranks differ, this is the suffix order. Kasai's algorithm then obtains the exact adjacent longest-common-prefix lengths.
2. At factor lengthℓ, suffix-array intervals separated by LCP<ℓ are exactly the equality classes of lengthℓ factors. A suffix shorter thanℓ is an isolated inactive singleton. Thus active classes have representatives whose whole factor fits in the prefix.
3. At row n,ℓ=2n−1. An SA boundary of LCP h first activates at row floor((h+1)/2)+1. All cuts belonging to one old class at a row are processed together. The largest child keeps the old ID; other children get new IDs pointing to the old ID, with birth=current row. The position-label array is changed only on those smaller children.
4. Every relabelled position enters a class at most half as large. Hence the total number of position relabellings is at most M floor(log2 M). The number of IDs is exactly four plus the number of activated SA boundaries, rather than the prefix lengthM.
5. For a current label, following parent pointers while birth exceeds the required historical row recovers its class then. No parent chain has two births in one row, so looking back one/two rows takes at most one/two steps. A retained old ID is deliberately reused: its earlier residue still represents the entire earlier class.
6. Choose any representative k of a current active class. Desnanot–Jacobi gives

       D(k,n) D(k+2,n−2)
         = D(k,n−1)D(k+2,n−1) − D(k+1,n−1)^2.

   The four smaller factors are queried through historical IDs. Their residues are already correct by induction, beginning with D(k,0)=1 and D(k,1)=a(k). All denominators are nonzero until the program's explicit stopping condition. A batch product and one Fermat inversion per row recover the individual inverses. Equal current factors have equal true determinants, so one representative suffices.

The `current` value array is rotated with the two earlier arrays. On a normal checkpoint, `prev` is row n, `pp` is row n−1, and `current` is a spare older buffer. No current-row value overwrites an input used later in that row.

## Coverage of all shifts

The nine legal bigrams are12,14,21,22,23,31,32,41,42. They occur in the first25 letters. They contain all internal image bigrams and are closed under the boundary map (last μ(x), first μ(y)), so no other bigram occurs.

Let L be a power of two with2N−2<=L. Every factor of length at most2N−1<=L+1 crosses at most two length-L substitution blocks, and therefore occurs inside μ^t(xy) for a legal bigramxy. These images all occur in the prefix of length25L. Consequently checking all active factor classes in that prefix through orderN certifies every shift of the infinite word through orderN. No complexity formula p(ℓ) is assumed.

## Arithmetic and provenance

The primary modulus is M61=2^61−1. `mul61` uses the same base-2^31 decomposition as the pre-existing scanner `../hankel_scan.py`, source SHA256

    672cef9e380f104ef4a7096796af75685d5e13fe968cb6545c1f9327e21aa718

Its products and inverses are checked against Python arbitrary-precision integers; Lucas–Lehmer verifies primality. All intermediates fit signed64 bits. In particular the pre-reduction accumulator is less than3*2^61+2^32+1<2^63. A final Mersenne reduction and at most one subtraction give the exact product residue. The 31-bit backend is also retained for comparison.

Numba is loaded read-only from the sibling research vendor directory. This prototype does not execute or import the old scanner. For timing and equivalence checks only, `verify_factor_scan.py` parses its source, extracts the arithmetic and `chunk` functions, and changes only the decorators from cache=True to cache=False. This executes the original kernels without writing caches into the sibling directory. No sibling file is modified.

## Verification and measurements

`python verify_factor_scan.py` passes:

* 494 suffixes and their LCPs against brute sorting/character comparison;
* 28736 position/factor memberships using actual factor bytes;
* 475 independently eliminated integer Bareiss determinants;
* 10000 M61 products, seven inverses, and Lucas–Lehmer;
* complete final-row equality with the original 31-bit/M61 scanners at orders128,512,2048; earlier validation compares all rows against positional condensation.

`python verify_resume.py` adds802944 M61 comparisons over **every** row through128. A row64 checkpoint is saved, reloaded, continued, and every state array matches an uninterrupted fresh scan, including the two residue histories, IDs, parents, births, labels and validation baseline arrays.

Warm single-CPU medians of three runs in the current version are recorded in `verification.json`. For M61 at order2048 (cover102400), there are29345797 distinct-factor residue computations versus205522944 positional computations. The factor scan takes about1.028s plus0.089s preparation; the original kernel takes about3.548s:3.18× including preparation. These are local measurements, not a promised large-run speedup. At order512 the measured total gain is2.41×. JIT compilation is outside those timings.

## Campaign and checkpoints

`campaign.py` fixes one logical CPU, BelowNormal priority, and a512MiB peak-working-set ceiling. It advances in chunks, writes progress JSON, and periodically saves a compressed checkpoint. The running source is hashed and frozen. A checkpoint contains the covering word, suffix array, LCP, boundary events, offsets, label and interval arrays, parent/birth history, residue buffers and metadata. Checkpoint hashes use streamed SHA256.

Example:

    python campaign.py --order 65536 --milestone 32768 --chunk 256 --checkpoint-every 8192 --tag m61-65536

The actual CLI requires spaces after each option name, for example `--order 65536`. The target65536 cover is prepared once;32768 is an independently recomputed certification milestone within that run. Continuing uses the same class state and avoids repeating the lower orders.

Resume with `--resume checkpoint.npz --order 65536` and a tag of choice. Loading rejects changed source hashes or a checkpoint stopped on a modular zero. Extending to a **larger covering prefix** is a separate, now prototyped operation: `extend_checkpoint.py` rebuilds the partition and transfers the two certified rows by exact shared-prefix factor labels. `EXTENSION.md` proves the transfer and describes its small replay test. No large131072 extension has been launched or its memory fit claimed.

At the first8192 milestone the campaign had no zero, had computed469704709 distinct-factor residues, used approximately162MiB RSS and256.7MiB peak, and saved a24.9MB complete checkpoint. The authoritative evolving records are `m61-65536-progress.json`, milestone JSON files, and the final result when present. No65536 result is claimed before that final record exists.

Publication layout: the optional vendor lookup and the original-scanner verifier now point to the parent Shallit folder. Arithmetic function bodies are unchanged; historical run hashes refer to the workspace source. Install the parent requirements in a virtual environment, or its vendor directory, before running these scripts. Checkpoint hashes pin the source of the run that produced them; original large checkpoint archives are retained locally and are not distributed here. The included row32768 JSON is a completed replication milestone, while target65536 remains unfinished in this snapshot.
