# Half density for one linear-times-quadratic term plus an affine offset

12 December 2026. All polynomial functions are over F2, with algebraic degree referring to the unique multilinear Boolean polynomial. This proves a restricted-class theorem for Erdős86. It does not prove the all-cubic or unrestricted conjecture, and makes no novelty-priority or prize claim.

## The theorem and finite quantifiers

Let H be a C4-free subgraph of Q_n. Write its directional edge sign as h_i(x)=(-1)^{q_i(x)}, with retained edges h_i=+1, and p_i=(1+E h_i)/2. Assume

`q_i=L_i Q_i+ell_i`,                                  (1)

where L_i,ell_i are affine linear and Q_i is quadratic. All factors may depend on n,i and need not have bounded coordinate support or bounded quadratic rank. Only the product-plus-offset q_i is initially required to be invariant under flip_i. Then

`limsup_(n→∞) p(H_n)≤1/2`.                            (2)

In fact for each fixed delta∈(0,1/2) there is a finite T(delta), independent of n and of all coefficients, such that at most T(delta) directions have p_i>1/2+delta. Formula (1) need only hold for those high directions; other directions may be arbitrary.

We give explicit but enormous constants. Define the already proved parity-sunflower recurrence

`F(0,k)=k`,

`F(r,k)=(k−1)+(2^(r(k−1))−1)F(r−1,k)`.

Put

`k=ceil(2/delta)`, `r_Q=ceil(log2(k²))`, `C_Q=F(r_Q,k)−1`,

`m=max(2, floor(3/(2delta))+1, ceil(2C_Q/delta))`,

`r_J=2+ceil(log2(delta^(−2)))`,

`T(delta)=4^(4m)+F(r_J,k)−2`.                           (3)

Then

`p(H)≤1/2+delta+T(delta)/(2n)`.                         (4)

Fix delta before n→∞, then let delta→0. No complexity parameter is allowed to grow secretly with n.

## Inputs already proved in earlier workshops

The parity-sunflower theorem in round5/parity-sunflower/PROOF.md supplies:

1. Among F(r,k) parity spaces of dimension≤r, k form a strong sunflower; the corresponding C4-free edge functions satisfy sum p_i≤k/2+1/2.
2. Every C4-free graph in Q_s with quadratic edge phases satisfies

`p≤1/2+1/(2k)+(F(r_Q,k)−1)/(2s)`.                       (5)

These statements allow direction-dependent coefficients and are applied in the original cube coordinates. Their proofs use linear conditional independence, not independence of quadratic evaluations. The quadratic Gauss fact used below is also proved there: a quadratic sign with nonzero bias mu depends on at most 2log2(1/|mu|) linear parities. Its affine Walsh support contains frequency0 and hence is a linear space when the bias is nonzero.

First retract each factor to xi=0: replace L_i,Q_i,ell_i by their restrictions under x→x+xi e_i. Their degrees do not increase and (1) remains identical because q_i is an edge function. Thus all factors may henceforth be assumed individually independent of xi. This is a coordinate retraction, not a general linear change of the hypercube.

## Lemma 1: pure gates admit only boundedly many high directions

Suppose a selected set of directions has q_i=L_i Q_i. For i<j color the unordered pair {i,j} by the ordered bits

`(coefficient of xj in L_i, coefficient of xi in L_j)`.

There are four colors. The ordinary four-color Ramsey bound guarantees a monochromatic set I of m directions if the selected set has at least 4^(4m) members. The coarse bound follows, for example, by the usual greedy monochromatic-neighborhood construction. Keep the natural coordinate order on I, choose its m directions, and fix all outside coordinates arbitrarily. The restricted graph is still C4-free. Its gates have constants depending on the chosen outside assignment, but the cross-coefficient pattern is unchanged.

We exclude all four homogeneous patterns, averaging over outside assignments only after the corresponding uniform fibre bound.

### Pattern (0,0)

Every L_i is constant on this I-fibre. Hence every restricted q_i is either0 or a quadratic polynomial. By (5), its density is at most

`1/2+1/(2k)+C_Q/(2m)≤1/2+delta/2`.

This contradicts the mean density of the selected directions, each originally greater than1/2+delta. The mean of the I-fibre densities equals the mean of the original p_i, since every fibre has the same number of edges in each selected direction. A high density on each individual fibre is NOT assumed.

### Pattern (1,1)

For every i, L_i is a nonconstant affine form on the fibre, so exactly half its edges have L_i=0. All those edges are retained. Call retained edges with L_i=1 bad-branch edges.

At any vertex, two retained bad-branch edges in directions i,j would have L_i=L_j=1 there. The opposite i-edge has gate0 because flip_j changes L_i; the opposite j-edge also has gate0. Both are retained automatically, making a C4. Thus retained bad-branch edges form a matching. There are at most2^(m−1) of them. Adding the m2^(m−2) known good-branch edges gives

`sum_(i∈I)p_i≤m/2+1`.                                 (6)

This uses neither normalization of the affine constants nor a rank assumption on Q_i. Since m delta>3/2, (6) contradicts the high-direction mean.

### Pattern (0,1), and (1,0) by reversing the order

Relabel the selected coordinates 1,...,m in increasing order. The gates on the fibre have exactly the form

`L_j=a_j+x1+...+x_(j−1)`.

For j≥2 their good-branch edges have density1/2; L_1=a_1 is constant and p_1≤1.

If a retained bad-branch j-edge is based at x and some i<j has L_i(x)=0, then both i-edges of that ij-square have gate0, because L_i ignores xj. The opposite j-edge has gate0 because L_j uses xi. All four edges would be retained. Therefore a retained bad-branch j-edge requires

`L_1(x)=...=L_j(x)=1`.

The affine forms L_2,...,L_j have independent linear parts: their coefficient matrix on x1,...,x_(j−1) is triangular with ones on its diagonal. Consequently the probability of the preceding event is at most2^(−(j−1)), including arbitrary constants and the possibility that L_1=0 makes it impossible. Hence

`sum_(i∈I)p_i≤1+(m−1)/2+sum_(j=2)^m 2^(−(j−1))`

`=m/2+3/2−2^(−(m−1))`.                               (7)

The first gate is NOT presumed balanced. The coefficient3/2 is deliberately loose and handles both values of this constant. Again m delta>3/2 excludes the selected high directions.

Thus there are at most4^(4m)−1 high pure-gate directions. Constant gates cause no exception: they fall under pattern(0,0), and on the other patterns the calculations above already handle all possible constants.

## Lemma 2: an affine offset gives a complete high-bias trichotomy

Consider one high direction with (1), so E(-1)^q>2delta.

If L is constant, q is quadratic and its nonzero bias gives parity-support dimension at most2log2(1/(2delta)), which is within r_J.

Suppose L is nonconstant and restrict ell to the affine hyperplane L=0.

- If this restriction is constantly0, the affine function ell is cL for c∈F2. Therefore q=L(Q+c) is a pure gate.
- If it is constantly1, q=1 on half of the cube. Its positive-edge fraction is at most1/2, contradicting the high-direction hypothesis.
- If it is nonconstant, the sign (-1)^ell is balanced on L=0. Writing mu_b for the conditional sign mean on L=b gives mu_0=0 and mu_1=2E(-1)^q>4delta. In particular this third case is empty if delta≥1/4.

In the third case q restricted to L=1 is quadratic. By the Gauss fact it depends on at most

`R<2log2(1/(4delta))`

linear parity coordinates of that affine hyperplane. Extend these affine parities to the whole space. On L=0 the phase is ell; on L=1 it is determined by the R extended parities. Thus the full phase is a Boolean function of L,ell and those R parities. Its parity-span dimension is at mostR+2≤r_J. Affine constants are absorbed into the truth table and do not add dimensions. If working on the n−1 coordinates other than i, every parity extension can be chosen there; alternatively the actual Walsh-support span lies in ai=0 by edge invariance.

This proves the required partition of high directions into pure gates and bounded-parity directions. It does NOT extend to an arbitrary quadratic offset: on L=0 such an offset need not be balanced or constant, which is the exact feature used here.

## Completing the count

Lemma1 bounds the pure-gate high directions by4^(4m)−1. If F(r_J,k) bounded-parity high directions existed, their sunflower would satisfy sum p_i≤k/2+1/2, but their high biases give sum p_i>k/2+k delta, impossible since k delta≥2. Thus that class has at mostF(r_J,k)−1 members. Their sum is T(delta) in (3).

Every other direction has p_i≤1/2+delta, while an exceptional direction has p_i≤1. Averaging gives (4), including the trivial regime T(delta)>n. The theorem follows.

## Precise scope

This adds a further class beyond merely bounding individual parity dimension: one affine-linear factor times an arbitrary-rank quadratic, with an affine offset. It is not a literal superset of every earlier bounded-parity perturbation class; the proved classes can be combined by partitioning high directions. A product LQ may have arbitrarily large parity dimension even with fixed bias; the proof handles its joint gate patterns instead of bounding that dimension individually. It does not handle a bounded SUM of two such products, LQ plus an arbitrary quadratic offset, all cubics, arbitrary gauges, or unrestricted Erdős86. No independence of polynomial evaluations, novelty priority or prize entitlement is asserted.
