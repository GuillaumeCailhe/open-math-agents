# General upper-bound investigation for Erdős #86

No improved general upper bound or solution is claimed. The results here are exact diagnostic obstructions to two proposed proof shortcuts, together with an audit of the current primary bound. These are research notes, not a prize claim.

Run `python verify_diagnostics.py` with the Python standard library. It checks the explicit Q4 counterexample, the rational Q3 moment mixture, and the final rational arithmetic quoted from the primary paper. It does **not** replay that paper's large certificate archive. The SciPy scripts are optional searches, and their numerical optimality claims are not used.

## Primary source and bottleneck

Zhou, Ma, Yang, Ren, Yang and Li, [arXiv:2611.27284v2](https://arxiv.org/abs/2611.27284v2), with [primary code](https://github.com/zhelizhou/hypercube-c4). The saved `paper.html`, `upstream-README.md`, `upstream-proof.md`, `upstream-verify.py`, and directory index record the material consulted. The full released certificate archive was not downloaded or verified here.

The paper's asymptotic certificate has base numerator B=69853532380292814 and denominator D0=1680*2^46. Their ratio is

    11642255396715469 / 19703248369745920

which is 0.59088 minus approximately 1.064e-17. Its exceptional-type charge changes the bound to

    1343679757496581533352481684378126094658341227 /
    2274015964536436467441097889738480438361456640

or approximately 0.5908840476282645. The added term is only 0.000004047628264498132. Consequently improving only this charge cannot approach 1/2; the base score and its nonnegative correction terms are the main bottleneck. This statement audits final arithmetic and proof structure, not the enormous pointwise catalogue computation.

## Exact square identity

Write N=2^n, E=e(H), F=binom(n,2)2^(n-2), and D=a0-aopp, where a0 counts empty coordinate squares and aopp counts squares containing exactly two opposite edges. For every C4-free spanning subgraph H of Qn,

    sum_v d(v)^2 = 2nE - 2F + 2D.                    (1)

Proof: a square with k retained edges has k incidences of retained edges and contributes the number c of retained adjacent pairs. For the legal patterns k<=3 one checks c=k-1+1[k=0]-1[opposite pair]. Summing gives sum_v binom(d(v),2)=(n-1)E-F+D, because each retained edge belongs to n-1 squares. Multiplying by two and adding 2E proves (1).

With p=2E/(nN) and V=N^(-1)sum_v(d(v)/n-p)^2, (1) becomes

    (p-1/2)^2 + V = 1/(4n) + 2D/(n^2 N).          (2)

Thus a uniform D=o(n^2 N) estimate on dense extremal sequences would suffice for the desired upper bound. This is a potential bottleneck, not a proof of such an estimate. In particular, D<=0 cannot simply be assumed even under maximality and density>1/2.

## Counterexample to the maximality shortcut

`D-lemma-results.json` gives an inclusion-maximal C4-free Q4 graph with 18 of 32 edges, four empty squares and two opposite-pair squares. Therefore D=2>0. Its degree sequence is

    2,1,2,4,2,1,2,4,4,2,1,2,4,2,1,2.

The standard-library checker enumerates every square, and checks that adding each absent edge creates a square. Its exact conclusion is independent of the numerical MILP search status. This disproves the proposed lemma “maximal plus more than half the edges implies D<=0.” It does not disprove any asymptotic o(n^2 N) estimate.

## Q3 degree-moment relaxation obstruction

For a labelled C4-free subgraph of Q3 define m1=E/12, m2=sum_v binom(d(v),2)/24, and m3=sum_v binom(d(v),3)/8. These are the probabilities that one, two, or three distinct directions at a uniformly random vertex are all retained. `local_moments.py` exhausts all 4096 labelled masks; 2902 are C4-free, with 35 distinct moment vectors.

There is an exact mixture of four legal Q3 types whose moments are those of constant normalized degree p=3/5:

| Edge mask | Weight | m1 | m2 | m3 |
|---|---|---|---|---|
| 31 | 32/125 | 5/12 | 1/4 | 1/4 |
| 212 | 17/125 | 1/3 | 0 | 0 |
| 490 | 4/125 | 1/2 | 1/4 | 1/4 |
| 2029 | 72/125 | 3/4 | 1/2 | 1/4 |

The resulting vector is (1,3/5,9/25,27/125), including the normalization coordinate. Hence no argument using only the convex hull of legal Q3 degree-moment vectors and the existence of a normalized degree variable with those first three moments can prove an upper bound below 3/5. This remains true if every such degree-moment inequality is used, since the target is explicitly feasible.

This mixture need not satisfy consistency of whole Q2/Q3 distributions, edge-rooted Gram inequalities, or extension constraints. It is **not** a construction of dense graphs, nor a counterexample to the conjecture. The numerical optimum near 4^(-1/3) saved by the exploration script is only a proposal and is not claimed as a certified upper bound.

## Provenance and scope

The exact identities are elementary double counts. The proposed maximality shortcut was generated and falsified during this investigation. The numerical search used SciPy/HiGHS on one thread at BelowNormal process priority, with a 30-second Q4 budget; its witness was found and solved in about 23.8 seconds. The verifier uses no solver, NumPy, network, or write access. No novelty claim is made for the identities or relaxation observation. Further discussion of invariant limits is in `exchangeability.md`.

## Whole-star switches and exhaustive orbit check

The Q4 witness also has no improving safe switch at any vertex: switching all incident edges changes the edge count by 4-2d(v). All four degree-one vertices have a blocking square (two incident edges absent and the two remote edges retained), while the other vertices have nonpositive gain. The standard-library checker verifies this directly.

`switch_orbit.py` exhaustively checks all 32768 distinct cuts (anchor the sign at vertex 0), since composing vertex switches toggles precisely the cut between switched and unswitched vertices. Exactly 10658 switch choices remain C4-free. The exact maximum in this whole orbit is 18 edges, and D among the maximizers ranges from -6 through 2. Thus the positive-D witness is already a maximum-edge graph of its entire gauge orbit. This refutes the stronger shortcut 'every gauge-optimal graph has D<=0'. It does not refute 'there exists a gauge-optimal graph with D<=0': this orbit has such maximizers. No assertion about other orbits is made.
