# Beyond quadratic phases: one extension and two obstructions

All polynomials and linear forms below are Boolean functions over F_2. Algebraic degree is the degree of the unique multilinear F_2 polynomial. Edge signs are h_i=2f_i-1, with retained-edge density p_i=(1+E h_i)/2. The graph is assumed C4-free throughout the graph conclusions.

## 1. What the known bias theorems actually supply

[Kaufman and Lovett, *Worst Case to Average Case Reductions for Polynomials*, Theorem 4 and Definition 2](https://eccc.weizmann.ac.il/report/2008/072/download/) prove bias implies bounded functional rank over prime fields, including F_2. Here rank means dependence on a bounded number of lower-degree polynomials, not dependence on a bounded number of linear parity forms.

For cubics, [Haramaty and Shpilka, *On the Structure of Cubic and Quartic Polynomials*, Theorem 1](https://arxiv.org/pdf/0908.2853) give a more explicit presentation using boundedly many products of a linear and a quadratic polynomial, together with a function of boundedly many linear forms. Their statement covers arbitrary prime fields. Thus there is no need to exclude characteristic two from this particular bias result. This should not be confused with inverse theorems for Gowers norms, where low-characteristic nonclassical polynomials cause additional issues. Neither bias theorem supplies conditional independence of the lower-degree factors.

## 2. A genuine intermediate extension

Fix s>=0. Suppose each directional edge sign of H_n has the form

    h_i(x)=(-1)^{Q_i(x)+G_i(L_{i,1}(x),...,L_{i,s}(x))},        (1)

where Q_i has degree at most two, the L are linear forms, and G_i is an arbitrary Boolean truth table. Affine constants in L may be absorbed into G_i. All functions and coefficients can vary with n and with i. They need not separately be invariant under the direction-i flip; only their product h_i must be an edge function. Then

    limsup_{n -> infinity} p(H_n) <= 1/2.                      (2)

This includes a quadratic polynomial plus a bounded number t of products of three linear forms: take s<=3t. It also covers applying a vertex gauge g(x)=(-1)^{R(x)+A(L_1(x),...,L_s(x))} to quadratic edge phases, where R has degree at most three: its coordinate derivative has degree at most two, and the derivative of A is still a function of the same s parities. In particular the original quadratic-phase class was already closed under polynomial vertex gauges of degree at most three. The conclusion assumes that the resulting graph is C4-free; a gauge need not preserve C4-freeness. These observations do not extend to arbitrary Boolean gauges. The theorem is not about all cubics or about bounded sums of a linear times an arbitrary quadratic.

### Fourier lemma

Let h=(-1)^Q g, where Q is quadratic and g is any sign depending on a parity space U of dimension s'<=s. Write delta=|E h|>0. Then the span of the Walsh support of h has dimension at most

    2s+2 log_2(1/delta).                                     (3)

The right side need not be an integer; the inequality is an ordinary real inequality for an integer dimension.

Proof. Let B_Q be the alternating bilinear form associated with Q, let K be its radical, and let R=codim K. For k in K, the derivative Q(x+k)+Q(x) is a constant ell(k), linear as a function of k. The quadratic Gauss identity, applied also to Q+a.x, shows that the Walsh support of (-1)^Q is exactly

    A={a : a.k=ell(k) for all k in K}=a_0+K-perp,

and every nonzero normalized coefficient has magnitude 2^{-R/2}. This follows from the autocorrelation calculation in the quadratic note, and is also [Carlet, Proposition 55 and the Walsh-support discussion in Section 5.2.1](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf#page=194).

The Walsh support of g lies in U. Since

    E h = sum_{a in U} hat(g)(a) hat((-1)^Q)(a),

nonzero bias forces A to meet U. Choose a_0 in that intersection. Cauchy--Schwarz and Parseval give

    delta <= 2^{-R/2} sum_{a in U}|hat(g)(a)|
          <= 2^{(s'-R)/2},

so R<=s'+2log_2(1/delta). The sign (-1)^Q depends on the parity span of A, contained in U+K-perp because a_0 belongs to U. Its product with g therefore depends on W=U+K-perp, with dim W<=s'+R. This proves (3). If h is invariant under e_i, its canonical Walsh-support span lies in a_i=0, even if the separate factors in (1) do not. This canonical span is a subspace of W and has the same dimension bound.

### Applying the sunflower theorem

For m>=2, a direction with p_i>1/2+1/(2m) has delta_i=E h_i>1/m. By (3) its parity-span dimension is at most

    r_s(m)=2s+ceil(log_2(m^2)).

Use the preceding parity-sunflower theorem only on these high-density directions. With F(0,m)=m and F(r,m)=(m-1)+(2^{r(m-1)}-1)F(r-1,m), it gives

    p(H_n)<=1/2+1/(2m)+(F(r_s(m),m)-1)/(2n).                  (4)

For every fixed s,m the constants are independent of n. Take n to infinity first and m to infinity second. This proves (2). The proof relies on the established parity-sunflower lemma; it does not presume independence of quadratic factors.

## 3. A biased cubic with unbounded parity dimension

Let r>=1 and use variables z,u_1,v_1,...,u_r,v_r. Define

    Q_r=sum_{t=1}^r u_t v_t,
    P_r=z Q_r.

The quadratic sign has mean 2^{-r}, by independence of its r two-variable factors. Conditioning on z therefore gives

    E(-1)^{P_r}=(1+2^{-r})/2 >=1/2.                          (5)

Nevertheless (-1)^{P_r} has no nonzero additive period. To see this, let a=(c,b) be a period. Its derivative is

    P_r(z+c,w+b)+P_r(z,w)
      = c Q_r(w)+(z+c)(B_Q(w,b)+Q_r(b)).

If c=1, the term Q_r(w) of degree two in w cannot be canceled by the remaining terms independent of z, which have degree at most one in w. Thus c=0. The coefficient of z then forces B_Q(w,b)+Q_r(b)=0 for all w. Nondegeneracy of B_Q forces b=0. Hence a=0.

Any function of a linear parity space V is constant under translations from V-perp. The absence of a nonzero period implies that the minimal such V has full dimension 2r+1. Thus a fixed positive bias of a cubic does not bound its parity dimension. The cubic has a presentation as the product of just one linear and one quadratic polynomial, so bounded product rank does not repair this failure.

Even requiring closure under translations of the polynomial factors is not a bounded-complexity remedy. The F_2-linear span of all translates of P_r has dimension exactly 4r+4. It is spanned by

    P_r, Q_r, z u_t, z v_t, u_t, v_t (1<=t<=r), z, 1.

These elements are independent by their monomials. They all belong to the translate span by taking coordinate differences of P_r: differences in z give Q_r, differences in u_t or v_t give z v_t or z u_t, and subsequent differences give u_t,v_t,z,1. Conversely the displayed span is stable under every coordinate difference. Its dimension grows with r despite (5).

This is an obstruction to a proof mechanism, not a counterexample graph to the desired asymptotic density bound.

## 4. Why independent polynomial coefficients are insufficient

The polynomials A=xy and B=xz are linearly independent in the vector space of quadratic polynomials and have zero intersection between their one-dimensional spans. But

    Pr(A=0)=Pr(B=0)=3/4,
    Pr(A=B=0)=5/8 != 9/16.

Thus even a direct-sum family of polynomial coefficient spaces does not give independent evaluation variables. Conditioning on a nonlinear core does not fix this automatically; for example adjoining an independent extra bit as a common core leaves these probabilities unchanged on each core fibre.

A graph-level illustration prevents replacing parity spans by polynomial spans in the sunflower inequality. On Q_3, with coordinates x,y,z, delete precisely the edges indicated by

    q_x=(1+y)(1+z), q_y=xz, q_z=(1+x)y,

and retain f_i=1-q_i. Each direction has three of its four edges, hence p_i=3/4. Every one of the six square faces has exactly one deleted edge, so the graph is C4-free. The three one-dimensional polynomial spans <q_x>,<q_y>,<q_z> are jointly in direct sum, with zero core, and each polynomial is independent of its own coordinate. Yet

    p_x+p_y+p_z=9/4 > (3+1)/2.

This directly falsifies the nonlinear-polynomial version of the sunflower inequality. In addition to evaluation dependence, translations of a factor can leave its generated sigma-algebra: for example q_x after a y flip is not a function of q_x alone. The original parity proof had both translation stability and conditional independence; a low-rank polynomial presentation provides neither automatically.

## 5. State of the extension

The bounded-parity perturbation theorem (2) is proved. The extension to all cubic phases, or to all fixed algebraic degrees, remains unproved here. The primary bias theorems supply bounded lower-degree functional complexity but do not supply a jointly translation-compatible, conditionally independent factor structure across many edge directions. Equations (5) and the Q_3 example exclude the two immediate replacements for that missing step. This bounded campaign stops at these precise barriers rather than promoting a nonlinear rank bound to an independence statement.

No arbitrary Boolean-gauge extension, unrestricted Erdos86 solution, numerical improvement of its unrestricted bound, novelty claim, or prize entitlement follows.
