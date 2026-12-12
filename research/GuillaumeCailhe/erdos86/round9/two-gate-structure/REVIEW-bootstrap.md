# Independent line-by-line review of the cubic bias bootstrap

Reviewed the complete candidate `../bias-bootstrap/PROOF.md`, including its final recursion and base case without the older sunflower theorem. I found no mathematical gap in the stated theorem for cubic-or-lower edge phases, subject to the named published inputs. This is an independent mathematical review, not a formal proof certificate, peer acceptance, or novelty assessment. It does not validate the unrestricted Erdős 86 conjecture.

## Published input and the strict gap

The primary Balogh--Hu--Lidicky--Liu Theorem 1 was checked through [the authors' PDF](https://lidicky.name/pub/c4free_cube.pdf). It states an asymptotic upper density at most 0.6068, strictly below beta=39/64. This genuinely gives some finite D beyond which all C4-free cube densities are at most beta. The proof neither needs nor claims a numerical D, or a finite-dimension bound at 0.6068.

The bound on the number of directions with p_i>=79/128 is correct. If D or more such directions existed, their coordinate subcube densities would average at least 79/128; a single fibre would exceed beta. The strict margin is 79/128-39/64=1/128. Only edge-density averaging is used in that reduction, not preservation of the quadratic ranks under the new restriction.

## Representation and own-coordinate projection

The inductive class (3) is broad enough to survive the proposed substitution. In particular G is explicitly arbitrary, H is affine in the linear controls, and representations are required only on the directions being counted. These are substantive requirements, not cosmetic ones.

Projecting every factor to x_i=0 preserves the entire represented q_i by its edge invariance. It preserves linear controls, affine coefficient functions, quadratics, and their counts. Thus all controls annihilate e_i and all quadratic factors ignore x_i. It is not necessary to assume these properties of an initial factorization, or to change graph coordinate directions.

## Ramsey compression and bias selection

For an unordered pair i<j, the ordered color (C_i(e_j),C_j(e_i)) has at most 2^(2r) values, even with linearly dependent or zero-padded controls. Homogeneity gives precisely c_i+bP_i+aS_i on every outside fibre. The reversed prefix/suffix naming in other conventions would make no difference, but the candidate's convention is internally consistent.

The mean directional sign bias on the chosen M-clique averages to at least epsilon over outside assignments. Picking one fibre with mean at least epsilon is valid. Individual high biases are not asserted to persist. Since biases are at most one, at least epsilon M/(2-epsilon) current directions have bias at least epsilon/2. Negative values on other directions cannot invalidate this upper-average calculation.

The candidate correctly postpones every regularity test until this fibre is fixed. Arbitrarily large rank loss from fixing many original outside coordinates would be a genuine flaw if the earlier ambient ranks were used, but that inference is absent here.

## Rank grid, including degenerate branches

The realized linear image of (P_i,S_i) has dimension d<=2. Its 2^d assignments are equally likely; the argument does not presume independent prefix/suffix bits at endpoints. On a branch, all H coefficients and G values are fixed. A zero coefficient vector gives exactly a constant sign. A nonzero coefficient vector has current rank at least R in a regular direction, and rank at least R-2d after conditioning. The Gauss bound therefore gives absolute conditional bias at most tau=2^(2-R/2), including affine terms and balanced cases.

Ignoring these small contributions leaves an integer multiple of 2^-d, which is always an integer multiple of 1/4. The error of the weighted sum is at most tau, not the number of factors times tau. This is because there is one resulting quadratic combination on each branch, rather than separate errors for each Q factor.

The stated R makes tau<=min(1/64,epsilon/4). For a current high direction, the particular grid value constructed by deleting small branch terms is at least epsilon/2-tau>=epsilon/4>0. It must thus be at least 1/4. The resulting bias at least 15/64 gives p_i>=79/128, exactly the universal threshold. For k=0 every branch is constant and the same grid argument is exact. No earlier parity-sunflower result is needed for this base case.

## Low-rank removal, including constants and balanced quadratics

For an irregular direction, a nonzero combination has integer polar rank s<R. Its parity dimension is at most s+1<=R; the additional one is necessary for a balanced linear component along the radical and is correctly included. Constants use no nonconstant parity forms. The representation can be chosen without x_i because the combination itself is independent of that coordinate.

Solving for a quadratic factor with nonzero combination coefficient and substituting is exact. The remaining coefficients H_a+lambda_a H_p are affine in the old two controls. The extra term H_p F is a Boolean function of those controls and the at most R new linear parities, so it goes into G. No remaining quadratic factor is silently hidden there: F really is a function of the bounded new linear controls. Thus the presentation has k-1 quadratic factors and at most R+2 controls in the same current cube. Dependencies between new controls or remaining factors are harmless, since neither independence nor joint regularity is required by the inductive assertion.

The direct application of induction to only the irregular high directions is legitimate because assertion (4) explicitly permits all other directions to be arbitrary. If that quantifier were removed, an extra restriction/averaging argument would be needed; the candidate correctly avoids that gap.

## Finite recursion and the cubic conclusion

Both definitions of M use floor(value)+1 and hence satisfy the needed strict inequality. The regular and irregular counts are at most D-1 and U; their sum is strictly smaller than the lower bound in (6) with this M. The base and induction follow. The one-color r=0 case, constant gates, zero combinations, and epsilon=1 cause no exceptional failure. Every recursive call has smaller k; the threshold and new control dimension change only finitely often and never depend on a later-selected ambient dimension.

The Haramaty--Shpilka individual biased-cubic theorem has exactly the required form: boundedly many linear-times-quadratic terms and a function of boundedly many linear forms, over F2. Taking all those forms as C makes their coefficients affine functions of C. Padding gives common finite k(epsilon),r(epsilon). Quadratic phases can be included by one factor with constant coefficient one. No simultaneous alignment conclusion is imported from that theorem.

The final passage fixes epsilon before n tends to infinity and then lets epsilon tend to zero. The prefix-linear all-odd signing gives a matching limit from below, so equality of the cubic-class limiting extremal density with one half follows. The same reasoning does not cover arbitrary Boolean phases lacking bounded presentations at fixed bias. That limitation, and the absence of any prize or priority claim, are correctly stated.

## Finite check and conclusion

The separate `verify_grid.py` checks 1,024 affine-coefficient/branch-table cases using exact rational product formulas on two quadratics with nonzero-combination ranks at least 26. It conditions on two actual coordinates and verifies the quarter-grid error and positive-grid jump; no ambient truth-table or gauge enumeration is performed. This is only a bounded consistency check. The proof reviewed above, rather than those examples, establishes the all-dimensional statement.

No correction is requested. The review found no circular use of half-density, no unbounded hidden parameter, no preservation of pre-fibre ranks, and no unsupported independence of polynomial evaluations.
