# Robust parity sunflowers and edge Fourier entropy

This is a restricted-class result for C4-free subgraphs of Q_n, not a proof
of unrestricted Erdős86. No novelty or payment claim is made. Fourier entropy
below refers to the EDGE SIGN FUNCTIONS, not to square-curvature functions.

## 1. Robust form of the parity-sunflower inequality

Let f_i:{0,1}^n→{0,1} be directional edge indicators, invariant under flipping
coordinate i. Let g_i be Boolean approximations, also invariant in coordinate i,
with Pr(f_i≠g_i)=η_i≤η. Suppose m distinct directions have parity spans V_i for
their g_i forming a strong subspace sunflower: a common core U and jointly
independent petals modulo U. Each V_i lies in the hyperplane a_i=0.

Then their mean directional density obeys

    (1/m)Σ_i E f_i ≤ 1/2 + 1/(2m) + √η + η.                 (1)

Proof. Condition uniform x on the values u of U. Every selected coordinate
flip preserves this fibre, because U is contained in every V_i. Put

    q_i(u)=Pr(g_i=1 | U=u),   a_i(u)=max(0,2q_i(u)−1).

The event A_ij={g_i(x)=g_i(x+e_j)=1} depends only on the V_i variables and
has conditional probability at least a_i(u). Distinct petals are independent
conditional on U. Hence the probability that all four approximate edges in
the ij-square are retained is at least E_u a_i(u)a_j(u).

The original four edges can never all be retained. An approximate full square
requires an error on at least one of them. Translation invariance of the
uniform measure and the union bound therefore give

    E a_i a_j ≤ 2η_i+2η_j.

Set S(u)=Σ_i a_i(u) and t=E S. Since 0≤a_i≤1, Jensen implies

    t² ≤ E S² ≤ t+4(m−1)Σ_i η_i ≤ t+4m(m−1)η.

Thus t≤1+2√(m(m−1)η). Also q_i≤(1+a_i)/2, so the mean approximate density
is at most 1/2+1/(2m)+√η. Each original density differs by at most η, proving
(1). No conditional independence of the ORIGINAL functions is assumed.

Use the earlier exact strong-sunflower bound

    F(0,m)=m,
    F(r,m)=(m−1)+(2^{r(m−1)}−1)F(r−1,m).

If each direction with p_i>1/2+δ has such an approximation of parity dimension
at most r, and δ>1/(2m)+√η+η, then fewer than F(r,m) directions can have this
density. Consequently uniformly approximable bounded-parity families have
asymptotic density at most1/2. For fixed δ choose m first, then η small, then
the uniform rank r. This extends exact parity-span dependence to approximation.

## 2. Entropy supplies the approximation

For h=2f−1 write its normalized Walsh coefficients as hat(h)(a), and put

    H(h)=Σ_a w_a log₂(1/w_a),  w_a=hat(h)(a)²,  0log(1/0)=0.

The weights sum to1. If H(h)≤C, choose τ>0 and retain all frequencies with
w_a≥2^(−C/τ). The discarded squared mass is at most τ: every discarded
positive weight has log₂(1/w_a)>C/τ. For C=0 there is only one nonzero
coefficient and the same conclusion is immediate. There are at most
2^(C/τ) retained frequencies.

Let V be their span. Conditional expectation h_V=E[h|V] retains all Fourier
mass in V, so E(h−h_V)²≤τ. Rounding h_V to a sign (the fixed convention sign(0)=+1) gives

    Pr(h≠sign(h_V))=E(1−|h_V|)/2
                    ≤ E(1−h_V²)/2 ≤ τ/2.

Thus for an error target η>0 we may take τ=2η and parity dimension

    r ≤ ceil(2^(C/(2η))).                                  (2)

For edge functions, every nonzero frequency has a_i=0; the approximation
therefore has the required coordinate invariance. This is a self-contained
entropy-tail and conditional-expectation argument, with no Fourier
entropy/influence conjecture invoked.

## 3. A growing-complexity corollary

Let H_n be C4-free and let H_i be the Fourier entropy of its direction-i
edge SIGN. If

    (1/n)Σ_i H_i = o(log log n),                             (3)

then limsup p(H_n)≤1/2. In particular bounded mean edge Fourier entropy
suffices. This statement does not assert (3) for unrestricted extremizers.

Proof. Suppose p>1/2+ε for a fixed 0<ε<1/2 on a subsequence. At least
εn/(1−ε) directions satisfy p_i>1/2+ε/2. Write C_n for the mean entropy and
K_n=max(1,2C_n/ε). Markov leaves at least εn/2 of these directions with
entropy at most K_n. Choose fixed m and η so that

    1/(2m)+√η+η < ε/2.

By (2), each remaining direction has an approximation of rank
r_n≤ceil(2^(K_n/(2η))). Under (3), r_n=(log n)^{o(1)}. The recurrence has
the elementary bound

    F(r,m)≤m 2^((m−1)r(r+1)/2),

because F(r−1,m)≥m−1 and each induction step is bounded by multiplication
by2^{r(m−1)}. Hence log F(r_n,m)=(log n)^{o(1)}=o(log n), and F(r_n,m)=n^{o(1)}.
For large n this is smaller than εn/2. The robust sunflower contradiction
from Section1 applies, proving the corollary.

The same proof applies if the entropies are uniformly bounded only on the
directions of density greater than1/2+δ, with constants allowed to depend on
δ. Balanced high-entropy directions then need no compression. This is useful
for the quadratic-phase class: its positively biased directions have bounded
quadratic rank, although its balanced directions need not have small entropy.

## 4. Approximation is genuinely weaker than exact bounded span

For k≥2 let a_k be the AND of k bits and h_k=1−2a_k. Its constant Fourier weight is
w0=(1−2^(1−k))². Every other weight is 2^(2−2k). Therefore

    H(h_k)=w0 log₂(1/w0)
            +(2^k−1)2^(2−2k)(2k−2) → 0.

Nevertheless every frequency is nonzero, so the minimal parity span has
dimension k and the Boolean phase (1−h_k)/2 has algebraic degree k. This is a function-level
example showing that the entropy criterion is not an exact finite-parity
assumption. It is NOT a construction of dense C4-free graphs.

## 5. The entropy hypothesis is not universal

There is an explicit C4-free family with mean EDGE entropy linear in n.
Start with the canonical all-odd signing with edge phase
ell_i(x)=Σ_(j<i)x_j. Apply the vertex gauge with phase

    R(x)=Σ_(a<b<c) x_a x_b x_c.

The new edge phase is ell_i+Delta_i R, where
Delta_i R=Σ_(j<k, j,k≠i)x_jx_k. Its alternating polar matrix on the other
m=n−1 variables is J+I over F₂. Its kernel is zero if m is even and is
the span of the all-ones vector if m is odd. Hence its rank is

    rho=n−1 for n odd,   rho=n−2 for n even.

Adding ell_i only modulates the quadratic Walsh spectrum. There are exactly
2^rho nonzero squared coefficients, each2^(−rho), so every edge entropy is
rho. The gauge preserves all square curvatures at−1, and therefore the
positive-edge graph is C4-free. Each directional bias has absolute value
at most2^(−rho/2), so |p−1/2|≤2^(−rho/2)/2. This disproves automatic low
mean edge entropy even within quadratic-phase, C4-free families. It says
nothing about unrestricted global edge-maximizers, and is not a counterexample
to the half-density conjecture. A separate agent checked this rank argument.

In this same example the curvature entropies are zero, whereas the edge
entropies are linear. These different hypotheses must not be interchanged.

## Scope and checks

The exact sunflower input is in `../../round5/parity-sunflower/PROOF.md` in the
published layout. Its proof is elementary and separately reviewed. The
current robust estimate and entropy argument are written out above.
`verify.py` checks the conditional inequalities on small perturbed parity
models and exact entropy-tail approximations with rational thresholds. It
does not replace the all-dimensional proof or assert unrestricted regularity.
