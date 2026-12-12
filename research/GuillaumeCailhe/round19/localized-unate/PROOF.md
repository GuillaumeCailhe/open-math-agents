# Localized sensitivity bounds and an unate corollary for Erdős86

Status: quantitative conditional lemmas, not an unrestricted solution. No bibliographic priority or optimality of the constants/rate is asserted.

## 1. Directions and exact localized inequality

For an undirected C4-free G subset Q_n let f_i(x) be the indicator of its incident direction-i edge, on the common uniform vertex space. Thus f_i(x+e_i)=f_i(x). Put p_i=E f_i and mu_i=2p_i-1. For S subset[n] of size m define

    I_S(f_i)=sum_(j in S minus{i}) Pr[f_i(x)!=f_i(x+e_j)].

For every S,

    sum_(i in S) I_S(f_i)
       >= 2(m-1)(sum_(i in S) p_i - m/2)
        = (m-1)sum_(i in S) mu_i.                         (1)

For m<=1 this is trivial. For a pair i,j consider any of its coordinate squares. Write a,b for its parallel i-edge values and c,d for its parallel j-edge values. Own-coordinate invariance gives

    Inf_j(f_i)+Inf_i(f_j) = average_(outside)(|a-b|+|c-d|).

The local retained-edge count t=a+b+c+d is at most3. If t<=2 then t-2<=0. If t=3 the sensitivity sum is1=t-2. Therefore

    |a-b|+|c-d| >= a+b+c+d-2.

Averaging yields Inf_j(f_i)+Inf_i(f_j)>=2(p_i+p_j-1). Sum over the unordered pairs in S to obtain(1).

In particular, for all directions and n>=2,

    p <= 1/2 + [sum_i I_[n](f_i)]/[2n(n-1)].               (2)

This directly quantifies the influence cost. The qualitative consequence that mean edge influence o(n) forces half-density was ALREADY IMPLIED by our round5 curvature-influence criterion and the union bound from edge derivatives to curvature derivatives. We claim the explicit localized estimate and its quantitative consequences here, not a new logical qualitative class from(2).

## 2. Unateness only on a selected coordinate block

A Boolean function is unate if, after independently reversing some input coordinates, it is monotone nondecreasing. Different functions may use different reversals.

Assume that for every i in S and EVERY assignment y outside S, the restriction of f_i to that S-fibre is unate in its m-1 relevant coordinates. The unate orientations may depend on both i and y. Own-coordinate invariance removes coordinate i. No hypothesis is made on directions outside S.

Then

    (1/m)sum_(i in S) p_i <= 1/2+1/(2 sqrt(m))              (3)

for m>=1. For m=1 this is the trivial p_i<=1. For m>=2:

On a fibre write h_i=2f_i-1, whose mean is mu_i(y). For any Boolean sign function h unate in k variables,

    I(h)=sum_j |hat h({j})|
         <= sqrt(k * sum_j hat h({j})^2)
         <= sqrt(k*(1-(E h)^2)).                         (4)

The first equality holds because the signed derivative in a unate coordinate has a constant sign; its mean is the singleton Fourier coefficient, while its absolute mean is the flip probability. The next steps are Cauchy--Schwarz and Parseval. Normalization: h has values minus1,plus1; Inf_j(h)=Inf_j(f), with no factor2 in this convention.

Apply(4) in every exterior fibre and use concavity of sqrt(1-u^2) on[-1,1]:

    I_S(f_i) <= sqrt((m-1)*(1-mu_i^2)).

Sum over i and use the same concavity again, writing mu_bar=(1/m)sum_i mu_i:

    sum_i I_S(f_i) <= m sqrt((m-1)*(1-mu_bar^2)).           (5)

If mu_bar<=0, (3) is immediate. Otherwise combine(1),(5), divide by m sqrt(m-1), and square to get

    (m-1)mu_bar^2 <= 1-mu_bar^2,
    hence m mu_bar^2<=1.

This proves(3). It uses only the selected directions and allows exterior-dependent orientations. It requires neither low VC dimension nor bounded polynomial degree over F2.

### High-direction consequence

If every direction with p_i>=1/2+delta is globally unate, their number M obeys

    M <= floor(1/(4delta^2)),  0<delta<=1/2.               (6)

Take S to be precisely these directions; global unateness is preserved on each fibre, so(3) applies. More generally the fibre-unateness hypothesis suffices just for this selected S. The case M=0 is vacuous.

If ALL f_i are globally unate, the explicit full-graph bound is

    e(G) <= (1/2+1/(2sqrt(n))) n 2^(n-1).                 (7)

This includes arbitrary direction-dependent linear threshold retention rules with no bound on weights or F2 degree. It also includes arbitrary monotone functions, not just conjunctions. It is not claimed to be optimal for this class.

## 3. Robust approximation by unate functions

For i in S let g_i be Boolean, globally unate, independent of coordinate i, and let eta_i=Pr[f_i!=g_i]. The functions g_i do NOT have to form a C4-free graph. Put eta_bar=(1/m)sum_i eta_i.

For j!=i, a disagreement of flip derivatives implies an f_i/g_i disagreement at one of the two endpoints. Thus

    Inf_j(f_i) <= Inf_j(g_i)+2eta_i.

Using I_S(g_i)<=sqrt(m-1) and summing gives, for m>=2,

    sum_i I_S(f_i) <= m sqrt(m-1)+2(m-1)sum_i eta_i.

Combine with(1):

    p_bar_S <= 1/2 + 1/(2sqrt(m-1)) + eta_bar.             (8)

If all directions in S have density>=1/2+delta and eta_bar<delta, then

    m <= 1 + 1/[4(delta-eta_bar)^2].                       (9)

For example eta_bar<=delta/2 gives m<=1+1/delta^2. For exact unateness the stronger(6), not the weaker m-1 form, should be used. No per-direction polynomial-degree assumption appears. The error coefficient in(8) is one.

## 4. Fourier concentration: another quantitative reading

Assume n>=2 throughout this section. Let h_i=2f_i-1 and let tau_i(d)=sum_(|A|>d) hat h_i(A)^2, with 0<=d<=n-1 an integer. Own-coordinate invariance excludes i from Fourier support. The classical influence identity gives

    I_[n](f_i)=sum_A |A| hat h_i(A)^2
              <= d+(n-1-d)tau_i(d).

Therefore, with tau_bar=(1/n)sum_i tau_i(d),

    p <= 1/2 + d/[2(n-1)]
                 +(n-1-d)tau_bar/[2(n-1)].                (10)

A uniformly sublinear real Fourier degree, or average spectral concentration below d_n=o(n) with tau_bar->0, gives half-density. This implication is again qualitatively contained in low-edge-influence -> round5 curvature; its benefit here is the explicit finite-n bound. Real Fourier degree must not be confused with degree over F2: a single parity can have real degree n-1.

The Linial--Mansour--Nisan primary theorem supplies such concentration for fixed-depth polynomial-size AND/OR/NOT circuits (ordinary AC0), so(10) gives a direct application. This is a corollary of their established Fourier theorem, not a new circuit theorem. Parity gates are NOT allowed for free; no AC0[2] conclusion is asserted.

## 5. An unate C4-free class need not have low VC dimension

The following tournament construction is supplied by the integrating agent as a diagnostic, not as a new extremal construction.

Take a tournament T on n coordinate labels and define

    f_i(x)=product_(j -> i) x_j.

Every f_i is monotone. For each pair i,j one of j->i or i->j holds. In the former case f_i vanishes on one of its two parallel edges in each(i,j)-square; the latter is symmetric. Hence the graph is C4-free.

To exhibit VC dimension of order log n, take h selector labels and2^h data labels a in{0,1}^h, so n=h+2^h. Orient selector k -> data a iff a_k=1, and orient within each group arbitrarily. At test vertex v_k put every data coordinate1, every selector coordinate1 except selector k at0. Then

    f_a(v_k)=1-a_k.

All2^h traces occur among data directions, so the h vertices are shattered. The universal upper bound is floor(log2 n), giving VC dimension Theta(log n).

Thus the low-VC hypothesis of cycle18 is unnecessary for this unate class; but the qualitative influence/curvature route from round5 already covers it. This example is low-density and says nothing about existence of many directions with fixed density above1/2. It is not reused as a counterexample about the HIGH-direction subfamily.

## 6. Scope and primary sources

- Nisan--Szegedy, [On the degree of Boolean functions as real polynomials](https://web.vu.lt/mif/s.jukna/boolean/Nisan-Szegedy.pdf), Computational Complexity4(1994),301–313, Section2.1, Lemmas2.2/2.4 and Corollary2.5: Parseval, influence/Fourier identity and the real-degree bound. Those ingredients are classical.
- Linial--Mansour--Nisan, [Constant Depth Circuits, Fourier Transform, and Learnability](https://www.asc.ohio-state.edu/statistics/dmsl/Linial_1993.pdf), JACM40(1993),607–620, Main Lemma/Lemma7: low-order spectral concentration for AC0.
- [Zhou et al., arXiv:2611.27284v2](https://arxiv.org/html/2611.27284v2) remains the primary recent general bound, below0.59088405. Our statements do not improve this unrestricted bound or prove1/2.
- Internal baselines: cycle18 directional VC packing; round5 entropy-proof/PROOF-curvature.md and round8 bias-combinatorics/ANNEX-unate.md. The latter used near-unateness PLUS bounded F2 degree to deduce bounded juntas. Our argument avoids that intermediate reduction for a direct quantitative density estimate, but the broader old influence-to-curvature implication must still be credited.

No external publication, prize submission, priority claim or payment is asserted. The missing unrestricted step remains: no bound sublinear in m is known here for the selected high directions' average sensitivity without an additional hypothesis. Low sensitivity is not assumed to follow from C4-freeness.
