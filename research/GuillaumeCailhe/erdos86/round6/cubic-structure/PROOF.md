# Common linear controls: a compatible-fibre extension

This is a restricted-class theorem for C4-free cube graphs, not an unrestricted upper bound or a theorem about every cubic phase. All polynomial degrees and linear spaces are over F_2. The new ingredient is an affine retraction that makes conditioning compatible with edge flips. No independence of quadratic factors is assumed.

## 1. The class and the quantitative statement

Let H be a C4-free subgraph of Q_n, with edge indicator f_i(x)=f_i(x+e_i), sign h_i=2f_i-1=(-1)^{q_i}, directional density p_i=E f_i, and density p=n^{-1}sum_i p_i.

For an integer t>=0, let C_t on an affine F_2 space be the class of Boolean exponents

    q=Q+G(L_1,...,L_t),                                      (1)

where Q has degree at most two, L_j are affine linear functions, and G is an arbitrary Boolean truth table. The representation may use fewer than t forms. This class is preserved under every affine pullback, including maps of deficient rank: Q remains quadratic, each L_j remains affine, and the same G works.

Assume there is a COMMON parity space U<=F_2^n of dimension s such that, on every affine fibre of U, EVERY q_i belongs to C_t. Representations may depend on the direction and on the fibre. This is a common-control hypothesis, not just individual bounded polynomial rank.

Define, for m>=2,

    F(0,m)=m,
    F(r,m)=(m-1)+(2^{r(m-1)}-1)F(r-1,m),
    r_t(m)=2t+ceil(log_2(m^2)),
    C_t(m)=F(r_t(m),m)-1.

Then

    p <= 1/2+1/(2m)+2^s C_t(m)/(2n).                        (2)

Consequently, for every fixed t and every sequence of such C4-free graphs with common-control dimensions s_n satisfying

    2^{s_n}/n -> 0,                                         (3)

the asymptotic density is at most1/2. U, all functions and all fibre representations may depend on n. Fix m first, let n tend to infinity in (2), and then let m tend to infinity. In particular this applies when s is fixed, and also when s_n<=log_2(n)-a_n with a_n tending to infinity.

## 2. Input from the earlier parity-sunflower theorem

For any C4-free Q_d graph whose edge exponents belong to C_t, the preceding theorem gives

    sum_{i=1}^d p_i <= d(1/2+1/(2m))+C_t(m)/2.              (4)

This holds for all d>=1, even when the displayed bound exceeds the trivial bound d. Here is the input's mechanism, to fix its scope. A sign in C_t with bias delta>0 has a Walsh-support span of dimension at most2t+2log_2(1/delta). Indeed, a quadratic phase of bilinear rank R has affine Walsh support a+K-perp and coefficient magnitudes2^{-R/2}; nonzero correlation with a function on t parities forces that support to meet their parity space, and Cauchy--Schwarz gives delta<=2^{(t-R)/2}. The product's Walsh support then has span dimension at most t+R.

Thus directions with p_i>1/2+1/(2m) have parity dimension at most r_t(m). Among F(r_t(m),m) such spans there is a strong subspace sunflower. Its common parity core is stable under all selected coordinate flips. Conditional on that core, independent petal parity values give independent retained-parallel-pair events. Two conditional densities above1/2 would create a full square. Hence m sunflower directions have total density at most(m+1)/2, excluding F(r_t(m),m) high directions and proving (4).

Full proofs, including repeated indexed spans and affine terms, are in the preceding parity-sunflower and beyond-quadratic notes. The input uses Gauss sums only for quadratic phases and exact independence only for linear parity spaces. It does not assert independence of polynomial evaluation variables.

## 3. The retraction lemma

Let q(x+e_i)=q(x). Let lambda_i:U->F_2 be lambda_i(a)=a_i, and let U_i=ker lambda_i. If q belongs to C_t on every fibre of U, then it belongs to C_t on every fibre of U_i.

If lambda_i=0, then U_i=U and there is nothing to prove. Otherwise choose a_0 in U with (a_0)_i=1, so U=U_i direct-sum<a_0>. Fix a fibre B of U_i and choose c in F_2. The affine map

    R_i(x)=x+(a_0.x+c)e_i                                  (5)

maps B onto the full-U fibre A=B intersect {a_0.x=c}. Every form in U_i is unchanged because its i coefficient is zero, while

    a_0.R_i(x)=a_0.x+(a_0.x+c)=c.

By the edge invariance, q(x)=q(R_i(x)): the shift is either zero or e_i, pointwise. The assumed representation of q|A pulls back along the affine map R_i|B. Affine-pullback closure of C_t therefore proves the lemma. No conditioning distribution is claimed independent. In fact only one of the two full-U subfibres is needed on each B.

The same proof works for any class of functions closed under affine pullback, for example degree-at-most-k polynomials. The degree-two input (4) is what makes the density conclusion useful here.

## 4. Partitioning directions and proving (2)

Partition {1,...,n} by the functional lambda_i in the dual space U*. There are at most2^s nonempty direction classes I_lambda. For one such class, define U_lambda=ker lambda. Every form in U_lambda has coefficient zero at EVERY direction in I_lambda. Therefore all forms in U_lambda are constant on a coordinate subcube with free directions I_lambda and all outside coordinates fixed.

For i in I_lambda, the retraction lemma says q_i belongs to C_t on every fibre of U_lambda. Restrict to any of the coordinate I_lambda subcubes just described. Restriction is affine, so its direction-i exponent belongs to C_t. This subcube graph is still C4-free, and its ordinary coordinate edges are the original I_lambda edges. Applying (4) in its dimension d=|I_lambda| and averaging over all outside-coordinate assignments gives

    sum_{i in I_lambda} p_i
       <= |I_lambda|(1/2+1/(2m))+C_t(m)/2.

Summing over at most2^s classes and dividing by n proves (2). The argument respects the cube's original coordinate directions. It does not apply a general linear coordinate change to the graph.

## 5. A concrete larger family

The hypothesis includes all exponents

    q_i=Q_i+sum_{a=1}^s L_a Q_{i,a}
            +G_i(M_{i,1},...,M_{i,t})+A_i(L_1,...,L_s),       (6)

provided q_i is invariant under its own edge flip. Here Q_i and Q_{i,a} are arbitrary quadratic polynomials, L_1,...,L_s are the COMMON controls, M_{i,b} are individual linear forms, and A_i,G_i are arbitrary Boolean functions. On a common-control fibre, the L_a and A_i become constants, leaving a quadratic plus G_i on at most t individual forms. The quadratic ranks and their number of variables are unrestricted.

When U=0 this includes the whole earlier C_t theorem. With t=0,s=1 it includes high-rank cubics of the form zQ_i. Thus it is not merely the earlier bounded-parity perturbation result under a different name.

For a strict family-level comparison, let P_r=z sum_{a=1}^r u_a v_a. A phase P_r belongs to the common-control class s=1,t=0, by taking U=<z>. But writing P_r=Q+G(M_1,...,M_t) requires t>=2r+1. To prove this, any vector b annihilating all M_j would make the derivative D_b P_r=D_b Q have degree at most one. In fact no nonzero b has that property. For b=(c,b'),

    D_b P_r=c Q_r(w)+(z+c)(B_Q(w,b')+Q_r(b')).

If c=1 the degree-two term Q_r(w) cannot be canceled by terms linear in w independent of z. If c=0 and b' is nonzero, nondegeneracy of B_Q gives a nonzero quadratic term z B_Q(w,b'). Hence b=0, the annihilator of the M_j is zero, and their span has full dimension2r+1.

If a graph example is desired solely to distinguish the classes, add an unused coordinate i, use P_r as its edge exponent, and delete all edges in every other direction. This is C4-free and satisfies the common-control hypothesis. Its direction-i function lies outside every fixed-t earlier class as r grows. This sparse example is not a dense construction or a counterexample to the half-density conjecture.

## 6. What bias structure does not yet prove

[Haramaty--Shpilka, *On the Structure of Cubic and Quartic Polynomials*, Theorem1](https://arxiv.org/pdf/0908.2853) supplies a bounded collection of linear controls for each biased cubic, with arbitrary quadratic factors. The theorem applies over prime fields including F_2. [Kaufman--Lovett, *Worst Case to Average Case Reductions for Polynomials*](https://eccc.weizmann.ac.il/report/2008/072/download/) also gives lower-degree functional structure in characteristic two. Neither result says that controls for MANY DIFFERENT edge exponents lie in one common space of dimension s_n with2^{s_n}=o(n).

The common-control hypothesis therefore remains additional. Replacing the separate control spaces by their union may have dimension proportional to n, making (2) useless. The strong sunflower lemma gives shared linear cores and independent linear petals, but arbitrary quadratic factors can still depend on other petals; no conditional factorization of their evaluations follows. Establishing the required global alignment or a quantitative simultaneous factorization is the missing step for all cubics. This note does not supply it.

No unrestricted Erdos86 bound, general cubic theorem, automatic rank-regularity implication, arbitrary-gauge extension, priority claim or prize entitlement is asserted.
