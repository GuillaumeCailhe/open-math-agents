# Independent Knolo finite-field audit review

Current publication revision: the **LF-final addendum at the end of this report** supersedes the earlier CRLF image/certificate pins below. The mathematical gate list is unchanged. Historical byte digests are retained to distinguish the two actual reviewed artifacts.

Reviewed 12 December 2026. **PASS, limited to the exact symbolic component identity and the inspected receipt workflow.** No full quantum benchmark, hardware implementation, optimality result, novelty assessment or prize entitlement is established. Author files were read only. `review-checks.json` records actual commands, source SHA256s, artifact digests and negative checks.

## Mathematical certificate

`check-circuit.mjs` propagates algebraic normal forms in the Boolean ring F2[x0,...,x35]/(xi²−xi). A monomial is represented by a BigInt bit mask; XOR toggles its presence, and multiplication uses bitwise union, exactly implementing xi²=xi. Coefficients cancel modulo two. JavaScript's ordinary 32-bit bitwise truncation does not affect these 36-variable monomial masks because they are BigInts.

All 36 initial wires are independent variables, including all 12 accumulator bits. CX performs target ^= control; CCX performs target ^= control1*control2. Unknown operations, noninteger/out-of-range wires, repeated operands, incorrect representation metadata and wrong modulus are rejected. Comparing all 36 final ANFs against restored operands and accumulator XOR product is therefore an exact Boolean-function proof over all 2^36=68,719,476,736 assignments, not an enumeration or inference from sampled basis pairs.

The separate expected product computes unreduced polynomial convolution and polynomial long division modulo 0x1053. Its highest degree is 22, so its Number bitwise arithmetic stays safely within signed 32-bit operations. Expected output uses all 144 bilinear operand monomials. The modulus test checks every monic divisor of degrees 1 through 6; a reducible degree-12 polynomial has such a factor, so this proves irreducibility. The polynomial is x^12+x^6+x^4+x+1, and wire/bit order are explicitly fixed.

Every admitted gate acts on these same 36 wires; there are no additional ancilla wires. The certified vocabulary is standard CX and standard CCX, whose matrices are phase-free permutations. Exact equality of the Boolean map consequently implies exact equality of their unitary matrices on arbitrary superpositions. This conclusion does not certify relative-phase substitutions, measurement cleanup, controlled wrappers or a hardware decomposition; those are explicitly outside the pack's certificate.

The checked gate list equals the R12 adapter list previously independently reviewed. Counts are exactly 42 CCX and 1005 CX. Correctness here can be checked without trusting the seven-GF8-evaluation construction or its prior packed simulations.

## Tests actually replayed

* Initial `node --test test.mjs`: all six tests passed, including the 144 basis cases, exact symbolic equality, 64 nonzero-accumulator cases and negative gate/modulus checks. After final formatting and addition of explicit host tests, `node --test test.mjs host.test.mjs` was replayed: all nine tests passed. Final source digests are recorded separately from the earlier snapshot.
* Additional independent mutations: changed CX control and changed CCX control, both preserving gate counts, failed specifically at ANF identities. Thus the semantic checker catches corruption beyond a count mismatch. Invalid wire 36, fractional/negative wires, Z/reset operations, wrong certificate modulus and wrong register order were also rejected.
* The direct `node check-circuit.mjs` CLI was replayed successfully after the author corrected its portable entry-point guard. The earlier hand-built file URL comparison was a CLI portability issue, not an arithmetic flaw.
* The reviewer subprocesses inherited one affinity CPU and ran at asserted Windows BelowNormal priority 0x4000. Node version is recorded in the JSON. No dependencies were installed and no author main script or builder was rerun.

## Receipt and host checks

The initial pre-LF supplied image bytes hash to `d122d1e92b7eb27818d92f43f920b908d99896af6e6d597e030c07cbe283742f`. Its reported state root is `sha256-38b7d8389a516d8bf0660acb2cecfdf61299513f772d4bee4e5589c29e2b10e0`. That initial circuit JSON hashes to `23a23517fc14dfb71799429b625d3c82849d1c42abcdb0531809ca96ebe2be5b`, also present in that version's accumulator note. I independently checked both byte digests and used the already installed local Knolo CLI to verify all five initial receipt bundles against that actual image. Each verification returned ok with the same image hash/state root. These pins are historical and superseded by the LF-final addendum.

`host.mjs` requires the requested representation, all five audit topics, five successful receipt-verification results, a parsed certificate matching its supplied bytes, a certificate digest bound by the notes, and a successful independent ANF check. An additional reviewer host-unit test supplied a corrupted, count-preserving circuit with a matching synthetic note digest: the host rejected it for `circuit identity failed`. This isolates the mathematics check after the byte binding. It is explicitly a synthetic decision-unit test, not a forged cryptographic pack. A valid original certificate with a wrong requested modulus also abstained.

Trust boundary: `auditRequest` consumes already retrieved notes and already verified receipt-result objects. It is not itself a receipt verifier or an authentication API for arbitrary caller-supplied `{ok:true}` objects. `run.mjs` supplies that preceding retrieval/CLI-verification workflow and uses the pinned image. The notes correctly distinguish integrity/replay from mathematical truth. A valid receipt is never the reason the arithmetic is certified: `certify` is required separately.

The author's saved `invalidCircuit` host case rejects a detached object/byte mismatch, while the separate gate-corruption tests exercise ANF rejection. These are different negative cases; neither should be described as a complete adversarial replay of a malicious image. The saved byte-corruption and wrong-pin rejection outputs were inspected, but the reviewer did not rebuild the image or repeat those destructive-artifact fixtures.

## Scope and publication cautions

All five notes and the final README accurately limit the result to an attached phase-free multiply-accumulate component and distinguish component counts from a global benchmark score. The example makes no earned-prize claim. The included Apache-2.0 license applies to the original notes/fixtures; no private conversation or eligibility information is needed in this public example. The final `proof/` image and five receipt bundles were byte-compared with the artifacts independently verified above and are unchanged.

Full MCP retrieval/build was performed by the author and inspected through saved outputs; it was not independently rerun here. Five receipt verifications were independently rerun. The saved results' `modelCalled:false` accurately describes a deterministic demonstration, not a measured improvement in model reasoning. No Knolo-wide security audit or general guarantee about other receipt consumers is claimed.

Formatting-only updates after the substantive review require final source-digest capture and a small test replay; the JSON records the final version actually replayed. The image/certificate pin must remain unchanged unless the published artifact and receipts are regenerated together.

## LF-final publication addendum — PASS

The author normalized text to LF and regenerated the image and all receipts. This changes byte-level pins while preserving the gate-list values. The current reviewed local commit is `d002a7c3df7a18619acb3c21957d9c0f0a5a8eef`.

Current publication pins:

* Circuit JSON SHA256: `7f2f515b8129519b173db01369e64d1e70b4a089ec0761d60da98625b1d0b139`.
* Image SHA256: `c188c9050008e30d016c41d53671068fc87e726fdd570d063b338cbe7a3e2b1d`.
* Image state root: `sha256-5cb8de704b5af2b090fd776a91fd5684ef87dfbe1432cbe9f16f407b86404433`.

I checked all 31 files under `examples/finite-field-audit-pack` byte-for-byte against their Git HEAD blobs. All non-image text files have no CR bytes; the image is marked binary by the included `.gitattributes`. HEAD matches the stated commit, the path has no worktree diff and staging is empty. SHA256s of every final file, including `.gitattributes`, `check-circuit.mjs`, `run.mjs`, `replay.mjs` and the host scripts, are captured in `review-checks.json` under `LF_final_addendum.source_sha256`.

The parsed circuit gate list still equals the independently reviewed adapter's checked list. I reran all nine Node tests successfully and replayed `replay.mjs` against the existing isolated runtime: five receipt verifications, five citations and exact circuit certification passed. In addition, I directly invoked the actual CLI verify/cite for every one of the five new receipt bundles and checked each returned image hash and state root against the current expected values above. This second direct check prevents merely trusting the saved or summarized replay result. CPU affinity 1 and BelowNormal priority 0x4000 were explicitly checked on reviewer subprocesses.

The component and receipt-workflow PASS remains limited as described above. No source files were modified by the reviewer. No image rebuild, package installation, full benchmark calculation, publication or PR creation was performed by this review.
