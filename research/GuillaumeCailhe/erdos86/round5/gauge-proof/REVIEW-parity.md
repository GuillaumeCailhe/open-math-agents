# Independent counter-review of the parity-span argument

12 December 2026. Reviewed `parity-sunflower/PROOF.md`, Sections1–6, independently of its regression program. **No mathematical gap detected.** The argument proves the stated restricted-class asymptotic theorem, including all quadratic F2 edge phases with coefficients depending on n. It does not prove the unrestricted Erdős86 problem. This is a reasoned review, not formal verification or a bibliographic novelty determination. No author source was edited and no large computation was run.

## 1. Strong sunflower induction: zero spaces and repetitions

The recurrence F(0,m)=m and F(r,m)=(m−1)+(2^(r(m−1))−1)F(r−1,m) is sufficient. The greedy collection is an indexed collection whose sum is direct; zero spaces do not obstruct adding further members, including further zero spaces. Thus if it stops with t<m, **no unselected zero space remains**. Every remaining space has nonzero intersection with its sum S. The positive lower bound on the number of remaining members also excludes S=0 in that branch.

The number of remaining indices is at least (2^(r(m−1))−1)F(r−1,m), while S has at most2^(r(m−1))−1 nonzero vectors. Each remaining index contributes an incidence. Hence some nonzero v belongs to at least F(r−1,m) indexed members. Repetitions are counted as separate indices throughout, which is legitimate.

Quotienting those members by <v> reduces every dimension by one. The induction's core in the quotient lifts to its **full** inverse image U, and U lies in every chosen member: if an element has the same quotient as an element of V_i, their difference belongs to <v>⊂V_i. Joint directness after quotienting by U follows exactly from the induction. This gives the strong property needed for probability, rather than only pairwise intersections. Members equal to U and zero petals are harmless.

The case r=0 and the indexed repeated-space cases therefore require no missing exception.

## 2. Conditioning is stable under precisely the selected flips

For selected direction j, U⊂V_j and V_j⊂{a:a_j=0}. Therefore **every** form in U annihilates e_j. This is the key cross-direction fact: it follows from containment in V_j, not just from containment in V_i for a different i. Every selected flip preserves each core fibre and its uniform measure.

Conditioning on U means conditioning on a consistent assignment to a basis of U (equivalently, a value in U*). All such assignments have positive probability because the evaluation map from F2^n onto U* is surjective. The wording about values of all forms is correct with this standard interpretation.

Bases of U and the jointly direct petals are linearly independent as forms. Under uniform x their joint values are uniform; after fixing the core, petal values remain mutually independent. For A_ij={f_i(x)=f_i(x+e_j)=1}, translation merely adds a fixed vector to the V_i parity values. Thus A_ij depends on petal i and the fixed core only; A_ji depends on petal j only. The two events are independent on the fibre even though the original coordinate flips need not preserve individual petal values.

Their marginal lower bounds 2p_i(u)−1 and2p_j(u)−1 are valid because the selected flips preserve the core fibre. If both conditional densities exceed1/2, their independent intersection has positive probability, contradicting the exact four-edge square condition. At most one selected conditional density exceeds1/2. Integration gives sum p_i≤m/2+1/2 as claimed. Large marginal densities attained on different core fibres do not invalidate this argument, because the inequality is first summed separately on every fibre.

## 3. Fourier representation and affine offsets

Walsh expansion of f_i uses characters (-1)^(a.x). Invariance under e_i makes all coefficients with a_i=1 vanish. Consequently the span of its nonzero Fourier support really is contained in a_i=0, and a basis of that span determines the function. The constant character a=0 adds no dimension. Offsets in affine parity forms can be absorbed into the truth table; they do not require changing the cube directions or adding a spurious parity dimension.

The argument only needs low-dimensional spans for the selected directions, not for every direction. Their indices remain distinct even when their subspaces coincide.

## 4. Quadratic bias with linear and constant terms

For q of algebraic degree≤2, B(x,a)=q(x+a)+q(x)+q(a)+q(0) is alternating bilinear. The change of variables y=x+a gives the stated identity for mu². The inner character sum vanishes unless a is in the radical K. On K, q(a)+q(0) is linear, so its sum is zero or |K|. Thus mu is zero or |mu|=2^(−R/2), including affine q with R=0.

For nonzero bias the linear restriction on K must vanish. This proves q(x+a)=q(x) for all a∈K, rather than merely asserting a small quadratic rank. Hence the whole phase, with its affine terms, is a function of R linear forms from K-perp.

The coordinate condition is also valid. Invariance under e_i gives q(x+e_i)+q(x)=0; putting x=0 gives q(e_i)+q(0)=0, and then B(x,e_i)=0 for every x. Therefore e_i∈K and K-perp lies in a_i=0. No unsupported coordinate change occurs.

In particular, a balanced linear function has R=0 but no zero-dimensional representation; the proof never makes that error because the compression is used only after nonzero bias has been established.

## 5. Thresholds and order of limits

If every selected p_i exceeds1/2+1/(2m), a set of m such directions has total density strictly larger than m/2+1/2. This strict inequality contradicts the sunflower bound. Thus there are at most F(r,m)−1 exceptional directions. Bounding each exceptional density by1 gives the displayed loose error (F(r,m)−1)/(2n); it remains valid when F(r,m)>n.

For a quadratic sign, the same density threshold gives mu_i>1/m. Therefore 2^(−R_i)>1/m² and R_i<2log2(m). The chosen r(m)=ceil(log2(m²)) is a valid, slightly loose integer bound. This applies only to the high-bias directions; balanced high-rank phases need no compression and contribute exactly1/2 each.

For each **fixed m**, r(m) and F(r(m),m) are finite constants independent of n. First taking limsup as n→infinity, then taking m→infinity, proves the conclusion. There is no illicit uniform bound on every quadratic rank, no exchange of these limits, and no assumption that r is fixed across different choices of m.

## 6. Citations and scope

The cited [Ihringer–Kupavskii paper](https://arxiv.org/html/2505.03671v2) does use the strong vector-space definition with quotient petals in general position (Introduction). Its stated theorem concerns equal-dimensional families without repetitions, whereas the note supplies its own induction for the more flexible indexed formulation. It is used as context, not as an unsupported substitute for that induction.

The cited [Carlet book, Proposition55, printed p.194](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf#page=194) gives the quadratic unbalanced/linear-kernel criterion and the same bias magnitude. The note's direct derivation agrees with it and handles the affine terms explicitly.

The final theorem is genuinely uniform over arbitrary n-dependent quadratic Boolean edge phases satisfying the edge-invariance and C4-free hypotheses. It does not cover arbitrary Boolean edge functions or arbitrary vertex gauges. The last paragraph correctly preserves this limitation. No correction is required for the stated result; the optional wording clarifications above do not alter the proof.
