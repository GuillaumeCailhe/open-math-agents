# Independent mathematical review of round7 Ramsey552 structure

Reviewed `../ramsey-structure/RESEARCH.md` and read the matching-obstruction implementation. No author files were modified, and no new large run was performed. The finite scripts' reported outputs were not independently rerun in this review; the conclusions below concern the mathematical derivations and the displayed construction.

Verdict: no mathematical error found in identities(1)-(5), uniform estimates(6), root blocks(7)-(8), or the infinite matching-deletion obstruction. One minor explanatory case split is noted below. No resolution of the prize problem follows from these results.

## Subset identities and estimates

Each unordered pair of S has either zero or one common neighbor. Summing its contribution over all possible common neighbors proves(1), including adjacent pairs and triangles. Using sum_x t_x=M and t_x^2=2binom(t_x,2)+t_x gives exactly(2).

For(3), bound M/N from above by Delta*f/N, its squared contribution from below by d^2 f^2/N^2, and discard the nonpositive defect term. This yields f(Delta-1)/N+f^2(N-d^2)/N^2 with the stated signs. The separate bounds remain legitimate even where u-u^2 is nonmonotone.

For(4), Cauchy gives support size at least M^2/[f(f-1)+M]. This ratio is increasing for M>=0 and f>=1, so substituting M>=df gives d^2 f/(f+d-1). Open neighborhoods may overlap S, as the note correctly states.

For(5), nonnegative variance gives2e_B(S)<=f(f-1)+M-M^2/N. If df>=N/2, the last two terms decrease with M on the applicable interval; substituting df proves exactly the displayed inequality. This monotonicity requires the threshold and the note includes it.

In the band N=d^2-d+1+e, e<=Cd, the radius-two count gives Delta<=d+floor(e/(d-1)). For fixed C,T and f<=Td, M=df+O_C(f), N=d^2+O_C(d), hence mu=f/d+O_{C,T}(1/d). Both error terms in(3) after subtracting f/d are O_{C,T}(1/d), proving the uniform variance estimate. Expansion at f/d->s>0 follows by direct division in(4).

Minor explanatory clarification: the induced-defect average-degree consequence for ALL f=Theta(d) needs a case split. For df>=N/2 use(5), obtaining average degree at most d-1+f(N-d^2)/N=d+O_{C,T}(1). For df<N/2, the elementary bound2e_B(S)/f<=f-1<N/(2d)-1<d for all sufficiently large d suffices. Thus the claimed consequence is valid; it does not follow from(5) alone below its stated threshold.

## Root blocks and the coefficient2C+1

G[N(v)] has maximum degree one, because two neighbors of one of its vertices would produce a C4 through v. The X_i are disjoint by the same common-neighbor argument. Their sizes are deg(u_i)-1-a_i with a_i in{0,1}. Summing gives

    |F|=N-1-sum_{u in N(v)}deg(u)+2tau_v
       <=N-1-(d-1)r<=e.

A point x in X_i has exactly one neighbor in N(v), no edge to v, and at most one neighbor in every X_j, including j=i. All other neighbors lie in F. Thus the number of occupied blocks is exactly deg(x)-1-b_x, and the stated missing-block formula and bound(7) are correct. Matched root neighbors prohibit edges between their corresponding blocks by an explicit four-cycle.

Apply the subset variance to S=F and t_x=b_x on X. Chebyshev concerns the uniform measure on ALL N vertices; restricting its exception set to X still leaves at most epsilon*N exceptions, exactly as stated. In the band,

    K<=C+o(1),  mu_F<=C+o(1),  V_F<=C+o(1).

Therefore K+1+mu_F+sqrt(V_F/epsilon)<=2C+1+sqrt(C/epsilon)+o(1), with C,epsilon fixed. The coefficient2C+1 is correct. For C=0 the same conclusion holds by continuity, or directly F empty. The assertion is about almost all points, not pointwise.

## Matching mechanism

For nonadjacent v,x with N(v) intersect N(x)={z}, every target u in N(x) minus{z} has at most one neighbor in N(v), by C4-freeness. Every source a in N(v) has at most one neighbor among those targets, since two would be two common neighbors of a and x. Target and source endpoint sets are disjoint: their only possible original overlap was z, which is excluded from targets. The deleted edges therefore form a matching.

Neither v nor x is an endpoint, so their entire neighborhoods, including vz and xz, survive. Every target u remains a neighbor of x but loses every possible neighbor in N(v). It is outside N[v] and becomes a point of F_v(H). Consequently x stays in X_z, all its other neighbors lie in F, and it has zero neighbors in any block. This proves its missing-block count is the full unchanged degree of v.

## Why the characteristic-two matching is nonempty

The classical seed used here can be written directly as vertices W minus{0}, where W is a two-dimensional vector space over F_q with a nondegenerate alternating form omega, and adjacency omega(a,b)=1. This is exactly the q-even orthogonal-polarity deletion in the note. To see the equivalence, use the symmetric dot product on F_q^3, put p=(1,1,1), and normalize each nonabsolute projective point to sum of coordinates1. It has a unique form p+w with w in p-perp. Here B(p,p)=1, B(p,w)=0, B restricted to p-perp is nondegenerate alternating, and deleting the pole removes w=0. Adjacency becomes B(w,w')=1.

For any edge xz, let u=x+z. In characteristic two, omega(x,u)=omega(x,z)=1 and omega(z,u)=omega(z,x)=1. The vector u is nonzero and distinct from x,z. It is the unique common neighbor by nondegeneracy or C4-freeness. Hence u is an allowed target and z is one of its source neighbors, proving that uz is actually deleted. The matching is nonempty, so the minimum degree drops from q to exactly q-1, while v and x keep degree q.

The defect groups are the nonzero one-dimensional subspaces of W. For a group distinct from the group of v, exactly one vector is adjacent to v. Since q>=4 leaves q-1>=3 vectors in that group, a nonadjacent x in a distinct group exists; independent vectors have one common neighbor. This justifies the choice of v,x for every q=2^k>=4, not only the finite checked cases.

For d=q-1,

    e=(q^2-1)-(d^2-d+1)=3q-4=3d-1<3d.

The unchanged degree of v is q=d+1; x has q-1=d neighbors in F and misses all q blocks. Thus the pointwise O_C(1) claim is indeed false already at C=3 on an infinite actual-graph family. The note correctly limits this conclusion to the proposed shortcut and does not claim that the family refutes Ramsey552.

The [Bachraty primary dissertation summary](https://www.svf.stuba.sk/dokumenty/docs/autoreferaty/2020-21/bachraty.pdf) was consulted for the classical seed context. The triangle/nonempty-matching argument above is derived explicitly, so it does not depend on an unstated assertion that every C4-free regular graph has triangles, which would be false.

The final discussion of net completion is appropriately conditional: variable blocks, partial matchings and exceptional points do not constitute an existing finite net. The variance-based estimate requiring a sqrt(d)-scale cutoff to guarantee only O(d) exceptions is an accurate limitation of that bound, not an impossibility theorem for all repair strategies.
