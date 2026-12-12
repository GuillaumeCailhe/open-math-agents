# Admissible middle-model gauges: exact decomposition and a limited obstruction

This workshop did not prove the half-density bound for all admissible gauges of the 101 model. It obtained an exact energy decomposition and an asymptotic counterexample to using only the extreme-coordinate square constraints. The latter is not an admissible full graph and is not a counterexample to Erdős 86. No novelty or prize claim is made.

## Model and the actual remaining energy term

Let A be the signed adjacency for a_i(x)=L_i(x)R_i(x), with L_i the parity of coordinates below i and R_i the parity above i. Constant pair terms are zero throughout this note. A vertex gauge is a spin vector sigma(x) in {+1,-1}. The positive edges of diag(sigma) A diag(sigma) have density

    p = 1/2 + sigma^T A sigma /(2n 2^n).

Call this spin vector admissible only when its full positive-edge graph is C4-free. The previous workshop's unrestricted operator norm counterexample does not decide this constrained optimization.

There is a useful exact splitting A=B+F by Hamming interfaces. On a raising edge from weight k to weight k+1, the other bits have weight k. If k is odd, L_i and R_i have opposite parity, and a_i=0. If k is even, they have the same parity, and a_i=L_i. Thus:

- B consists of the unsigned interfaces from odd level k to even level k+1;
- F consists of the fermionic signed interfaces from even level k to odd level k+1, with sign (-1)^L_i.

In particular

    ||F|| = sqrt(n),
    |sigma^T F sigma| <= 2^n sqrt(n).

For completeness, define the raising operator d on the full Boolean lattice by the coefficient (-1)^L_i when adding bit i. The usual two-order cancellation gives d^2=0 and d d^T+d^T d=nI: off-diagonal replacements of one coordinate by another cancel, and the diagonal contributions count all n coordinates. Consequently ||d||<=sqrt(n). Let P_even project onto even Hamming levels and T=d P_even. Then F=T+T^T, T maps even to odd levels, and its norm is at most sqrt(n). Since d applied to the vacuum has norm sqrt(n), equality holds. This proof is elementary and does not use a spectral approximation.

Therefore an admissibility-based proof would be complete if it established

    sigma^T B sigma = o(n 2^n)

uniformly over the admissible spin vectors. This is only a sufficient remaining lemma, not a result proved here. The operator B has large norm, so its estimate must exploit admissibility rather than arbitrary vectors. The splitting changes the precise target from an unconditional norm bound to a constrained spin energy, but does not by itself bound that energy.

## The extreme-coordinate faces alone are insufficient

In the original model a_1=a_n=0. Hence a face in directions 1,n has all original edge signs positive. After gauging, its positive-edge graph is C4-free exactly when its four spins are not all equal: a fully positive face would force equality along its connected four-cycle.

The explicit gauge

    sigma(x)=(-1)^x_1

satisfies this constraint on every such face: direction 1 edges are all negative and direction n edges all positive. Nevertheless it has positive-edge density exactly

    p = 3/4 - 1/(2n)                  (n>=2).

Indeed each internal direction 2<=i<=n-1 is unaffected by this gauge. Its two parities L_i,R_i are independent fair bits, so its retained-edge density is 3/4. The boundary densities are p_1=0 and p_n=1. Averaging proves the formula. In particular its energy is

    sigma^T A sigma = (n/2-1)2^n.

Since F contributes at most 2^n sqrt(n), the B energy still has a linear leading term. Thus the constraints from all extreme-coordinate squares, combined with the full fermionic norm bound, do not imply a sublinear B energy. This is an exact all-dimensional obstruction to that particular weakening of admissibility.

The missing constraints really matter: for n>=3, the square based at 0 in directions 2,3 is fully positive under this gauge. All its outside bits vanish, a_2=a_3=0 on the relevant edges, and sigma is constant on it. The gauge is therefore **not** admissible for the full problem.

## A simple fibre bound also stops short

For the related homogeneous family with a common constant curvature bit b, namely c_ij=b+L_i+R_j, let M_b(n) be the largest retained-edge count among admissible gauges. Fixing coordinates 1,n produces two internal fibres of each constant type b'=0,1, because b'=b+x_1+x_n. The internal graphs have the same middle-model curvature and are gauge-equivalent to the corresponding canonical models. On each extreme-coordinate face the curvature is constant b. Its retained-edge count is at most two if b=0 and at most three if b=1. Hence, without using any cross-fibre coupling,

    M_0(n) <= 2M_0(n-2)+2M_1(n-2)+2^(n-1),
    M_1(n) <= 2M_0(n-2)+2M_1(n-2)+3*2^(n-2).

These are valid upper-bound recurrences, not equalities or constructions. Their average error per two removed dimensions is 5/8 after division by 2^n, yielding at best an asymptotic density bound 5/8 by this uncoupled argument. They therefore do not prove the desired 1/2. Improving them requires additional compatibility between the four fibre gauges; that compatibility was not established here.

## Checks and stop decision

`python verify.py` uses integer arithmetic only. Through n=8 it checks the interface decomposition, the fermionic cancellation identity on every basis vector, the exact positive-edge count of the explicit endpoint gauge, satisfaction of every extreme-coordinate face constraint, and the explicit forbidden internal square. `checks.json` records the result. No enumeration of all gauges or large norm computation was run.

The proven splitting is available for a future proof, and the two shortcuts above have precise limitations. No all-face argument controlling B energy was found. This bounded route stops here rather than treating a reformulation as a solution.
