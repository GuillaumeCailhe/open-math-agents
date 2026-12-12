# A search barrier for Erdős 86: direction-dependent constant square parity

This is a restricted-family theorem, not a solution of Erdős 86 and not a claim to its prize. No bibliographic novelty is claimed without further checking.

Let H be a C4-free spanning subgraph of the n-dimensional hypercube. For each pair of distinct directions i,j, assume that the parity of the number of H-edges on an (i,j)-square is independent of the other n-2 coordinates. This assumption is stronger than C4-freeness. Denote that parity by d(i,j) in {0,1}; it may depend arbitrarily on n.

For every integer k>=2, write R=R(k,k). Then

    |E(H)| / (n*2^(n-1)) <= 1/2 + 1/(2*sqrt(k)) + (R-1)/(2*n).

In particular every sequence of such graphs has limiting upper density at most 1/2. No asymptotic counterexample to the prize problem belongs to this class.

## Even homogeneous blocks

Fix k directions with d(i,j)=0 for every pair, and fix all outside coordinates. In this k-cube, every square has an even number of retained edges. It cannot have four, since H is C4-free, so it has zero or two. There are binom(k,2)*2^(k-2) squares, each retained edge belongs to k-1 squares, and therefore

    (k-1)*|E(H_fiber)| <= 2*binom(k,2)*2^(k-2),
    |E(H_fiber)| <= k*2^(k-2).

The retained fraction is at most 1/2. The same argument works fiber by fiber; no symmetry of edge counts across outside coordinates is assumed.

## Odd homogeneous blocks

Fix instead k directions with d(i,j)=1 for every pair. On a fixed fiber let A be the real symmetric signed adjacency matrix of the complete k-cube: an edge has sign +1 if retained and -1 if deleted. Each square has product -1. The two length-two walks between vertices at distance two have opposite signs. Diagonal entries of A^2 are k, and all other entries vanish. Thus A^2=kI.

For the all-ones vector u, Cauchy-Schwarz gives

    |u^T A u| <= ||u||*||A u|| = sqrt(k)*2^k.

Since u^T A u is twice the signed edge sum,

    |E(H_fiber)| = k*2^(k-2) + (u^T A u)/4
                 <= (k+sqrt(k))*2^(k-2).

This is the retained fraction 1/2+1/(2*sqrt(k)). Odd square parity already implies C4-freeness on the fiber; no additional property is silently imposed here.

## Ramsey partition of all directions

Color the pairs of directions by d. Repeatedly choose a homogeneous k-set whenever at least R directions remain. This produces q disjoint k-sets and a remainder of r<R directions, with n=qk+r. The k-sets may have different colors, and no relation between different blocks is required.

For each block sum its fiber bounds over all 2^(n-k) assignments to the complementary coordinates. Its retained edges number at most (k+sqrt(k))*2^(n-2). Every edge belongs to exactly one direction block or to the remainder; the latter contributes at most r*2^(n-1). Consequently

    |E(H)| <= [q*(k+sqrt(k)) + 2*r]*2^(n-2),
    |E(H)|/(n*2^(n-1)) <= 1/2 + q*sqrt(k)/(2*n) + r/(2*n)
                         <= 1/2 + 1/(2*sqrt(k)) + (R-1)/(2*n).

First let n tend to infinity with k fixed, then let k tend to infinity. This proves the assertion uniformly even when the pair-coloring d changes with n. For an explicit dimension threshold one may use the standard Ramsey bound R(k,k)<=binom(2k-2,k-1).

## What this excludes, and what it does not

In particular, a signed edge pattern of the form

    sigma_i(x) = (-1)^(b_i + sum_j a_ij*x_j) * g(x)*g(x+e_i)

has square product (-1)^(a_ij+a_ji), independent of the square's base point. Here x_i=0, g takes values +/-1 and retained edges have sign +1. Thus arbitrary gauges of any fixed linear direction-dependent sign pattern are excluded as asymptotic counterexamples whenever their retained graph is C4-free. This includes the fully frustrated model as a special case; it is not a statement that all C4-free graphs have this representation.

Generic C4-free subgraphs may have square parities that vary with the remaining coordinates. That is exactly the unaddressed case. The Ramsey argument cannot simply color a pair of directions by one parity in that case, and it supplies no proof of the full prize statement.

The spectral identity is the same mechanism used for fully frustrated hypercubes in the literature. This note combines it with even-face counting and a standard Ramsey partition to delimit the search class. See Lujia Wang, arXiv:2611.14906, for the distinct fully frustrated problem; the scope of any novelty of this wider barrier remains to be checked.
