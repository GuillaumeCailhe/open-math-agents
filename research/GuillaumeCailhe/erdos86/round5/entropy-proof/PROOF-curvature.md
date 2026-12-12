# Quantitative bounds from constant and slowly varying square curvature

This proves conditional bounds for arbitrary C4-free cube subgraphs. It does not assume that every extremal sequence satisfies the condition, and does not solve Erdős86. No novelty priority is asserted.

## 1. Constant curvature: the Ramsey loss can be removed

Let H be C4-free in Q_d. Put a sign s_e=+1 on retained edges and -1 on absent edges. Suppose, for each direction pair i,j, the product of signs around an ij-square is independent of the square's base point. Denote that constant by c_ij. Let p_i be the fraction of direction-i edges retained, and p=d^(-1)sum_i p_i.

**Theorem1.** With h=|{i:p_i>1/2}|,

    p <= 1/2 + sqrt(h)/(2d) <= 1/2 + 1/(2sqrt(d)).       (1)

For h=0 the first bound means p<=1/2.

**Proof.** If c_ij=+1, every ij-square has an even number of retained edges. C4-freeness rules out four, so it has at most two. Each direction-i or direction-j edge belongs to exactly one such square. Averaging gives p_i+p_j<=1. Consequently all direction pairs inside S={i:p_i>1/2} have c_ij=-1.

Fix every coordinate outside S. On the resulting Q_h fibre, let A be the signed adjacency matrix. Its diagonal entries in A² are h. The only possible nonzero off-diagonal entries correspond to vertices at distance two. There are exactly two length-two paths between such vertices. Their sign products have opposite signs because their square has product-1. Thus A²=hI, including h=1.

For the all-ones vector1, Cauchy–Schwarz gives1^T A1<=2^h sqrt(h). If the fibre has E retained edges,1^T A1=4E-h2^h, so its density is at most1/2+1/(2sqrt(h)). Average over all fibres to obtain

    sum_(i in S) p_i <= h/2 + sqrt(h)/2.

The other d-h directional densities are at most1/2. Summing proves(1). No restriction on gauges, or on how c_ij depends on i,j, is imposed. ∎

This strengthens the finite Ramsey bound in the earlier independent note `../../constant-curvature.md`. The elementary even-face and signed-matrix ingredients are the same; the new selection by **directional density** replaces the Ramsey partition.

## 2. A gauge-invariant local defect

Now allow arbitrary square curvatures. For x in{0,1}^n let c_ij(x) be the sign product around its ij-square. It is independent of x_i and x_j. Define

    alpha = [sum_(i<j) sum_(k notin{i,j}) Inf_k(c_ij)]
            / [binom(n,2)(n-2)],

where Inf_k(f)=Pr_x[f(x)!=f(x+e_k)]. A vertex gauge multiplies each edge sign by the product of its endpoint signs; these cancel on every square, so alpha is gauge-invariant.

Call a coordinate3-face bent when at least one pair of its opposite squares has different curvatures. Let beta be the fraction of bent3-faces. The product of all six face curvatures is+1, since each cube edge occurs twice. Therefore the number of opposite-square pairs with unequal curvatures is either0 or2. Uniform counting of directions/base points gives exactly

    alpha = (2/3) beta,     0<=alpha<=2/3.              (2)

Thus no independence assumption is hidden in this normalization.

## 3. An effective general inequality

Take integers n>=q>=5 and set

    b_q = 1/2 + 1/(2sqrt(q)),
    K_q = binom(q,3) 2^(q-3),
    eta_q = min(1,K_q beta)
          = min(1,(3/2)K_q alpha).

**Theorem2.** Every C4-free H satisfies

    p(H) <= b_q + (3/4-b_q) eta_q.                   (3)

In particular the looser form

    p(H) <= min(3/4, 1/2+1/(2sqrt(q))+(1/4)eta_q)  (4)

is valid, and can be used without sign issues also for q=3,4.

**Proof.** Select a uniform coordinate q-face: choose its q directions uniformly and all outside bits uniformly. Each ambient edge occurs in the same number of these faces, so the mean face density equals p(H).

Such a face contains K_q coordinate3-faces. By symmetry their expected number that are bent is K_q beta. The union bound says the probability of at least one bent3-face is at most eta_q. If there is no bent3-face, each c_ij stays unchanged along every coordinate step in the connected(q-2)-cube of its base points. Hence each pair's curvature is constant throughout the q-face, and Theorem1 bounds its density by b_q.

Every C4-free q-face, good or bad, has density at most3/4 by averaging its coordinate squares, each of which has at most three retained edges. Since b_q<=3/4 for q>=4, averaging good and bad faces proves(3). For q=3 use the direct3/4 bound; the expression on the right of(4) is then3/4 because b_3>3/4. For q=4, b_4=3/4. ∎

## 4. Corollaries and the remaining gap

If H_n is a sequence with alpha_n→0, then limsup p(H_n)<=1/2. Fix q first in(4), let n tend to infinity, then let q tend to infinity. The assumption alpha_n→0 is essential and has **not** been proved for unrestricted extremizers.

There is also a quantitative rate. For small a=alpha, choose q=floor((1/2)log2(1/a)), provided5<=q<=n. Since beta=3a/2,

    eta_q <= (3/2) binom(q,3)2^(q-3) a = O(q^3 sqrt(a)).

Thus p-1/2=O(1/sqrt(log(1/a))) with the displayed finite-q bound available instead of the O-notation. If the chosen q exceeds n, choose q=n or use Theorem1 when alpha=0.

The quoted logarithmic rate is subject to the stated q<=n condition. Uniformly, choose q=min(n,floor((1/2)log2(1/a))) and keep the explicit bound: arbitrarily tiny alpha does not remove the finite-dimension1/sqrt(n) term.

In Fourier language, c_ij is a{±1}-valued function on the n-2 other bits. With normalized Walsh coefficients,

    sum_k Inf_k(c_ij) = sum_T |T| hat(c_ij)(T)^2.

Therefore average curvature Fourier **level** o(n) is sufficient for asymptotic density1/2. Fourier entropy or support cardinality alone is not the same assumption: a parity has one Fourier coefficient and can have linear influence.

An explicit C4-free sequence in `HIGH-INFLUENCE.md` has density strictly above1/2, has both colors C4-free, and nevertheless alpha→2/3. It prevents treating small curvature influence as a consequence of merely exceeding half density.
