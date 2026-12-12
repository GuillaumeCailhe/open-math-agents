# Independent component review: limited PASS

Reviewed 12 December 2026. No author files changed, no package installed, no full DQI calculation, no core patch compiled and no upstream submission performed. The source digests and executed results are in `review-checks.json`.

## Result

PASS for the opt-in GF(2^12), modulus 0x1053 multiply-accumulate adapter and its stated component counts. No claim of a full benchmark improvement, competition acceptance, novelty, rank optimality or prize eligibility follows.

The official wheel reproduces the following counts:

| Component | CCX / Toffoli-like | CX | SWAP | Qubits |
|---|---:|---:|---:|---:|
| Official generic primitive | 63 | 481 | 21 | 36 |
| Original reviewed candidate | 42 | 1236 | 0 | 36 |
| Resynthesized candidate | 42 | 1005 | 0 | 36 |
| Official quantum-controlled primitive | 75 | 481 | 21 | 49 |
| Candidate with official control and cleanup | 54 | 1005 | 0 | 49 |

The candidate increases CX count relative to the installed generic primitive. The 42/63 Toffoli comparison is valid for these measured primitives, not a measured competition score or an identification of the competition reference implementation. The earlier paper's reported 51-Toffoli multiplier is a distinct comparison already acknowledged by the author.

## Exact algebra and resynthesis

I read the R11 construction and preceding independent review. Seven GF(8) evaluation points suffice for interpolation of the degree-six product of degree-three polynomials; six GF(8) bilinear terms per point give 42 terms. The tower basis conversion preserves the external 0x1053 polynomial basis. No universal accumulator claim is inferred solely from the two tested accumulator constants.

I independently recomputed all 144 tensor basis-pair products using a separate schoolbook polynomial product and high-bit reduction. These passed. I reconstructed the complete R11 gate sequence from the tensor's masks: each term is a CX parity/output change of basis, one CCX, and the reversed CX sequence. The reconstruction exactly matches `circuit12.json`. The three register blocks are disjoint, so this conjugation adds its bilinear output vector to an arbitrary accumulator, restores both operands and introduces no phase. Bilinearity extends the basis check to every operand pair.

For the CX resynthesis I used a separate column-oriented simulator rather than the author's row-oriented `matrix`. For all 43 maximal blocks, all 36 basis-column images matched before and after. The intervening CCX gates match exactly. This proves equality of the whole reversible circuit on all wire values and superpositions, rather than just sampled states. I also recomputed `optimize` and obtained the identical checked gate list. No heuristic choice is trusted without its exact matrix comparison.

## Controls and cleanup

The adapter is an explicit function and does not replace any library method. The optimized path checks exact degree/modulus, register sizes and disjointness, including a disjoint quantum control. The classical path uses the builder's ordinary condition stack; false emits no arithmetic. Other representations delegate to the official method. A degree-nine fallback reproduced 43 Toffoli-like operations.

For quantum control, the candidate computes the exact product into a reset temporary, calls the official controlled field addition and calls official measurement uncomputation before freeing the temporary. This is the same semantic decomposition as the pinned native `gen_gf_mul` quantum-control branch. Crucially, the temporary holds precisely the product before `del_gf2_mul`; the measurement shortcut would not be justified for an arbitrary accumulator. The candidate's computation is phase-free, so the official product-phase correction applies unchanged.

I read the pinned source at commit `f559b12af459e7e97e6c6c382434431c03b903c9`: [generator and uncompute](https://github.com/quantumlib/Qualtran/blob/f559b12af459e7e97e6c6c382434431c03b903c9/kickmix/src/kickmix/gen/gf_arithmetic/gen_gf_mul.cc), blob `d4448e4c8216fc5ba82c3c492b94ea18e31e3799`. The simulation checks are finite checks of measurement outcomes; the universal cleanup argument also relies on the official method's contract and this exact product identity. No exhaustive enumeration of measurement branches or separate verification of the entire library is claimed.

## Executed bounded checks

All tests ran with asserted Windows BelowNormal priority (0x4000) and a single affinity CPU (mask 1). No temporary monkeypatch, author-main write redirection, or source rewriting was used. `sys.dont_write_bytecode` prevented imported author modules from creating cache files.

* Six existing KMX files parsed and equalled their KMB counterparts. Each circuit was simulated on 1222 cases with a fresh reviewer seed: 144 operand basis pairs, 1024 arbitrary operands/accumulators and 54 edge cases.
* Five adapter modes, true/false/classical/quantum/uncompute, were independently rebuilt and tested on 512 fresh cases each.
* Total: 9892 simulated trajectories, zero failures, exact phase zero, inputs/control preserved, and scratch clean where allocated. Adapter uncompute tests correctly start its target at zero, as required for the product-state uncompute contract.
* Additional exact checks: 144 tensor basis products, 42 term conjugations and 43 full linear-block equivalences.

The main bounded replay took approximately 4.61 seconds after imports. Author source/results digests were checked unchanged before and after that replay. No original file was overwritten; only this report and `review-checks.json` were written in the reviewer directory.

## Provenance, dependencies and publication limits

The local wheel SHA256 is `16c01444215ec25563110b29fa1883291ddfdf6ea98bb5f6e2851a087d7f4007`; all its non-directory entries match the extracted files byte for byte. Wheel metadata says distribution version 1.0.0, Python >=3.10, dependency numpy, license Apache-2.0. Tested interpreter is CPython 3.12 on Windows AMD64 with NumPy 2.5.5. The module's runtime version string is 0.1; the report correctly distinguishes it from the distribution version. This does not establish that the pinned Git source built the PyPI wheel bit for bit.

The pinned [repository license](https://github.com/quantumlib/Qualtran/blob/f559b12af459e7e97e6c6c382434431c03b903c9/LICENSE) is Apache-2.0, agreeing with wheel metadata. Do not vendor the wheel, extracted package or environment caches into the contribution. The existing repository's contribution/license rules still govern an actual PR; this is a technical provenance check, not an IP eligibility judgment.

The test/benchmark harness currently locates R11 files by workspace-relative paths. A standalone upstream PR must include or regenerate those reviewed artifacts and adapt those paths; `gf12_adapter.py` itself needs only the sibling checked `optimized-gates.json` plus kickmix. No native C++ replacement has been built or reviewed for build acceptance here. Competition rules, eligibility, full DQI named-register/phase-verifier acceptance, error factor and final objective remain outside this component PASS.

Before public staging, remove personal eligibility/residency details from the author's README copy. They are unnecessary to reproduce this component and are not reproduced here.
