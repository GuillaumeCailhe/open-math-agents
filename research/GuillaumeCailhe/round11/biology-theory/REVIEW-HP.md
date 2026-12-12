# Independent review of the abstract HP fold verifier

Reviewed `../biology-computation/verify_fold.py` and ran `review_hp.py` against the version with SHA256 `0787c5bd56012ce163549b1387a4c81ed1a0f3d96aa01bd11f742d6d41f43640`. No code in the author's folder was edited. This review concerns fold validity and contact counting, not benchmark optimality or a new search record.

The current verifier requires two-dimensional points and uses `operator.index`, so malformed floating-point coordinates are rejected rather than silently truncated. It verifies the monomer count, distinct occupied sites, and unit Manhattan backbone steps. The contact loop counts H--H neighboring pairs with i<j and j>=i+2, excluding covalent neighbors and counting each pair once. The reported energy is the negative of this contact count. The reconstructed absolute move string gives an additional geometry consistency check after translation to the origin.

The independent oracle in `review_hp.py` does not repeat the pairwise-distance loop: it maps lattice sites to monomer indices, visits only the right/up grid neighbors, and discards adjacent backbone indices. Its exact contact-pair set, count and energy agree with the reviewed verifier on every fixture.

Coverage:

- All 16 H/P labelings of a four-site 2x2 U-shaped walk. The only possible noncovalent contact is between endpoints 0 and 3.
- All 64 labelings of a six-site 2x3 snake. Its only possible noncovalent contacts are (0,5) and (1,4).
- Eight reflected/rotated and translated all-H square walks, each with exactly one contact.
- The published relative-encoding S64 fixture, reconstructed as a self-avoiding walk and independently counted at 42 contacts.
- Ten invalid-input categories, including a return to the start, repeated consecutive sites, a nonunit bond, a diagonal bond, a length mismatch, a third coordinate, nonintegral coordinates, and invalid absolute/relative encodings. All were rejected.

The result is **PASS: 89 valid fixtures and 10 rejected invalid fixtures**. No contact duplicates, self-intersection acceptance, backbone overcount or geometry inconsistency was found. Tests used ordinary Python with assertions enabled, matching the verifier's current use of `assert`; no search or benchmark optimization was run in this review. `HP-review-checks.json` preserves the exact result and source hash.
