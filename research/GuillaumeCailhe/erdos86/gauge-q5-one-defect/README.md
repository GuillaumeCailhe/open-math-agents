# Exact Q5 one-defect gauge optimization

12 December 2026. **The test passes the proposed gauge-existence criterion in this one orbit.** Its maximum admissible edge count is55. There are3632 anchored maximizers, their minimum D is−2 and their maximum D is0. This is not a theorem for other Q5 orbits, not an improvement of the known global Q5 extremal value56, and not a solution or prize claim for Erdős86.

Both scripts use exact integers and the Python standard library. The primary run took3.750s and the independent verification approximately3s, each on one logical CPU at BelowNormal. No broader campaign was launched.

## Orbit, gauges and constraints

Vertices are integers0,...,31 interpreted in binary. For the edge(v,v xor2^i), with bit i of v zero, define the fully frustrated signing

    J(v,v xor2^i)=(-1)^(sum_(j<i) v_j),

then reverse only the sign of edge0–1. A spin assignment epsilon∈{±1}^32 retains an edge uv exactly when J_uv epsilon_u epsilon_v=−1. Global sign reversal changes no edge, so fixing epsilon_0=+1 is exact and leaves2^31 gauges.

The signing has exactly four even-flux faces:

    (0,1,3,2), (0,1,5,4), (0,1,9,8), (0,1,17,16).

All other76 faces have odd flux. Their retained-edge parity is odd under every gauge, so they can never be full squares. Thus only these four faces impose constraints.

Partition the vertices by Hamming-weight parity. Fix all16 even-side spins, with0 anchored, giving2^15 choices. For an odd-side vertex b define the integer field

    h_b=sum_(a adjacent b) J_ab epsilon_a.

It is a sum of five signs, hence is odd and never zero. For these even-side spins the retained-edge objective is

    E=40−(1/2) sum_(b odd) epsilon_b h_b.            (1)

Only the odd vertices1,2,4,8,16 occur in an even-flux face. All other11 odd spins are unconstrained and uniquely optimized by epsilon_b=−sign(h_b).

For a leaf l∈{2,4,8,16}, its defective face is(0,1,1+l,l). Checking its four signed edges shows it is full exactly when

    epsilon_1=+1, epsilon_(1+l)=+1, epsilon_l=−1.

For each of the two choices of center spin epsilon_1, each leaf is therefore either forced to+1, or is unconstrained and uniquely chosen as−sign(h_l). This yields exactly two feasible candidates per even-side assignment.

## Why65536 candidates prove the optimum

Every global optimum has some fixed even-side assignment and center spin. For those choices each of the other odd spins is either forced or uniquely maximizes the linear objective(1). Choosing it otherwise would strictly decrease E without repairing any additional constraint. Therefore **every** anchored global maximizer belongs to the65536 candidates; none is lost by this elimination. The program retains all ties in E and then computes the complete minimum/maximum D among those maximizers.

`run_exact.py` constructs all candidates, directly checks their80 edges and80 coordinate squares, and computes D from empty/opposite square patterns. Its degree identity check is

    sum_v d(v)²=10E−160+2D.

It saves the maximum, count, a minimum-D maximizing witness, its spin vector, edge list, degrees and edge mask. It also saves every conditional center optimum in `conditional-scores.json`, with a SHA256 of the flattened score table in `result.json`.

## Independent optimum/completeness verification

`verify_independent.py` does **not** use the primary star-elimination rule or import its code. It constructs the signing with a different edge order, enumerates all80 faces, and independently derives the four possible forbidden assignments on the odd-side pairs from the fixed even-side spins.

It then tries **all32 assignments** of the five affected odd spins for every even-side assignment:2^20 cases. It only eliminates the11 odd vertices that occur in no even-flux face, whose unique optimizing signs follow directly from(1). This independent reduction also includes every global maximizer. It finds690176 feasible reduced assignments, checks all65536 primary conditional center optima and their uniqueness, and reproduces55,−2,0 and3632 exactly.

The retained witness is independently checked by common-neighbor counts on its full graph, rather than square masks. The edge list, decimal edge mask, degrees and signed-matrix norm are checked too. Its squared norm is144=5·32+8(−2). The second enumeration certifies the optimum in this orbit; checking the witness alone would not suffice.

## Reproduction and files

    python run_exact.py
    python verify_independent.py

Publishable files: this README, both Python scripts, `result.json`, `conditional-scores.json`, `independent-results.json`, and `JOURNAL.md`. There are no binary dependencies, large archives, caches or generated executables to publish. Source hashes are recorded in the independent result.

The chosen orbit is one edge-sign reversal away from a fully frustrated signing. Passing it does not justify extending the norm inequality to arbitrary flux patterns. The test is complete and the investigation stops at this requested scope.
