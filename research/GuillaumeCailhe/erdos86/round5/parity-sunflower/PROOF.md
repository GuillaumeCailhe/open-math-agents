# A parity-span barrier for square-free cube graphs

This note proves a restricted-class obstruction for Erdos problem 86. It does not bound arbitrary square-free subgraphs of the cube by asymptotic density 1/2. All vector spaces, polynomials and parity forms below are over F_2. Repeated subspaces in an indexed family are allowed.

## 1. Edge functions and parity spans

Let H be a C4-free subgraph of Q_n. Write f_i(x) in {0,1} for the indicator that the edge {x,x+e_i} belongs to H. Thus f_i(x)=f_i(x+e_i). Put p_i=E_x f_i(x), and p=n^{-1} sum_i p_i. Every coordinate square satisfies

    f_i(x) f_i(x+e_j) f_j(x) f_j(x+e_i)=0.                 (1)

A parity span for f_i is a subspace V_i of F_2^n such that f_i is a function of the values a.x for a in V_i. We require V_i to lie in the coordinate hyperplane a_i=0. One always has this property for the span of the nonzero Walsh coefficients of f_i: invariance under e_i makes every coefficient with a_i=1 vanish. Affine constants in the input parity forms can be absorbed into the truth table. No change of the cube's coordinate directions is being made.

## 2. An elementary strong-subspace sunflower bound

Fix integers m>=2 and r>=0. Define

    F(0,m)=m,
    F(r,m)=(m-1)+(2^{r(m-1)}-1) F(r-1,m),  r>=1.         (2)

Every indexed family of at least F(r,m) subspaces of dimension at most r contains m members V_1,...,V_m and a subspace U contained in each, such that the quotient spaces V_i/U are jointly in direct sum. Equivalently, complements P_i with V_i=U direct-sum P_i can be chosen so that U,P_1,...,P_m are jointly in direct sum. The common core may be zero or may equal some of the members.

Proof by induction on r. For r=0 select any m zero spaces. Otherwise greedily choose a maximal collection whose sum is direct. If its size is at least m, take m members and U=0. If not, its size t is at most m-1, and its sum S has dimension at most r(m-1). Every remaining space has nonzero intersection with S, by maximality. This statement also handles zero spaces: a zero space could always be added to the indexed direct-sum collection. There are at least (2^{r(m-1)}-1)F(r-1,m) remaining members. Counting incidences with nonzero vectors of S, some nonzero v belongs to at least F(r-1,m) of them. Quotient those members by the line L=<v>, and apply induction to their dimensions, now at most r-1. Lift the resulting core Ubar to its full inverse image U under the quotient map. Because every selected member contains L, this inverse image lies in every selected member. Directness of the quotient petals is exactly the required directness modulo U. This proves (2).

The terminology is the strong/vector-space sunflower condition, not merely equal pairwise intersections. General vector-space sunflower bounds are established literature; the coarse recurrence (2) is proved here to make the argument independent of sharper results. See [Ihringer and Kupavskii, *The Erdos-Rado Sunflower Problem for Vector Spaces*](https://arxiv.org/abs/2505.03671). No novelty claim about the sunflower lemma is intended.

## 3. A square-free sunflower inequality

Suppose distinct directions i_1,...,i_m have parity spans forming such a sunflower with core U. Then

    sum_{t=1}^m p_{i_t} <= m/2+1/2.                      (3)

To prove this, condition uniform x on the values of all forms in U. Every such value has positive probability. Since U is contained in V_i and each V_i has coefficient i zero, every form in U has coefficient zero at every selected direction. Consequently every selected coordinate flip preserves each conditioning fibre.

On one fibre, write p_i(u)=Pr(f_i=1 | U=u). The parity variables from V_i, for different i, are mutually independent conditional on U: choose bases for U and complements P_i. Their union is linearly independent, so its values on uniform x are uniformly distributed, also after conditioning the U coordinates.

For i distinct from j, the event A_ij that f_i(x)=f_i(x+e_j)=1 depends only on the parity variables from V_i, because translation adds fixed constants to their values. The e_j flip preserves the conditioning fibre and its uniform measure. Both marginals therefore equal p_i(u), and the union bound gives

    Pr(A_ij | U=u) >= 2p_i(u)-1.

If both p_i(u)>1/2 and p_j(u)>1/2, conditional independence of A_ij and A_ji gives positive probability that all four edges in (1) are present. This contradicts C4-freeness. Thus at most one conditional p_i(u) exceeds 1/2. All are at most 1, giving (3) on each fibre, and hence after averaging. The proof uses joint directness, not an unjustified independence assumption for arbitrary parity spaces.

## 4. Fixed-r theorem, with its quantifiers

Fix r>=0 and m>=2. Suppose every direction satisfying

    p_i > 1/2+1/(2m)                                    (4)

has a parity span of dimension at most r. Then at most F(r,m)-1 directions satisfy (4), because F(r,m) such directions would contain a sunflower and contradict (3). Consequently

    p <= 1/2+1/(2m)+(F(r,m)-1)/(2n).                     (5)

The last term uses the elementary upper bound p_i<=1 for exceptional directions; this deliberately loose form remains valid if F(r,m)>n. Directions failing (4) do not need low-dimensional parity spans.

In particular, for each fixed r and every sequence of C4-free graphs H_n in Q_n whose edge functions have parity-span dimension at most r,

    limsup_{n -> infinity} p(H_n) <= 1/2.                (6)

The functions and their parity spans may depend on n. For any fixed m, (5) holds uniformly in n; take n to infinity first, and then m to infinity. The hypothesis is fixed r, not r growing unrestrictedly with n.

## 5. Quadratic bias, including affine terms

Let q:F_2^n -> F_2 have algebraic degree at most two, including arbitrary constant and linear terms. Set h(x)=(-1)^{q(x)}, mu=E h, and

    B(x,a)=q(x+a)+q(x)+q(a)+q(0).

B is an alternating bilinear form. Let K be its radical and R=n-dim K its rank. Expanding the square of the mean by the substitution y=x+a gives

    mu^2 = E_a (-1)^{q(a)+q(0)} E_x (-1)^{B(x,a)}
         = 2^{-n} sum_{a in K} (-1)^{q(a)+q(0)}.         (7)

On K the function q(a)+q(0) is linear. The last sum is therefore either zero or |K|. Thus mu=0 or mu^2=2^{-R}. If mu is nonzero, that linear function must vanish on K, so h(x+a)=h(x) for every a in K. Consequently h, and also (1+h)/2, depends on R linear forms spanning K-perp. This proves the needed facts directly; see also [Carlet, *Boolean Functions for Cryptography and Coding Theory*, Section 5.2.1, Proposition 55, printed pages 194-195](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf#page=194). The linear terms cannot be discarded: they can make the bias zero even when R is small.

If h is invariant under the coordinate flip e_i, then B(x,e_i)=0 for all x, so e_i belongs to K. The representing space K-perp therefore lies in a_i=0, as required in Section 1. This argument uses the original coordinate system.

## 6. All quadratic F_2 edge phases

Suppose H is C4-free and, for every direction i, its sign 2f_i-1 equals (-1)^{q_i}, where q_i has algebraic degree at most two. These are Boolean algebraic phases, not real polynomials of degree two in the edge indicators. The q_i and all coefficients may depend on n.

For each fixed m>=2 let r(m) be the smallest nonnegative integer with 2^{r(m)}>=m^2. If (4) holds, its sign has positive bias mu_i>1/m. Equation (7) gives 2^{-R_i}>1/m^2, so R_i<2 log_2 m, in particular R_i<=r(m). Its parity span therefore has dimension at most r(m). Section 4 applies only to these high-bias directions and proves

    p <= 1/2+1/(2m)+(F(r(m),m)-1)/(2n).                  (8)

For each m all constants in (8) are independent of n. Taking n to infinity and then m to infinity proves asymptotic density at most 1/2 for every sequence of such quadratic-phase C4-free graphs. Balanced quadratic phases can have arbitrarily large rank; they are harmless here because their directional density is exactly 1/2. The proof does not assert that all quadratic phases have bounded parity dimension.

Arbitrary Boolean vertex gauges are outside this conclusion. A gauge multiplies an edge sign by g(x)g(x+e_i), which can raise its algebraic degree beyond two. Neither (6) nor (8) has been shown invariant under arbitrary gauges, and no unrestricted solution or prize claim follows.
