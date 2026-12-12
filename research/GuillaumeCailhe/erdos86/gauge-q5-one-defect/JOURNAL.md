# One requested Q5 test, then stop

Success criterion: obtain the exact maximum admissible edge count and the minimum D over **all** maximizers in this single orbit, with a separately implemented complete verification. No random search or larger campaign.

1. Proved the bipartite reduction: the four even-flux faces involve only five odd-side spins; fixing the center leaves independent forced/free leaves; odd fields exclude ties. Thus2^15·2 candidates cover all optimum gauges.
2. `python run_exact.py`:65536 candidates, all checked C4-free; maximum55,3632 maximizers,minD−2,maxD0;3.750s. Kept every conditional center score and one minimum-D witness.
3. `python verify_independent.py`:all2^20 assignments of the affected spins, independent face-derived constraints, only eleven unconstrained spins eliminated.690176 reduced feasible assignments;65536 center scores and uniqueness checked. Same optimum/count/D range. The saved witness is checked by common neighbors, degree identity, edge-list/mask equality and signed norm144.

One CPU, BelowNormal, standard-library exact arithmetic. Both jobs finished in seconds, below the five-minute cap. No sources in earlier frozen branches modified. No further orbit, dimension or weakened hypothesis was tested after completion. Result is finite evidence for one orbit and carries no prize claim.
