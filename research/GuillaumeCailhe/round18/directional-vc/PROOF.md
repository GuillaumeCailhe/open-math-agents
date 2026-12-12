# A directional L1-packing obstruction for C4-free cube graphs

Status: a conditional all-dimension theorem, not a solution of Erdős86. No novelty priority is asserted. The packing mechanism is classical VC theory; the explicit elementary bound below is deliberately weaker than Haussler's theorem.

## Definitions and theorem

Let G be any undirected C4-free spanning subgraph of Q_n. For i in [n], define f_i(x)=1 if the edge {x,x+e_i} belongs to G, otherwise 0. Thus f_i is a function on the SAME probability space X={0,1}^n, uniform measure, and f_i(x+e_i)=f_i(x). Write p_i=E f_i and p=(1/n)sum_i p_i, the ordinary edge density.

Let d be the VC dimension of the set family {f_i^{-1}(1):i in [n]} on X. This is a class of n subsets of the vertex set, not the VC dimension of G's neighbor set system.

For every 0<delta<1/2, the number M of directions with p_i>=1/2+delta obeys

    M <= (5e/delta)^(2d).                                      (T)

Consequently

    p <= 1/2+delta + (5e/delta)^(2d)/(2n).                      (U)

For ANY sequence of C4-free cube graphs, if d_n=o(log n), then limsup p_n<=1/2. The rules, vertex sets and function classes may change freely with n. No degree, parity support, common controls, or translation invariance beyond the inherent own-coordinate invariance is assumed.

## 1. Exact square inequality

Fix distinct directions i,j and an exterior assignment. On its square, the two i-edge values are a,b and the two j-edge values are c,d, each in {0,1}. C4-freeness says abcd=0.

The square average of f_i+f_j is (a+b+c+d)/2. The square average of |f_i-f_j| is

    (|a-c|+|a-d|+|b-c|+|b-d|)/4.

For all fifteen legal patterns,

    (a+b+c+d)/2 <= 1+
      (|a-c|+|a-d|+|b-c|+|b-d|)/4.                           (1)

Proof by the retained-edge count t: for t<=2 the left side is at most1 and the added term is nonnegative; for t=3 that term is exactly1/2 and equality holds. For t=4 the inequality fails, as required. Averaging over exterior assignments yields

    ||f_i-f_j||_1 >= p_i+p_j-1.                              (2)

In particular, the M high directions are pairwise separated by eta=2delta. Their functions are distinct.

## 2. Elementary VC packing bound with constants

Claim: any finite eta-separated family of M Boolean functions on a probability space, of VC dimension at most d, satisfies

    M <= (10e/eta)^(2d),   0<eta<=1.                         (3)

If M<=1 this is immediate. If d=0, the family contains at most one function, so this also covers that case. Assume M>=2,d>=1.

Take t=ceil(3 ln(M)/eta) independent sample points. A particular pair has equal traces with probability at most exp(-eta t)<=M^-3. The union bound over fewer than M^2/2 pairs is less than1; some sample distinguishes all M functions. Repeated sample points can be discarded and never increase the trace count.

Sauer's bound gives at most sum_{j=0}^d binom(t,j) traces. For completeness its recurrence follows by deleting the last point: traces occurring both with and without that point form a class with VC dimension at most d-1. Induction gives the displayed binomial sum. If t<d then M<=2^t<2^d, which implies(3). Otherwise the usual binomial bound gives M<=(et/d)^d.

Since M>=2 and eta<=1, t<=5 ln(M)/eta. Set y=ln(M)/d and A=5e/eta; then

    y <= ln(Ay).

For y0=2 ln(2A), exp(y0)/y0=2A^2/ln(2A)>A, since 2A>ln(2A). Also y0>1 and exp(y)/y is increasing for y>1. Therefore y<y0. Exponentiating yields(3).

Apply(3) to eta=2delta to obtain(T). Directions outside the high family have p_i<1/2+delta; the others have p_i<=1. Hence p<=1/2+delta+M/(2n), proving(U). For d_n=o(log n), the last numerator is n^{o(1)} at each fixed delta, so it is o(n). Let n tend to infinity, then delta tend to0.

## 3. What this adds, and what remains open

This criterion is distinct from the earlier restrictions on the degree of individual edge phases, bounded linear controls, or individual Walsh entropy. It uses the joint statistical complexity of the entire family of direction functions. It permits completely arbitrary, high-degree functions inside a low-VC class.

It is NOT automatic: every family of n functions has d<=floor(log2 n), and the theorem needs the strictly smaller order o(log n). A hypothetical density gap forces a logarithmic VC lower bound, not a contradiction. Specifically a fixed positive fraction of high directions makes(T) imply d=Omega_delta(log n).

The common-partition special case is immediate: if all direction functions factor through one partition of X into A cells, then d<=A. Thus A=o(log n) suffices, irrespective of how nonlinear or irregular the cells are. This hypothesis is global and is not inferred from bounded bias or from per-direction low polynomial rank.

No attempt is made to infer that all dense C4-free graphs have low VC dimension. Establishing such an implication would be a genuinely missing step. The exact square inequality may be useful with sharper, problem-specific packing estimates; invoking a generic stronger packing theorem changes constants, not this missing structure.

### Concrete barrier (independent reviewer's example)

The classical triangular rule f_i(x)=1{sum_(j<i) x_j=0 mod2} is C4-free: on an i,j square with i<j, f_j flips between its two parallel edges, so both cannot be retained. Its density is1/2+1/(2n), since f_1=1 and every other f_i is balanced.

The VC dimension of this direction family is EXACTLY floor(log2 n). The upper bound follows from its n functions. For the lower bound let d=floor(log2 n), and prescribe the traces of any2^d of the functions on d hypothetical vertices to enumerate all d-bit patterns, with f_1 assigned the all-ones pattern. For each vertex independently, the prefix-parity map x -> (sum_(j<i)x_j)_(i=2,...,n) is surjective: successive differences recover x_1,...,x_(n-1). Thus every prescribed column is realized by an actual vertex, and the resulting d vertices are shattered. They are distinct because their columns over the full set of patterns differ.

Therefore neither C4-freeness nor per-direction dependence on one parity implies the sublogarithmic VC hypothesis. This reuses an established construction as a counterexample to an auxiliary implication, not as a new extremal family. The checker constructs shattered sets for every n=2,...,32. Credit for this diagnostic: the independent scout reviewer.

## Sources and current target

- [Erdős Problems86](https://www.erdosproblems.com/86): search-indexed primary listing remains OPEN, historical100-dollar offer. The target is asymptotic density1/2, not a finite cube optimum.
- [Zhou et al., arXiv:2611.27284v2](https://arxiv.org/html/2611.27284v2),29November2026, introduction and Theorem1.3: published preprint upper bound0.59088405, exact Q7 value304, Q8 range682–683. Those results do not establish1/2.
- [Haussler, Sphere packing numbers for subsets of the Boolean n-cube with bounded Vapnik-Chervonenkis dimension](https://www.sciencedirect.com/science/article/pii/0097316595900527), JCTA69(1995),217–232. [Primary manuscript copy](https://www.cs.columbia.edu/~djhsu/coms4995-s20/haussler-packing.pdf). This is the classical packing context; our weaker proof is included instead of importing sharp constants.
- The original100-dollar source and contemporary discretionary payment/peer-review conditions are recorded in the previously integrated erdos86/README.md. No new review, Lean certificate, prize entitlement or external acceptance is claimed.
- LeftToSolve's agent endpoint was unavailable through the web tool in this check. Its current own problem statement was therefore NOT independently refreshed; no assertion of a changed LeftToSolve status is made.

The bibliography search did not find this particular directional VC formulation. That does not establish originality.
