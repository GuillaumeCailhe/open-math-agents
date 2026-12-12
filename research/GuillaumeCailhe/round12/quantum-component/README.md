# GF12 primitive accepted by official kickmix

Cycle12,2026-12-12. This is a bounded component integration, not a full DQI submission or prize claim.

The exact cycle11 GF12 multiply-accumulate now passes the **official kickmix parser and simulator**. A second candidate retains42Toffolis and reduces CX count from1236to1005. An opt-in Python adapter also passes with classical and quantum controls and with official measurement uncomputation.

## Measured component counts

All figures below come from kickmix's own operation statistics, using distribution1.0.0 for CPython3.12/WindowsAMD64. The module's internal `__version__` string is0.1; the distribution version and exact wheel digest are recorded separately rather than treating that string as package provenance.

| Component | Toffoli-like | CX | SWAP | Qubits | Classical bits |
|---|---:|---:|---:|---:|---:|
| Installed official generic multiplication |63|481|21|36|0|
| Candidatev1 |42|1236|0|36|0|
| Candidatev2, exact linear-block resynthesis |42|1005|0|36|0|
| Installed official quantum-controlled wrapper |75|481|21|49|13|
| Candidatev2 with official controlled-add/uncompute |54|1005|0|49|13|

The optimized circuit has MORE Clifford instructions than the generic baseline. It is a Toffoli/Clifford tradeoff, not a universal runtime improvement. Tiny single-batch timing fields are retained for reproducibility but are too short/noisy for a speed claim. The full DQI objective uses the complete circuit, qubit count and error factor and has not been measured here.

The primary earlier DQI paper reports51Toffolis for a different optimized degree12 multiplier. **The currently inspected installed generic primitive is63, not51.** This does not identify the internals of the actual competition reference circuit; no such circuit was downloaded. No new claim of rank optimality or novelty is made.

## Reproduce

On CPython3.12WindowsAMD64, from this directory:

```text
python bootstrap.py
python evaluate.py
python test_adapter.py
```

Bootstrap downloads only the714752-byte official PyPI wheel, verifies its PyPI SHA256 and unpacks it locally into official-wheel/. It does not install into any shared interpreter or virtual environment. Reuse an available numpy installation; do not silently install extra dependencies. The scripts enforce one process-affinity CPU and BelowNormal priority on Windows and assert those settings. The final saved measurements record affinity mask1 and priority0x4000.

The included reference files are read only. `evaluate.py` reads their reviewed circuit/gates and independently computes expected multiplication modulo0x1053. It creates baseline and candidate KMX/KMB artefacts and validates official round trips for six circuits. Its1222cases include144bilinear basis pairs,1024seeded arbitrary operands/accumulators and54edge cases. Every circuit restores inputs, yields the expected output and has EXACT phase0. The original cycle11 KMX export is separately parsed and tested.

`test_adapter.py` adds512cases each for true/false/classical/quantum controls and compute-then-official-uncompute, including control preservation, zero scratch and exact phase. A degree9 call checks delegation to the unchanged official generator with43Toffolis.

The optimized candidate replaces only maximal CX blocks between CCX gates. Each old block is represented by its complete36×36binary matrix. Gaussian elimination under three wire orders produces candidate factorizations; a replacement is kept only if shorter. Equality of the entire before/after matrix is asserted for every replacement. Hence its equivalence is exact for all wire values and all superpositions, beyond the finite sampled official simulations. CCX locations and count are unchanged.

## Focused integration surface

`gf12_adapter.py` supplies an **opt-in** `ixor_gf12_mul(builder,lhs,rhs,target=...,field=...,control=...)`; it does not monkey-patch kickmix. The optimized path requires three disjoint12-qubit registers and exact modulus0x1053. Other field representations delegate to the official method. Quantum controls compute into12temporary clean qubits, call the official controlled field addition, and call the official measurement-uncompute routine; those algorithms are preserved.

This adapter plus its checked gate list and tests is the concrete reviewable contribution. A native C++core patch would still need a compiler/build/CI review; no uncompiled source rewrite is presented as accepted upstream. The generic library should not be silently changed to a higher-CX implementation without deciding its intended cost model.

## Publication boundaries and remaining blockers

Root handles all external PRs. Publish only our adapter,generator/check scripts,small gate/results artefacts and explanatory notes if desired. Do NOT commit official-wheel/,the downloaded.whl,__pycache__/or any other environment files. The official package and source remain credited dependencies.

Full DQI integration, reference-circuit inspection, phase-verifier acceptance and leaderboard scoring remain undone. No account, terms acceptance or submission occurred. A fresh primary rules lookup still returned zero readable Kaggle lines; secondary snapshots suggest eligibility/IP terms but do not verify current rules for the participant under the applicable country rules. No prize entitlement is established.

Sources: [official PyPI metadata](https://pypi.org/pypi/kickmix/1.0.0/json), [official kickmix source](https://github.com/quantumlib/Qualtran/tree/f559b12af459e7e97e6c6c382434431c03b903c9/kickmix), [format specification](https://github.com/quantumlib/Qualtran/blob/f559b12af459e7e97e6c6c382434431c03b903c9/docs/kickmix/kickmix_format.md), [competition paper](https://arxiv.org/abs/2610.23832), [earlier DQI paper](https://arxiv.org/abs/2510.10967), [current rules URL](https://www.kaggle.com/competitions/google-verifiable-quantum-circuit-compilation/rules).
