# Exact transfer when enlarging the covering prefix

`extend_checkpoint.py` is separate from the frozen running scanner. It does not recompute the certified lower rows. It rebuilds only the exact factor partition and stable-ID history on a larger covering word, then transfers the last two residue rows from common prefix positions.

Suppose the old checkpoint is at row R>=2, all its residues through R were nonzero, and its prefix contains every length2R−1 factor of the infinite word. The old prefix is an actual prefix of the new word. Build the new suffix array/LCP and apply only the split events through R; this is the same partition operation as the scanner, without any condensation arithmetic.

For every old valid position k (k+2R−2<oldM), its old and new current labels identify the same length2R−1 word. Therefore

    newPrev[newLabel(k)] = oldPrev[oldLabel(k)]

is the correct row-R residue. If several old positions assign the same new ID, the code asserts agreement. Every new active current class has an old position, because the old prefix covers the **entire** row-R language. The code also checks that all new active classes were assigned.

For row R−1, take historical IDs with the parent/birth lookup:

    newPP[newAncestor(newLabel(k),R−1)]
      = oldPP[oldAncestor(oldLabel(k),R−1)].

This covers every needed historical class too. Every length2R−3 factor in an infinite right-sided word has a two-letter right extension, which is a length2R−1 factor. The old cover contains that extension at a valid old position. Hence iterating old valid row-R positions already supplies every row-(R−1) language class. Duplicate assignments and completeness are explicitly checked.

The rebuilt current class count equals the old class count: active classes represent the same complete language, and each word has exactly2R−2 inactive short suffixes. The cumulative number of distinct-factor residues remains unchanged. The new spare output buffer is zeroed and not claimed to contain any historical residue row; only `pp` and `prev` are inputs to the next condensation step.

To control memory, the new suffix array is prepared before loading the old large state. Only old labels, parents, births and two residue rows are read for transfer. The large old suffix array and old spare buffer are unnecessary. Both preparation and final transfer are checked against the512MiB process peak limit.

The extension metadata records the old checkpoint's streamed SHA256, old row/target, number of checked positions, transferred classes, partition relabellings, new cover hash and the extension source hash. The normal campaign loader can then resume the enlarged target with unchanged frozen scanner source.

The accepted source checkpoints are specifically M61 campaign checkpoints. The extender explicitly rejects another modulus. The frozen live campaign's own loader was written for those checkpoints only; a future source revision should enforce the same explicit modulus guard before offering generic checkpoint-loading helpers. No current checkpoint uses another modulus.

The first small regression transfers row48 from a target64 cover to a target128 cover. Its rebuilt partition agrees exactly with a fresh partition; all subsequent M61 rows through128 agree with positional condensation, and the final row agrees with an uninterrupted scan. This is a tested extension mechanism, **not** a claim that the actual large65536→131072 transfer has been run or fits memory; the latter must be measured before launch.

`prepare_cover.py` separately prepared the131072 cover, without computing any determinants. It uses int32 ranks and releases sorting temporaries earlier, keeping the measured preparation peak at270.7MiB for6553600 suffixes. Its exact suffix order was checked against the original implementation on4766 small suffixes. `prepared-131072.npz` can be supplied to the extender with `--prepared`; source hashes, target, archive SHA256 and word hash are checked before use. This avoids repeating the measured66.69s preparation. The larger partition-transfer memory remains to be measured after the active65536 campaign finishes.
