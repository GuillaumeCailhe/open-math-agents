# Gauge investigation journal

Scope: only this folder modified. No external messages/publication, no Q5 brute force, no packages installed. CPU-bound jobs used one core at BelowNormal priority. Success criterion: a proved general exchange lemma or one exactly certified orbit with every admissible edge-maximizer having D>0. Neither was reached.

1. Read the existing single-orbit check and distinguished minimum D among all maximizers from the already-refuted universal claim about every maximizer.
2. `python q3_exhaust.py`:all4096 graphs,32 orbits,128 gauges/orbit;2902 C4-free; no counterexample;0.016s.
3. Initial C# sample:2000 distinct Q4 orbits, all32768 gauges each; no counterexample, largest minimumD=−1;1.813s. Preserved as `q4-sample-2000.json`.
4. `dotnet run --project GaugeSearch.csproj -c Release -- 131072 180`:sequential exhaustive orbit representatives; all131072 completed, no counterexample, largest minimumD=0;95.6548884s. Exact result includes each orbit's min-D maximizing witness.
5. `python verify_independent.py`:all saved witnesses checked, eight whole orbits re-enumerated, independent deletion/contraction graph count matched;PASS,7.469s.
6. Investigated energy/squared-norm formulation and legal multi-switch conditions. No implication moving from the unconstrained average norm to an admissible energy minimizer was justified; stopped this proof attempt at that gap.
7. Source check rejected a remembered134-edge Q6 construction: the actual primary value is132. Recorded conditional integer-degree bound without asserting existence of an impossible134-edge witness. The root acknowledged and corrected the memory error. Q8E683 remains the relevant open finite boundary.

Best: complete finite support through Q4, not merely random gauges. Latest: correct source/degree-bound audit and signed-matrix formulation. No repeated search after the proof mechanism plateau. A separate requested audit of the live factor-scan checkpoint extension is the next independent task.
