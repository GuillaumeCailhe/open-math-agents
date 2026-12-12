# Independent review: reduction to ordered two-gate cubic phases

Reviewed `../cubic-curvature/REDUCTION-controls.md`, including the appended equality-of-limits argument. No author files were edited and no large run was made. This is a written mathematical review, not a rerun of its checker.

Verdict: PASS. The exact reduction and equality of asymptotic extremal densities are valid. The ordered two-gate bound itself remains unproved; the note correctly states that limitation. One averaging convention worth spelling out is recorded below.

## Individual structure and projection

The cited Haramaty--Shpilka biased-cubic theorem supplies boundedly many linear factors and a function of boundedly many linear forms. Taking a basis of the span of their linear parts gives the displayed representation with a quadratic offset. Constant pieces of affine product factors contribute only quadratics to A_i; affine shifts in arguments of G_i are absorbed into its truth table. Thus linear controls are sufficient. The bound O(log^4(1/epsilon)) is consistent with the cited cubic result as epsilon tends to zero, with no numerical constant being claimed.

Padding with zeros is harmless: linear independence is not required by the later coloring. After projecting x_i to zero a previous basis could become dependent, but the representation and finite indexing length remain valid; one can either retain the padded list or rebasis it. The projection preserves all degrees and the exact edge exponent because q_i itself is invariant under flip_i. Every displayed factor can therefore be made own-coordinate independent. The bias is unchanged because the function, not merely its distribution, is unchanged.

## Color orientation and normal form

For i<j the ordered color is(v_ij,v_ji)=(a,b). Hence for a fixed direction i, later selected coordinates have control coefficient a and earlier ones coefficient b. The resulting prefix coefficient is b and suffix coefficient a, exactly as stated. The number of colors2^{2r} is independent of the ambient dimension, and the ordinary graph Ramsey theorem is applicable with the inherited order.

After fixing outside coordinates, each control is c_i(y)+bP_i+aS_i. Constant coefficients times the restricted quadratic factors contribute quadratics to A_i^y; prefix and suffix coefficients combine into B_i^y and D_i^y. An arbitrary Boolean truth table on two input bits has algebraic degree at most two. Its composition G_i(c_i+bP_i+aS_i) is therefore quadratic, even if those two parity forms are dependent or constant. Absorbing it into A_i^y is legitimate. Every component remains independent of the own free coordinate z_i.

Thus the exact ordered form A_i^y+P_iB_i^y+S_iD_i^y is obtained on EVERY outside fibre, not just a favorable or biased one. These are ordinary coordinate subcubes, so C4-freeness is preserved without an unsupported linear transformation of edge directions.

## Conditional implication at a fixed bias threshold

If a uniform ordered-class bound1/2+beta_m is known with beta_m<epsilon/2, a Ramsey-selected set of m original directions each having p_i>=1/2+epsilon/2 contradicts that bound after averaging the fibre densities. The proof uses the high-density condition only for the original directional means. It does not claim that conditional means remain high on individual fibres.

All thresholds are correctly ordered: epsilon fixed, then r(epsilon), then m and the finite Ramsey threshold, with n free to grow afterward. A bounded number of high directions for each fixed epsilon yields asymptotic half-density, even if other directions have arbitrary phases. The optional density-to-high-count estimate delta/(1-delta) is also correct for the stated strict overall excess.

## Equality of extremal limits

Both classes are hereditary under coordinate faces. In the ordered class, fixing a removed coordinate adds a constant to the corresponding prefix or suffix; its product with B_i or D_i is quadratic and is absorbed into A_i. Hence the form persists with the inherited remaining order.

To deduce a_n<=a_m, average over ALL choices of m free directions AND all assignments outside them. Every edge occurs in the same number of these coordinate m-faces, so their average density equals the original graph density. Some face has at least that density. Merely fixing one arbitrary m-direction subset would not suffice, because that subset's directional average may be lower. The text's phrase 'averaging over coordinate m-fibres' is valid when read as the full average; explicitly naming both averages avoids ambiguity. This clarification was sent to the author.

The hereditary maxima are therefore nonincreasing, so their limits equal their infima. The canonical prefix-linear all-odd graph belongs to the ordered class and has density1/2+1/(2n), giving the lower limit1/2. Inclusion gives alpha_ord<=alpha_cub.

For the reverse direction take1/2<t<alpha_cub and0<eta<t-1/2. An ambient cubic graph of density at least t has at least eta*n/(1-t+eta) directions with density at least t-eta: upper-bound high directions by1 and the others by t-eta. Their fixed sign-bias threshold epsilon=2(t-eta)-1 is strictly positive. For each fixed m, sufficiently large n permits Ramsey extraction. The selected directional mean is at least t-eta, so the average outside-fibre density is at least that value and at least one ordered-class fibre attains it. Consequently a_m^ord>=t-eta for every m, and alpha_ord>=t-eta. Taking eta down to zero and then t up to alpha_cub proves equality. If alpha_cub=1/2 the equality follows immediately from the lower bound and inclusion.

No exchange of a growing Ramsey threshold with a fixed-dimensional limit is used. The ambient n is chosen after t,eta,m and all corresponding constants are fixed.

## Scope

The reduction is an exact equivalence of the two asymptotic extremal densities, not a proof that their common value is1/2. It provides no new numerical upper bound by itself. The remaining class has TWO ordered gates and an arbitrary quadratic offset; the separate positive theorem for one gate plus an AFFINE offset does not settle it. No automatic alignment, preservation of high conditional bias, or nonlinear-factor independence is inferred.
