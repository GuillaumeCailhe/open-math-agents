# Independent review: one gate with an affine offset

Reviewed `../bias-combinatorics/PROOF.md` after the author declared it frozen for review. This report is an independent written mathematical check. The author's finite checker was not rerun, and no author files were edited.

Verdict: PASS. No gap found in the all-dimension theorem for q_i=L_iQ_i+ell_i with ell_i AFFINE. The proof does not extend automatically to an arbitrary quadratic offset or to a sum of two products. One scope-wording clarification is noted at the end.

## Projection and the high-bias dichotomy

Projecting every factor to x_i=0 preserves its degree bound and the product-plus-offset identity, since q_i itself is invariant under the coordinate-i flip. Thus assuming the factors individually independent of x_i is justified; it is not an additional hypothesis.

For nonconstant affine L, its two fibres have equal measure. On L=0 the phase is ell. If ell is constantly0 there, ell=cL as an affine function, and the phase is a pure gate after absorbing c into Q. If ell is constantly1 there, at most half the edges can be retained, excluding a high direction.

If ell is nonconstant on L=0, its sign mean on that fibre is zero. Since the unconditional sign mean is greater than2delta, the mean on L=1 is greater than4delta, exactly as written. The branch is empty for delta>=1/4. Otherwise the phase on L=1 is a quadratic with nonzero bias, so it depends on R<2log_2(1/(4delta)) affine parities. Nonzero bias removes the possible extra affine shift of the quadratic Walsh support; using R rather than R+1 is legitimate here.

These forms extend affinely from the L=1 hyperplane to the ambient n-1 variables. The complete function is reconstructed from L,ell and those R forms: use ell when L=0 and the given quadratic-fibre truth table when L=1. Hence its parity span has dimension at most R+2. Affine constants add no dimension. Since the whole construction can take place without x_i, the requisite own-coordinate invariance of the parity representation is preserved. The alternative argument via the canonical Walsh support is also valid.

For constant L the phase is quadratic; the same nonzero-bias Gauss fact gives the stated rank bound. The loose integer r_J=2+ceil(log_2(delta^{-2})) bounds all cases. No uniform support assumption is needed.

## Pure gates: all four Ramsey patterns

The pair color uses ordered coefficients on an unordered pair with the natural index order. A monochromatic set therefore gives exactly the four described prefix/suffix patterns. The very coarse bound4^{4m} is sufficient: repeated selection of a vertex and a largest monochromatic neighborhood permits at least4m selections; among their assigned colors at least m agree and form a monochromatic clique.

Outside-coordinate assignments only change the affine constants of the gates. Every resulting coordinate subcube is C4-free. The proof gives a uniform density bound on EACH such subcube and only then averages. It does not assume the original high densities remain high on individual fibres.

Pattern00: every gate is constant on the subcube, so every phase is quadratic, including the identically zero phase when its gate is0. The previous finite quadratic-phase theorem applies directly. With k>=2/delta and m>=2C_Q/delta, the two error terms1/(2k) and C_Q/(2m) are at mostdelta/4 each. Thus the displayed upper bound1/2+delta/2 is correct.

Pattern11: each gate is nonconstant and exactly half of its direction's edges are mandatory retained edges. Two retained gate-one edges meeting at a vertex force both opposite parallel edges to have gate zero, giving a forbidden complete square. Hence the additional retained edges form a genuine matching. Their count at most2^{m-1}, plus the m2^{m-2} mandatory edges, gives sum p_i<=m/2+1. The classification of an edge by its gate is well-defined because the gate is invariant in its own direction after projection.

Pattern01: L_j=a_j+x_1+...+x_{j-1}. A retained bad j-edge and any earlier gate-zero direction would complete a square: its two i-edges are mandatory, while the opposite j-edge has gate zero. Thus a bad j-edge needs all L_1,...,L_j equal1. For j>=2 the equations L_2=...=L_j=1 have independent linear parts on x_1,...,x_{j-1}, giving probability2^{-(j-1)}; requiring L_1=1 can only reduce it. The first gate is a constant and is correctly bounded by p_1<=1, rather than counted as balanced. Summing the geometric series yields m/2+3/2-2^{-(m-1)}. Reversing the direction order converts pattern10 to this same case.

The strict inequality m delta>3/2 excludes patterns11,01,10. The chosen floor-plus-one term in m ensures this even at integer boundary values. No quadratic rank hypothesis is used in these gate patterns.

## Constants and quantifiers

The finite choices k,r_Q,C_Q,m,r_J all depend only on delta, never on n. For pure-gate high directions, Ramsey gives at most4^{4m}-1. For the bounded-parity high directions, F(r_J,k) of them would contain a sunflower with total density at most k/2+1/2, contradicting total density greater than k/2+k delta because k delta>=2. Thus that class has at most F(r_J,k)-1 members.

Their sum is exactly the stated T(delta)=4^{4m}+F(r_J,k)-2. Bounding the remaining directional densities by1/2+delta and the exceptions by1 gives the deliberately loose density estimate1/2+delta+T(delta)/(2n), also valid when T(delta)>n. Fixing delta before n tends to infinity, then taking delta to zero, proves the asserted limsup. The formula is only needed on high directions; other directional phases do not enter the induced subcubes used for those high-direction selections.

## Scope and wording

The actual theorem covers a new class beyond the previously treated bounded-parity perturbation criterion. It does not literally contain EVERY earlier C_t class Q+G(M_1,...,M_t), and the old class need not contain it either. In particular an arbitrary quadratic offset added to a cubic product is excluded by the present proof. To avoid suggesting an unproved inclusion, 'adds a new class beyond the earlier theorem' is clearer than an unqualified claim that the new class extends the whole old class. This wording point does not affect the theorem or its proof.

The proof is a genuine all-dimension positive result for its stated subclass, not a finite computational observation. It retains the necessary limitations: no general all-cubic result, no arbitrary quadratic offset, no polynomial-evaluation independence, and no unrestricted prize claim.
