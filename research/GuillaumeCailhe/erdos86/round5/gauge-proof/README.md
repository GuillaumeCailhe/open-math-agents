# Gauge proof investigation: exact positive and negative results

12 December 2026. **The general gauge lemma and Erdős86 remain unresolved.** This branch proves the lemma for one edge defect from an all-odd orbit, proves a conditional multi-defect estimate with its missing energy hypothesis left explicit, and gives an infinite obstruction to replacing global optimization by bounded-support local optimization. No new finite search campaign, publication or prize claim. Arguments were developed collaboratively with the root; the Hamming-code construction is classical, and no bibliographic novelty or entitlement to a cash award is asserted.

The general target is: in each gauge orbit containing a C4-free graph, an admissible edge-maximizing gauge can be chosen with D≤0; alternatively a uniform asymptotic D=o(n²2^n) estimate on the relevant dense maximizers would suffice. Gauge switches toggle vertex cuts. Here N=2^n, F=binom(n,2)N/4, and D=a0−aopp counts empty squares minus opposite-pair squares.

## 1. A square functional valid even for illegal intermediate graphs

For any cube subgraph X, define

    Phi(X)=.5 sum_v d_X(v)²−n e(X)+F.

Then

    Phi(X)=D(X)+a4(X),                              (1)

where a4 counts full squares. Indeed the contribution of a square is c−k+1, with k its retained edges and c its adjacent retained edge pairs. For empty/single/adjacent-pair/opposite-pair/three/full patterns these contributions are1,0,0,−1,0,1. Every edge belongs to n−1 squares and every adjacent pair to one square. Thus Phi=D for legal graphs and Phi=0 for all-odd graphs, whose faces each have one or three edges.

If an absent edge uv is added to H, then

    Phi(H+uv)−Phi(H)=d_H(u)+d_H(v)−n+1.             (2)

If a retained edge is removed, the difference is n+1−d_H(u)−d_H(v). These identities do not assume either intermediate is legal.

## 2. Unconditional theorem: one edge defect, every dimension

Let O be the gauge orbit in which every square has odd retained-edge parity, let M=max_(H in O)e(H), and fix an edge e. Let O_e={H△{e}:H in O}. **Every admissible edge-maximizer in O_e has D≤0. Its edge count is M−1 or M.**

All gauges in O are admissible. Cube automorphisms preserve O: two edge sets having identical face parities differ by a cut. To see this last fact, sum their difference along a path from0 to each vertex. Swapping adjacent coordinate steps changes that sum by a face parity, zero; backtracks cancel. Paths therefore define a vertex potential whose cut is the edge-set difference. Since cube automorphisms act transitively on edges and a maximizer has some retained edge, an old maximizer containing the prescribed e exists. Removing e gives an admissible member of O_e with M−1 edges. Consequently the new maximum M_e is at least M−1.

For any old maximizer H, every vertex switch is legal and changes its edge count by n−2d_H(v), so d_H(v)≥ceil(n/2). If uv is retained, switching BOTH endpoints changes its edge count by

    2n+2−2(d_H(u)+d_H(v)).

Hence d_H(u)+d_H(v)≥n+1. This two-vertex inequality is what removes a possible even-dimension exception.

Take any new admissible maximizer G.

* If e is absent in G, H=G+e lies in O and has M_e+1≥M edges, so H is an old maximizer and M_e=M−1. By(1),(2), D(G)=n+1−d_H(u)−d_H(v)≤0.
* If e is present in G, H=G−e is all-odd. Every incident square of H has one or three retained edges and misses e. Legality of G forbids the three-edge case, so those squares pass from one to two retained edges. None becomes empty; other faces stay odd. Therefore D(G)≤0.

Finally M_e cannot equal M+1: that would be a legal addition to an old maximizer, forcing d_H(u)+d_H(v)≤n−1 by counting its n−1 incident one-edge faces. Old vertex optimality gives a contradictory sum at least n. Since toggling one edge changes the count by one, M_e≤M+1, proving M_e∈{M−1,M}.

For n=1 the statement also follows directly, with no squares. This theorem explains the round4 Q5 one-defect computation, but it does not cover arbitrary flux patterns or multiple defects. No novelty claim is made.

## 3. Multi-defect estimate with the actual deficit retained

Let H be any all-odd gauge, let M be the maximum of its all-odd orbit, and put delta=M−e(H). Let G=H△T be admissible. Write a=|T\E(H)| for additions, r=|T∩E(H)| for removals, and k=a+r. Then

    D(G) ≤ r floor(delta/2)+ar+binom(a,2)+binom(r,2). (3)

This estimate does NOT require G to be a maximizer. The deficit delta is an input, not a proved O(k) quantity.

For a removal uv, the two-endpoint gauge of H is still all-odd and has at most M edges. Thus 2n+2−2(d_H(u)+d_H(v))≤delta. By(2), its single-deletion Phi contribution is at most floor(delta/2).

For an addition e, let b_e be the number of its old incident three-edge squares. The old endpoint-degree sum is at most n−1+b_e: each old one-edge face contributes at most one adjacent endpoint edge, and each old three-edge face contributes two. Its single-addition Phi contribution is consequently at most b_e. Every such three-edge face must contain a removed edge of T; otherwise G would contain all four edges. Two distinct cube edges share at most one square, so b_e≤r.

Expand the quadratic functional(1) around H. With s_e=+1 for an addition and−1 for a removal,

    Phi(G)=sum_(e in T) Phi(H△{e})
       +sum_v sum_({e,f} subset T incident at v) s_e s_f.

Mixed-sign interactions are nonpositive. Positive interactions are at most binom(a,2)+binom(r,2), since two distinct edges share at most one endpoint. Summing the preceding bounds proves(3).

If delta≤2a were established separately, then(3) would give

    D(G)≤binom(k,2)+ar≤binom(k,2)+floor(k²/4).

**That energy-gap hypothesis is not established for arbitrary defect sets.** In particular the tempting bound M_new≥M−k was not proved. Deleting T from an old maximizer is generally outside the T-toggled gauge orbit: absent defect edges would be added, not deleted. An old maximizer cannot be assumed to contain all T, for instance if T contains an entire face. This is a gap in that proposed argument, not a counterexample to the unproved Lipschitz bound itself. No unconditional O(k²) result is claimed. Even such a conditional estimate requires very strong proximity, k=o(n sqrt(N)), to imply the desired asymptotic D=o(n²N); no reduction of arbitrary graphs to that regime is available.

## 4. Infinite obstruction to local replacements for global optimality

Let m≥2,n=2^m−1. Index cube coordinates by the nonzero vectors i∈F2^m (integers1,...,n). Define the binary Hamming code

    C={x : xor_(i with x_i=1) i=0}.

Its cardinality is N/(n+1). Every non-code vertex v has nonzero syndrome i and is adjacent to the unique codeword v△{i}. Two codewords cannot have distance1 or2, since no nonzero column or sum of two distinct columns is zero. Thus the cut H=delta(C) is a disjoint union of stars: centers degree n, all other vertices degree1. In particular it is C4-free and

    e(H)=nN/(n+1),
    D(H)=n(n−1)(n−3)N/[8(n+1)].                     (4)

For the second formula, a square contains at most one codeword. If it contains one, it has exactly two adjacent retained edges; otherwise it is empty. There are |C|binom(n,2) nonempty faces and F faces in total, giving(4). In particular D/(n²N)→1/8 along these dimensions.

Nevertheless **every nonempty admissible gauge switch with support smaller than(n+1)/2 strictly decreases the edge count.** Here support refers to the actual switched vertex set; complementary sets give the same cut.

Proof. Let v be a leaf with syndrome i. The labels other than i partition into(n−1)/2 disjoint pairs {j,k} with j xor k=i. For each pair,

    v, v△{j}, v△{j,k}, v△{k}

is a square whose opposite vertex w=v△{j,k} is a codeword. Exactly the two edges at w are retained, and both edges at v are absent. The(n−1)/2 squares are pairwise disjoint outside v. If a switch set S contains v, admissibility requires S to meet the other three vertices of EACH such square; otherwise switching v alone on that square makes it full. Therefore |S|≥1+(n−1)/2.

A smaller admissible S can contain no leaf, hence consists only of codeword centers. Switching these centers deletes exactly n|S| original edges and adds none. It strictly decreases e(H).

Thus even edge optimality under every admissible move of support o(n) cannot imply D=o(n²N), and secondary squared-degree minimization has no equal-energy move to use at this trap. This does not refute the global gauge lemma: H lies in the empty-graph orbit, whose true maximum is nN/4. The familiar level-parity cut attains it; all legal cuts have at most two retained edges per face, proving the upper bound. Every such global maximizer has no empty face, hence D≤0.

The trap has density2/(n+1), tending to zero. It therefore does not exclude an argument that independently assumes a dense global maximizer. Its precise conclusion is that bounded-support or sublinear-support local optimization cannot replace the global requirement.

## Verification and remaining gap

`python verify.py` checks the square functional and multi-defect expansion on small explicit all-odd examples, with a rigorously established old optimum rather than a numerical optimizer. It checks the Hamming construction, degrees, face counts and the disjoint blocking-square certificates for m=2,3. These are regression checks of the analytic proofs, not a new dimension search or evidence extrapolated to all n.

The one-edge theorem is a real but restricted positive result. Estimate(3) keeps the missing energy gap visible. The Hamming family rules out a local shortcut, while leaving the dense/global problem open. No general norm inequality or asymptotic resolution emerged in this branch.
