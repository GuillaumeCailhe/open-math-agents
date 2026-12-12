# Fixed-bias cubic route: exact local affine certificates

All functions and degrees below are over F_2. This campaign does not prove a global alignment theorem for fixed-bias cubic edge phases. It proves an ambient-dimension-independent certificate for the local quadratic systems arising on control fibres, and a sharp two-factor alignment lemma. No nonlinear independence is assumed.

## 1. An empty quadratic system has bounded affine certificates

Let P_1,...,P_k be Boolean polynomials of degree at most two on any finite-dimensional affine F_2 space A. Suppose there is no x with all P_i(x)=0. Then A has a partition into at most2^{k^2} affine subspaces, each of codimension at most k^2 in A, with this property:

    On each part, some nonempty XOR of the original P_i is constantly1. (1)

The XOR may vary between parts. The partition and certificate are exact. There is no claim that one global affine relation suffices.

### Quadratic facts used

For a quadratic P, its alternating polar form is

    B_P(a,b)=P(a+b)+P(a)+P(b)+P(0).

Its rank R is even. The normalized sign bias mu(P)=E(-1)^P is either0 or has absolute value2^{-R/2}. A nonconstant quadratic therefore has absolute bias at most1/2. Moreover every quadratic, including balanced ones, depends on at most R+1 affine linear forms. Indeed its Walsh support is an affine translate of the orthogonal complement of rad B_P, of dimension R; its linear span has dimension at most R+1. These facts follow by averaging autocorrelations; they agree with [Carlet, Section5.2.1, Proposition55 and the Walsh-support discussion](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf#page=194). Balanced linear offsets are included.

### Proof of the certificate theorem

Work recursively on a current affine part A'. If an XOR of the P_i is constantly1 there, record that part and its certificate. Otherwise the span of their restrictions contains no constant1. Let d be its dimension modulo constants; all constant relations are then zero, so choose d basis functions Q_1,...,Q_d computing the restrictions by linear combinations. The event P_i=0 for all i is exactly Q_j=0 for all j.

If every nonzero combination Q_lambda has polar rank at least2d, then the zero-atom identity and Gauss bound give

    Pr(Q_1=...=Q_d=0)
      =2^{-d}[1+sum_{lambda!=0}mu(Q_lambda)]
      >=2^{-d}[1-(2^d-1)2^{-d}]>0,

contradicting the hypothesis. Thus some nonconstant combination has polar rank at most2d-2, and depends on at most2d-1 affine linear forms. Partition A' by the values of those forms. On a part where this combination equals1, finish. On a part where it equals0, its formerly nontrivial linear relation reduces the dimension d by at least one. If another odd constant relation appears, finish there too.

Along any unfinished branch d decreases each time. The total additional codimension is at most

    (2k-1)+(2k-3)+...+1=k^2.

The recursion must finish: d=0 without a constant1 relation would mean all original P_i vanish. All parts are affine and disjoint and cover A. Each final part has relative measure at least2^{-k^2}, so there are at most2^{k^2} parts. This proves(1) in every ambient dimension.

This is stronger than merely saying that one low-rank combination exists: it converts the missing atom into bounded-codimension affine parity certificates. It still supplies separate certificates for separate local systems, not a shared global partition for many edge directions.

## 2. Application to a pair of controlled cubic edge phases

Let H be C4-free in Q_n, with edge exponents q_i invariant under the i flip. Suppose each relevant q_i is quadratic on the fibres of its individual parity-control space U_i, with dim U_i<=r. Such individual controls for a cubic of bias at least epsilon>0 follow, with r bounded in terms of epsilon, from [Haramaty--Shpilka, Theorem1](https://arxiv.org/pdf/0908.2853): condition on all its boundedly many linear factors. The theorem is over prime fields and includes F_2. Apply it on the n-1 variables excluding i, so the original controls and factors can be chosen independent of that coordinate.

Fix a pair i,j and a nonempty affine fibre A of U_i+U_j. On A all four functions

    q_i(x), q_i(x+e_j), q_j(x), q_j(x+e_i)                 (2)

are quadratic: a translation takes an individual-control fibre to another such fibre. The original square condition says these four functions have no common zero. Theorem1 therefore partitions A into at most65536 affine parts of additional codimension at most16. On each part a nonempty XOR of the four functions in(2) equals1 identically. The total codimension in the original cube is at most2r+16.

Consequently, for every fixed epsilon>0 and every such pair of epsilon-biased cubic directions, one has an exact affine decision-tree certificate of depth at most16 beyond their bounded individual controls. The witnesses may depend on the pair, its control values and the branch. No global alignment, o(n) coloring, or compatible simultaneous refinement has been established by this argument.

The low-rank certificate automatically handles linear differences created by translations; those differences are not silently treated as independent quadratic factors. It does not solve the problem of aligning the new affine queries across many pairs.

There is also a quantitative link to regularity before making the decision-tree refinement. On a pair-control cell of codimension c<=2r, either an odd constant relation already holds, or a nonconstant combination of the four restrictions has polar rank at most6. For any global quadratic representatives of those branches, that combination has ambient polar rank at most6+2c<=6+4r: restriction to codimension c can lower a bilinear rank by at most2c, by deleting c rows and c columns in an adapted matrix. Translation differences can themselves be such witnesses, so this necessary rank bound is not by itself a simultaneous alignment theorem.

## 3. A sharp exact two-factor alignment lemma

Let A,B be quadratics on any finite F_2 space, with no common zero. Then

    mu(A)+mu(B)+mu(A+B)=-1.                               (3)

If both polar ranks are at least6, their biases have absolute value at most1/8. Equation(3) forces mu(A+B)<=-3/4. A nonconstant quadratic has absolute bias at most1/2, so A+B is constantly1. Thus the two high-rank factors are EXACT complements, not merely approximately correlated.

The threshold6 is sharp among even polar ranks. On four variables put

    A=1+(1+x)z+(1+y)w,
    B=A+1+xy.

Both polar ranks are4 and both biases are-1/4. If x=y=1 then A=B=1. Otherwise A+B=1, so there is still no common zero, yet A+B is not constant. The bias calculation conditions on x,y: only their11 fibre has a nonzero mean, equal to-1. The rank statements follow from the explicit nonsingular four-by-four polar matrices.

### Actual cubic graph interpretation at fixed bias

Use two edge coordinates s,t and arbitrary auxiliary coordinates z. Set

    q_s=t A(z),  q_t=s B(z),

and delete all edges in other directions. The graph is C4-free if and only if A,B have no common zero: its only possibly complete squares are the s,t squares, with exponents0,A,0,B. Its two directional sign biases are(1+mu(A))/2 and(1+mu(B))/2.

For the sharp rank4 example both biases equal3/8, independent of ambient dimension. Padding by unused auxiliary coordinates gives an actual infinite family with those fixed biases. It refutes the proposed local strengthening 'rank at least4 forces complementary quadratic factors.' It does NOT refute a global fixed-bias extraction theorem: there are only two retained directions and the total graph density tends to zero.

For ranks at least6, the preceding lemma proves complementary-factor alignment for this two-axis subclass. For example A=sum_{a=1}^r u_av_a and B=A+1, r>=3, give ranks2r and sign biases(1+2^{-r})/2,(1-2^{-r})/2, uniformly positive. This is a local structural lemma, not an extension to an unbounded family of directions.

## 4. Regularization source: what can and cannot be imported

[Khodabandeh--Shinkar, *On Sampling Lower Bounds for Polynomials*, Theorem5.2](https://arxiv.org/pdf/2605.00995) supplies bounded refinements of a polynomial-factor subfamily, forming a sunflower with pairwise regular unions. This repairs the false inference that independent polynomial coefficients alone imply independent evaluations. It does not explicitly preserve edge-coordinate invariance of individual factors or closure under the translations in(2).

There is a controlled projection step, but also a precise obstruction. To make a refined factor compute q_i without using x_i, replace each factor P by P|_{x_i=0}, since q_i=q_i|_{x_i=0}. For quadratic P,

    P+P|_{x_i=0}=x_i D_iP,

which depends on at most two linear forms. A combination originating from two different factors therefore loses at most four units of linear functional rank under their two coordinate projections, as long as its unprojected combination was nonzero. But a shared core polynomial Q splits into Q|xi0 and Q|xj0, whose difference is low rank even when both have arbitrarily high rank. Thus whole-union regularity is NOT preserved automatically.

For a direct algebraic example, take Q_r a nondegenerate paired quadratic on2r auxiliary variables, additional independent a,b,s,t, and C=Q_r+sa+tb. Its polar rank is2r+4. The two projections C|s0 and C|t0 each have rank2r+2, but their difference sa+tb has rank4. This is an obstruction to an unrestricted preservation claim about projected refinements, not a counterexample graph or a contradiction of the cited theorem.

The bounded affine certificates in Section2 are a valid way to expose local relations rather than assume independence. Aligning these pair-dependent certificates, or preserving a common core with a controlled translation action, is still missing. No complete fixed-bias cubic extraction, unrestricted Erdos86 bound, general gauge conclusion, priority claim or prize entitlement is asserted.
