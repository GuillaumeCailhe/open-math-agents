# Local compatibility versus global alignment of cubic controls

All algebra below is over F_2. This note gives a sufficient local-control criterion and a graphical obstruction to automatic global alignment. It does not prove the half-density conjecture for all cubic edge phases.

## 1. A control-interaction criterion

Let C_t be the class of exponents Q+G(M_1,...,M_t), with Q quadratic, M_j affine linear and G arbitrary. Let H be C4-free in Q_n, with directional edge exponents q_i invariant under flip_i. Suppose that for each i there is an individual parity space U_i such that q_i belongs to C_t on every U_i fibre. The same fixed t is used for every direction.

By the affine retraction lemma, replace U_i with U_i^0={a in U_i:a_i=0} without changing this assertion. That lemma retracts a U_i^0 fibre to one U_i fibre by x->x+(a.x+c)e_i when a_i=1, and uses q_i(x+e_i)=q_i(x). The class C_t is closed under affine pullback.

Define a simple graph D on the direction set. Join i to j if some a in U_i^0 has a_j=1 OR some b in U_j^0 has b_i=1. If D has a proper coloring with chi colors, then, with the constants from the earlier parity-sunflower theorem,

    p(H)<=1/2+1/(2m)+chi C_t(m)/(2n),                      (1)
    C_t(m)=F(2t+ceil(log_2(m^2)),m)-1,
    F(0,m)=m,
    F(r,m)=(m-1)+(2^{r(m-1)}-1)F(r-1,m).

Proof. In any color class I, every form in U_i^0, for i in I, has zero coefficient at all coordinates of I. On every coordinate subcube with free directions I, these forms are constant. Hence all its edge exponents belong to C_t. The previous finite C_t theorem bounds their total directional density by |I|(1/2+1/(2m))+C_t(m)/2. Average over outside coordinates and sum over color classes. This gives (1) without conditioning on a nonlinear factor or asserting independence of quadratic evaluations.

For fixed t and chi_n=o(n), fixing m then taking n->infinity and m->infinity proves asymptotic density at most1/2. One concrete sufficient condition is that the union of coordinate supports of U_i^0 has size at most D_n for every i, with D_n=o(n). The directed support graph has at most D_n|S| arcs within any vertex set S, so its undirected version has a vertex of degree at most2D_n in each induced subgraph. Greedy coloring uses at most2D_n+1 colors. Coordinate support, not linear dimension, is the hypothesis here.

The coloring criterion is an alternative to placing all controls in one common parity space. It is not claimed to follow from small functional rank or from C4-freeness. A common-control theorem and this criterion can also be combined by partitioning directions by their common-control evaluation functional first, then coloring the remaining local interactions.

## 2. A graphical family with one local control per direction

Let n=2B with B>=2, in coordinate order u_1,v_1,u_2,v_2,...,u_B,v_B. Put

    R(x)=sum_{a<b} u_a v_a u_b v_b,
    ell_i(x)=sum_{j<i}x_j,
    q_i(x)=ell_i(x)+D_iR(x)+c_i,

where c_i are direction-dependent constants chosen below. Here D_iR=R(x)+R(x+e_i). It is independent of coordinate i. In particular

    D_{u_a}R=v_a sum_{b!=a}u_bv_b,
    D_{v_a}R=u_a sum_{b!=a}u_bv_b.                          (2)

Choose U_{u_a}=<v_a> and U_{v_a}=<u_a>. On each such one-control fibre, (2) is quadratic. The interaction graph D is the perfect matching u_a--v_a, with chi=2. Thus (1) applies with t=0, regardless of the ranks of the displayed quadratic factors.

This graph is C4-free for a stronger, already familiar reason: its square curvatures are all odd. The canonical phases ell_i have square product -1. A vertex gauge (-1)^R contributes D_iR to the phases and cancels around every square. The constants c_i occur twice on each square and also cancel. Hence no square has four retained edges. The family is used here as a barrier to an alignment lemma, not as a novel construction mechanism outside previously excluded families.

## 3. Biases and density: the fixed-threshold limitation

Before choosing c_i, direct conditioning on the partner coordinate gives

    E(-1)^{q_{u_1}}=1/2+2^{-B},
    E(-1)^{q_{v_1}}=1/2-2^{-B},
    E(-1)^{q_{u_a}}=(-1)^{a-1}2^{-B},  a>=2,
    E(-1)^{q_{v_a}}=(-1)^a 2^{-B},      a>=2,

with c_i=0 in these formulas. For example, on the partner-zero fibre the cubic vanishes, and on the partner-one fibre it is a nondegenerate paired quadratic on 2(B-1) variables. Its modulation by the prefix parity changes its Gauss sign by (-1)^{a-1}.

Now set c_i=1 precisely when the preceding mean is negative. Every direction has strictly positive bias. The exact retained-edge density is

    p(H)=1/2+[1+(n-2)2^{-B}]/(2n).                         (3)

Thus the family approaches1/2, with only the first two directions retaining a bias bounded away from zero. It does NOT refute an alignment statement restricted to directions p_i>1/2+delta with a FIXED delta>0. This threshold distinction is essential: the biased-cubic structural theorem permits bounds depending on delta.

## 4. No small global control, even allowing fixed residual C_t

Consider ANY common parity space U such that every q_i belongs to C_t on every fibre of U. For fixed t, this family forces

    dim U >= B-floor(max(2,t+1)/2).                        (4)

For t=0 the stronger bound dim U>=B holds. In particular a fixed residual complexity cannot give a common control space of dimension o(n). It also cannot give o(n) distinct evaluation patterns on the coordinate directions: if K is that number, then K>=dim U, since the distinct columns of a matrix for U must span its row-rank-dimensional column space.

Here is a self-contained proof, using tensors only as finite multilinear forms. Define the nondegenerate alternating form

    omega(a,b)=sum_j(a_{u_j}b_{v_j}+a_{v_j}b_{u_j}).

The fourth additive derivative of R is the alternating four-linear form

    T_R(a,b,c,d)=omega(a,b)omega(c,d)
                +omega(a,c)omega(b,d)+omega(a,d)omega(b,c). (5)

This identity is checked on coordinate basis vectors and extended by multilinearity: for four distinct basis vectors both sides are1 exactly when their indices are the union of two matched pairs; repeated vectors give zero on both sides. No division by2 or incorrect exterior-square calculation in characteristic two is used.

Let V=U-perp, d=dim V, and let A=omega|V have bilinear rank r. On any U fibre, the cubic trilinear form for q_i is

    T_i(a,b,c)=lambda_i(a)A(b,c)+lambda_i(b)A(a,c)
               +lambda_i(c)A(a,b),
    lambda_i(a)=omega(e_i,a),     a,b,c in V.              (6)

Affine origins and the lower-degree terms ell_i+c_i do not affect this top derivative. If q_i on a fibre belongs to C_t, every vector annihilating its t forms M_j lies in the radical of T_i. Consequently

    codim_V rad(T_i)<=t.                                  (7)

Suppose r>=4 and choose i with lambda_i nonzero on V, possible whenever V is nonzero. If a belongs to rad(T_i) and lambda_i(a)=1, equation (6) expresses A as a sum of two outer products of linear forms, forcing rank A<=2, a contradiction. Hence lambda_i(a)=0, and (6) reduces to lambda_i wedge A(a,.)=0. Two linear forms have zero alternating wedge precisely when they are dependent. Therefore

    rad(T_i) subset (A#)^{-1}(<lambda_i>),

where A#:V->V* has rank r. This preimage has dimension at most d-r+1. Its codimension is at least r-1, so (7) implies r<=t+1. If r<4 it is at most2 since alternating ranks are even. In all cases

    r<=max(2,t+1).

Let W=rad A have dimension d-r. Then V is contained in W-perp in the ambient nondegenerate space, so d<=2B-(d-r), and d<=B+r/2. Thus dim U=2B-d>=B-r/2, proving (4).

For t=0, equations (6) vanish for every i. By linearity this means T_R(a,b,c,d')=0 for all a,b,c in V and all ambient d'. If some a,b in V have omega(a,b)=1, equation (5) forces every c in V to equal omega(a,c)b+omega(b,c)a, so dim V<=2. Otherwise V is totally isotropic and dim V<=B. For B>=2, either case gives dim V<=B, proving the sharper claim.

This obstruction concerns the entire graph's directional family. It rules out all choices of common U with fixed residual t, not just the obvious union of the displayed partner controls. It does not exclude a small common U for only a fixed-threshold high-bias subfamily.

## 5. Consequence for the intended alignment route

[Haramaty--Shpilka, *On the Structure of Cubic and Quartic Polynomials*, Theorem1](https://arxiv.org/pdf/0908.2853) gives individual controls for biased cubics over prime fields including F_2. Their conclusion is not a simultaneous alignment theorem across many edge functions. The family above shows that C4-freeness plus even one local control per direction does not imply the global alignment required in the earlier common-control theorem, including its refinement by the actual number K of evaluation patterns. The obstruction persists when all biases are strictly positive; their decay prevents a conclusion about a fixed positive threshold.

The local-interaction coloring criterion is a valid alternative sufficient condition. A general fixed-bias cubic theorem would still need to extract either few compatible direction classes or another simultaneous structure from C4-freeness. Neither extraction is proved here. No arbitrary nonlinear independence, unrestricted improvement, prize claim, or novelty of the all-odd gauge construction is asserted.

## Appendix: one accounting framework for the two criteria

Partition the direction set into blocks I_a. For each block suppose a common parity space U_a makes every exponent with i in I_a belong to C_t on each U_a fibre, with the same fixed t for every block. Let K_a be the number of distinct functionals u->u_i on U_a actually realized by i in I_a. The common-control retraction argument partitions I_a into K_a compatible subcube classes, not necessarily2^{dim U_a}. Applying the finite bound to each and summing gives

    p<=1/2+1/(2m)+C_t(m)sum_a K_a/(2n).                    (8)

Thus sum_a K_a=o(n) suffices for asymptotic half-density. This is the same finite-bound accounting, not an additional extraction theorem. For the local-coloring criterion choose the color classes as I_a and U_a=sum_{i in I_a}U_i^0. Every such U_a annihilates its entire direction class, so K_a=1. For the single-global-control criterion there is just one block. No suitable partition or small sum K_a is asserted for general cubic edge phases.
