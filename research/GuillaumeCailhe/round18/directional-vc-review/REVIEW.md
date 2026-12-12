# Independent review — directional L1 / VC packing

Verdict: **PASS as a conditional theorem.** No mathematical gap found in `work/prize-round18/erdos86/PROOF.md`. Final reviewed SHA-256: `ec941ec60da936b030deaeac9cf903fd2311431faa00def31f11c074a48f7b27`. The initial reviewed hash was `7c1cc8a270ab7ce07dbb035820457b4e8e846fcb5cd728b219bfe76be7075382`; the final adds the triangular barrier below without changing the argument. This is not a solution of Erdős86 and does not establish newness of the packing method. The bibliography and prize status were outside this mathematical review.

## Square inequality and conventions

The common domain must be the full vertex space with uniform measure, as the draft explicitly says. Own-coordinate invariance is essential for identifying the four local comparisons. Each i-edge is counted twice in the vertex average, giving p_i equal to directional edge density without another factor of two.

For the four face edge values a,b,c,d, the proposed inequality is immediate when the retained-edge count is at most two. At count three, exactly two of the four cross comparisons differ, so the average L1 distance is 1/2 and equality holds. The forbidden all-one face would have distance zero and p_i+p_j−1=1, so C4-freeness is used at the correct point. Averaging proves distance >= p_i+p_j−1. Thus high directions have separation >=2δ and cannot give duplicate functions. Counting high directions rather than distinct functions is therefore justified.

## Sampling, Sauer and constants

All transitions of the submitted proof are valid:

- For M>=2, η=2δ>0 and t=ceil(3 ln M/η), pair collision probability is at most M^−3. The union bound is <1/(2M), so some sample distinguishes every function.
- Repeated sample points do not invalidate Sauer. They can be deleted; bounding the remaining trace count by the t-point expression is safe.
- d=0 means every function is pointwise identical, so a separated family has at most one member. The right side with exponent zero is exactly one; M=0 and M=1 are covered. The argument never divides by d in this branch.
- If t<d, the bound M<=2^t<2^d suffices. Otherwise Sauer's standard binomial estimate gives M<=(et/d)^d.
- For M>=2 and η<=1, t<=(3+1/ln2) lnM/η<5 lnM/η. Thus y=lnM/d satisfies y<=ln(Ay), A=5e/η. The draft's comparison at y0=2ln(2A), using monotonicity of exp(y)/y above one, correctly gives y<y0. This yields (10e/η)^(2d), hence (5e/δ)^(2d).

The fixed-δ asymptotic limit is in the right order: d_n=o(log n) first makes the packing numerator n^{o(1)}=o(n); then δ tends to zero. No uniformity in δ or fixed function class across dimensions is needed. The bound p<=1/2+δ+M/(2n) safely weakens the slightly better coefficient (1/2−δ)M/n.

An optional constant improvement is available without changing the argument's nature: t=ceil(2lnM/η) gives t<=4lnM/η and y<=ln(4e/η)+ln y; ln y<=y/2 gives M<=(4e/η)^(2d). The submitted weaker constant is already correct and need not be changed for validity.

## Concrete limitation: C4-free graphs can have maximum possible VC dimension

For every n>=1 set

    f_i(x) = 1{ x_1+...+x_(i−1) = 0 modulo 2 }.

In particular f_1=1. Each function is independent of its own coordinate and defines a legitimate undirected cube subgraph. For i<j, flipping i toggles f_j, so the two j-edges in every (i,j)-face are complementary. The graph is C4-free. Its directional densities are 1,1/2,...,1/2 and total density is 1/2+1/(2n).

Nevertheless its direction-function class has VC dimension **exactly floor(log2 n)**. The upper bound follows from its n members. For the lower bound put d=floor(log2 n), and choose an arbitrary d×n binary evaluation matrix whose first column is all ones and whose columns include all 2^d patterns. Every row is realized by a vertex: if desired row values are v_1=1,v_2,...,v_n, choose x_i=v_i+v_(i+1) modulo2 for i<n and x_n=0. Then each prefix parity is 1−v_i. The resulting d vertices are shattered. They are distinct because the full set of column patterns distinguishes any pair of rows.

Consequently neither C4-freeness nor dependence of every f_i on a single parity implies d=o(log n). The new criterion measures joint complexity, not the individual parity complexity covered in earlier results. This is a counterexample to that possible inference, not to the submitted conditional theorem, and not an excess-density construction.

For a common partition into A cells, the submitted d<=A statement is safe. An even simpler argument works for that special case: at most 2^A distinct direction functions exist, and any directions of density strictly above 1/2 must be distinct. Hence total density is at most 1/2+2^(A−1)/n. The common-partition corollary alone does not require the VC packing machinery. This observation does not remove the general missing structural assumption.

## Independent bounded checks and scope

`check_triangular_vc.py` passed: explicit shattering witnesses for n=1,2,3,4,5,8,9,16,17,32, including d=0 and d=1; own-coordinate invariance, directional densities and all faces checked for the listed n<=8. It uses one CPU and verified BelowNormal priority on Windows. The all-dimension proof is the written construction above, not these finite checks.

The author's existing exhaustive Q3 checker was read, not redundantly rerun. The initial version did not declare ctypes HANDLE prototypes or verify return codes, leaving affinity/priority unverified. This execution-policy caveat is **resolved in the final source**, SHA-256 `647133594b49873df9853be23cd5d36af169a693f4dd80c8005d859628f9c7e6`: the prototypes are declared and failing API calls raise. These final lines were independently inspected. The author reports a passing replay including 31 shattering fixtures and rejection under `-O`; our own separate result remains recorded in `check-results.json`. No author files changed, no publication or external contact.
