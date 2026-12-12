# Independent review of Shallit finite all-shifts verification

12 December 2026. Verdict: the language-coverage proof and 61-bit arithmetic used by the actual runs are sound. Independent Gaussian checks passed. This is not a proof for unbounded matrix order, nor an independently checked execution transcript for billions of cells.

## Exact coverage of all shifts

Let mu(1)=12, mu(2)=23, mu(3)=14, mu(4)=32 and let a be its fixed point starting with 1. All four letters occur in its first eight positions. Every adjacent pair either lies inside one letter image or crosses an image boundary. The internal pairs are 12,23,14,32. Closing these under ab -> last(mu(a))first(mu(b)) gives exactly

    12,14,21,22,23,31,32,41,42.

Each closure step preserves actual occurrence, because the word is fixed by mu. Conversely, every pair in any finite substitution iterate arises internally or from a pair of an earlier iterate; hence this list contains the whole infinite language of length two. All nine occur in the first 25 letters. In particular 21 is a late occurrence, so one must check the prefix rather than assume the four internal pairs suffice.

Fix L=2^t. The fixed point decomposes into aligned length-L blocks mu^t(a_j). A length-ell factor starting at offset r within one block, 0≤r≤L−1, ends at offset r+ell−1. If ell≤L+1 then r+ell−1≤2L−1, so it meets at most TWO blocks, including the equality case ell=L+1. It is therefore a subfactor of mu^t(ab) for some legal adjacent pair ab. That same ab occurs in prefix25; consequently its entire expanded two-block image occurs in mu^t(prefix25), which is exactly prefix(25L) of a.

For an n-by-n Hankel determinant the underlying factor has length ell=2n−1. Thus a complete nonzero modular check inside prefix(25L), through all orders n≤N satisfying 2N−1≤L+1, covers every shift k≥0 at those orders. A factor represented at a new position has exactly the same integer matrix, so no congruence assumption on k is required. The scanner includes all starting positions whose factor ends by the last prefix position; its row length is M−2n+2. The bridge therefore has no lost endpoint.

For N=8192, L=16384 and M=409600 suffice. For N=32768, L=65536 and M=1638400 suffice. These are finite bounds on order. A successful run for the latter N had not yet finished when this audit began; its progress file is not a completion certificate.

## Condensation and divisions

With D(k,0)=1, Desnanot–Jacobi specializes to

    D(k,n+1) D(k+2,n−1) = D(k,n)D(k+2,n) − D(k+1,n)^2.

Both off-diagonal n-by-n minors are the identical shifted Hankel matrix, explaining the square and its sign. The denominator array index pp[i+2] in `chunk61` is correct. The prefix-product inversion computes all these individual inverses by backward multiplication. For the prime P=2^61−1, every prior denominator is nonzero because the scanner stops immediately upon encountering a modular-zero row. Initial determinants D(k,0)=1 and D(k,1)=a_k∈{1,2,3,4} are nonzero for this prime. Induction therefore proves that every computed entry is its integer determinant reduced modulo P.

A modular zero is only a candidate; it neither proves integer singularity nor permits continuation by dividing by zero. The implementation stops and labels such values accordingly. A nonzero residue really does imply a nonzero integer determinant.

## Signed-64-bit safety of mul61

Assume canonical inputs 0≤a,b<P. Write a=a0+2^31 a1 and b=b0+2^31 b1, where a0,b0<2^31 and a1,b1<2^30. Set u=a0*b0, v=a0*b1+a1*b0, w=a1*b1. Then u<2^62, v<2^62, w<2^60. No initial product or sum overflows a signed 64-bit integer.

Reduction modulo P uses 2^61=1 and 2^62=2. The implemented representative is

    r=(u & P)+(u>>61)+((v & (2^30−1))<<31)+(v>>30)+2w.

The useful sharper joint bound is

    2w ≤ 2^61−2^32+2,
    v>>30 ≤ 2^32−6,
    2w+(v>>30) ≤ 2^61−4.

Since (u & P)≤2^61−1, u>>61≤1 and the shifted low part of v is at most 2^61−2^31, we get

    0≤r≤3*2^61−2^31−4 < 2^63.

This also bounds every positive partial sum. Applying (r & P)+(r>>61) leaves at most P+2, so a single conditional subtraction of P yields a canonical residue. The negative difference of two modular products lies between −(P−1) and P−1; adding P when negative is safe. Powers and batch products retain canonical inputs, closing the arithmetic induction. The primality requirement is real; the parent separately checked the Lucas–Lehmer sequence for exponent 61.

## Independent large-shift checks

`gaussian_msb_check.py` generates each term by a MSB automaton initialized at state 1, applying E=(1,2,1,3) on digit 0 and O=(2,3,4,2) on digit 1. These transitions follow directly from the two columns of mu. This does not call the substitution-prefix generator. Leading zeroes are harmless because E(1)=1.

It forms 16 windows at shifts including boundaries 2^31±1, 2^61−1, 2^64+37, 2^127−1, 2^127+12345, and six seeded 128-bit shifts. For each window the compiled condensation backend is run through order64. At 12 selected orders per window, a separately implemented Gaussian elimination uses arbitrary-precision Python products and `pow(pivot,-1,P)` to compare the residue. All 192 comparisons passed; all were nonzero. Row-swap, singular-matrix and large-negative-residue controls also passed. Initial runtime was 13.453 seconds. Saved JSON records every shift, order, residue, source SHA256 and the individual arithmetic function AST hashes.

This complements the parent's Bareiss and scalar multiplication checks; it does not rerun or independently certify the long scan. Cache files and results from this audit are confined to this folder.

## Trust boundary and one unused-parameter defect

`coverage_certificate.py` checks the language bridge against fields in the scan JSON. That JSON is a computation report rather than a proof object from which an independent small checker can verify billions of determinant residues. Reproduction requires the scanner source, exact parameters and a replay; the local independent checks support the backend but are not such a replay. The finite all-shifts conclusion is mathematically conditional on the reported scan completing correctly. It must not be described as a Lean/kernel-checked theorem or as a proof for all orders.

The initial CLI accepted primes 2 and 3. Its order1 initialization assumed all four letters were nonzero and did not count those modular zeroes. Thus generic all_nonzero_through_order metadata could be false for those unused tiny primes (in particular a requested order1 run). The parent has now added the prime>4 guard; the actual 31-bit and 61-bit runs were unaffected. This audit author did not modify the scanner.

The initial 192 comparisons used source SHA256 `0783bff72ae83e8a908f9beedd5cffff42441f8f8224dc53d1f04b607173d8d1`, matching the long run's preserved pre-guard snapshot. The guard-patched source is SHA256 `672cef9e380f104ef4a7096796af75685d5e13fe968cb6545c1f9327e21aa718`. The parent recorded AST equality of all arithmetic functions in `executed-source-before-cli-patch.json`. This audit was also rerun against the patched source; its complete source hash and function AST hashes are in the saved results. This distinction prevents attributing the already-running long job to a file edited after it started.

## Portable reproduction

Place this audit directory next to `hankel_scan.py`, with the scanner's documented Python dependencies available, and run:

    python audit/gaussian_msb_check.py

The default scanner is `../hankel_scan.py` relative to the audit script. An explicit path is also supported:

    python audit/gaussian_msb_check.py --scanner path/to/hankel_scan.py

The source is loaded from that path; no workspace-specific absolute path is embedded. Generated JSON and Numba cache files remain within the audit directory. The fallback `../third-target/hankel_scan.py` only supports the original workspace layout when the portable default is absent.

Baseline: review of source identities and bounds. Best and latest result: all-shifts proof passed, signed-64-bit proof passed, 192 independent Gaussian checks passed. No counterexample, no infinite-order proof and no prize claim.
