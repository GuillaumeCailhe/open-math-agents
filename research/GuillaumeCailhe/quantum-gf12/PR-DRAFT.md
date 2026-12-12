# Validate a lower-Toffoli GF12 component with official kickmix

The cycle11GF12multiply-accumulate had only our own gate simulation. This change verifies its KMX and KMB with the official kickmix parser/runtime, adds an opt-in adapter preserving official control/cleanup routines, and reduces its CNOT count from1236to1005through exact linear-block resynthesis.

The installed generic component measures63Toffolis at36qubits; the candidate measures42at the same qubit count, with more Clifford gates. Its quantum-controlled wrapper measures54versus75Toffolis at49qubits, and official measurement uncomputation returns clean scratch with exact phase0. Six circuit variants plus the original export pass1222seeded/basis/edgecases each; adapter paths pass512cases each, and every CXblockreplacement has an identical full binary matrix.

This is a component result. No complete DQI reference circuit, official competition phase verifier, leaderboard score, eligibility or novelty is claimed. The earlier paper's51Toffoli multiplier is a separate baseline. No package binaries or downloaded environment belong in the PR.
