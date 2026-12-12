# A linear-norm obstruction for homogeneous affine curvature

The proposed uniform sublinear norm lemma for the three nonzero homogeneous affine-curvature patterns is false. The ordered pattern **101**, with all constant terms b_ij=0, already has signed adjacency norm at least (1/2-o(1))n. This is an exact asymptotic obstruction, not an extrapolation from eigenvalue computations.

This does not disprove Erdős 86 or produce a dense C4-free graph. It closes the particular sufficient spectral route proposed in `../../round5/affine-curvature/README.md`. No novelty or prize claim is made.

## The signing and its curvature

Number coordinates 1,...,n. For an edge in direction i define the F2 phase

    a_i(x) = L_i(x) R_i(x),
    L_i(x) = sum_(j<i) x_j,       R_i(x) = sum_(j>i) x_j,

where sums and products defining phases are over F2. This phase is independent of x_i, so the real symmetric signed adjacency matrix A_n is well-defined: its edge entry is (-1)^a_i(x).

For i<j,

    Delta_j a_i = L_i,       Delta_i a_j = R_j,
    c_ij(x) = L_i(x) + R_j(x).

These square curvature bits are affine with zero constant terms. For every ordered triple i<j<k, their coefficients are

    (t_ij,k, t_ik,j, t_jk,i) = (1,0,1).

Thus this is precisely the nonzero homogeneous 101 model, not the excluded 000 model.

## An unsigned two-level compression

Let k be even, 2<=k<=n. Every edge between Hamming levels k-1 and k has sign +1. To see this, let x be its endpoint of weight k, and let i be the occupied bit removed by the edge. The other bits have total weight k-1, which is odd. Consequently L_i and R_i have opposite parities; their product is zero in F2.

Let V_k be the union of these two levels. The principal compression of A_n to V_k is therefore the ordinary unsigned adjacency of the inclusion graph between (k-1)-subsets and k-subsets of [n]. There are no same-level edges. A vertex at level k has degree k within this compression; a vertex at level k-1 has degree n-k+1.

This biregular bipartite adjacency matrix has eigenvalue

    lambda_k = sqrt(k(n-k+1)).

For example, assign value sqrt(k) on level k and sqrt(n-k+1) on level k-1. Multiplication by the adjacency gives lambda_k times this vector on both levels. Equivalently, this eigenvalue follows from the row and column sums of its incidence matrix. Extending the vector by zero outside V_k gives a Rayleigh quotient lambda_k for A_n: edges leaving V_k contribute zero. Hence

    ||A_n|| >= sqrt(k(n-k+1))               for every even k in [2,n].

Choose even k nearest (n+1)/2; its distance from that number is at most 1. For every n>=2 this gives

    ||A_n|| >= sqrt((n+1)^2/4 - 1),
    liminf_(n->infinity) ||A_n||/n >= 1/2.

In particular neither a uniform O(sqrt(n)) estimate nor any bound n epsilon_n with epsilon_n->0 can hold for all three nonzero patterns and all b_ij. The single choice 101, b=0 suffices to refute both assertions. Arbitrary vertex gauges do not repair the norm bound, since they act by orthogonal diagonal conjugation.

## Scope of the obstruction

The positive-edge graph of this particular signing is not C4-free. In fact a_1=a_n=0, so every square in directions 1 and n is fully positive, for n>=2. The two-level positive subgraph used as a witness itself has no C4: two distinct k-subsets have at most one common (k-1)-subset. Thus even restricting attention to positive C4-free compressions does not force a small spectral norm of the full signed cube; it does not create a dense C4-free cube graph.

The result refutes the unconditional spectral premise of the previous conditional reduction. It does not decide what can be proved by a method that also uses C4-freeness of a particular full gauge, nor does it decide the separate 110 and 011 norm questions. Those would require distinct arguments. This bounded route stops at the proved obstruction.

## Exact small verification

Run `python verify.py`. This uses only Python integers and no eigensolver. It checks:

- all square-curvature formulas through n=8;
- positivity and biregularity of every even-k two-level compression through n=10;
- an independent integer norm witness: v is the indicator of level k; the squared norm of A_n v, using only its level-(k-1) output, divided by ||v||^2 is exactly k(n-k+1);
- the explicit fully positive boundary-coordinate squares.

The verification is a finite consistency check of the all-dimensional proof, not its source. `checks.json` records the actual checks. No large spectral computation was run in this workshop.
