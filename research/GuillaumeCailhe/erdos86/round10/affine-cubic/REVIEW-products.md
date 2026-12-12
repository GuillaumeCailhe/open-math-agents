# Second independent review of the quadratic-product theorem

Read `../quartic-products/PROOF.md` line by line without editing that file or rerunning its checker. No mathematical gap found in the stated restricted theorem. This is a mathematical review of the argument and its dependencies, not formal verification, novelty assessment, external acceptance, or an unrestricted Erdős 86 result.

## Quantifiers, projection, and the auxiliary classes

The finite constants are dimension-independent at each fixed threshold. Threshold formulas are needed only for epsilon in (0,1]; the theorem's statement for larger positive epsilon is vacuous because a sign mean cannot exceed one. Representations are required only on the high directions, which is sufficient for every selected-direction application of the auxiliary bounds.

Projecting the complete phase identity to x_i=0 is legitimate even if its separate initial factors are not invariant. Degrees and control counts do not increase. The projected controls annihilate the own coordinate, justifying the Ramsey formula C_i=c_i+bP_i+aS_i without a missing x_i term. Choosing a fibre by its mean bias, rather than claiming preservation of every high bias, is correct. The lower count epsilon M/(2-epsilon) follows from the upper bound one on every sign mean.

The parity-only base is valid for arbitrary truth tables. The actual prefix/suffix image has dimension zero, one, or two, so the mean is a multiple of one quarter. Its positive grid value gives a density above the imported general threshold. No parity-sunflower theorem or independence of polynomial evaluations is needed.

The auxiliary class G(C)+H(C)Q correctly permits an arbitrary coefficient H. Its high-rank branches are either constant signs or small quadratic biases; its low-rank case uses rank+1 parities and is bounded by the parity-only theorem. All ranks are tested after the outside assignment, and the only subsequent rank loss is at most four. The thresholds, floor-plus-one inequalities and error margins in (6) are sufficient. This auxiliary theorem does not silently presume the affine-coefficient version is closed under substitution.

## Product regularity and the quarter grid

Identity (9) is exact. On each control branch, regularity bounds the three sign means for U,V,U+V by tau_P, including their affine parts. The conditional product sign mean is therefore within 3tau_P/2 of +1/2, and the offset multiplies this reference value by a sign.

The quarter grid is justified by the absence of zero reference branches here. With image dimension two, the reference mean is the sum of FOUR values in {+1/2,-1/2} divided by four; the sum of four signs is even, yielding an integer multiple of 1/4 rather than merely 1/8. Image dimensions one and zero give subgrids. This distinction is essential and the proof states it explicitly. It would fail for a proposed combined class allowing some regular branch references to vanish while others remain half-signs.

The displayed bounds 3tau_P/2<=3/256<1/64 and 3tau_P/2<=3e/16<e/4 ensure that a current mean at least e/2 has positive reference grid value. Thus its actual mean is at least 15/64 and its retained density at least 79/128. The imported directional count applies to those densities, without carrying ranks into any further coordinate restriction.

For an irregular pair, all three cases (10) are correct. In particular U*V=U*(1+F) when F=U+V uses the Boolean identity U^2=U. A rank below integer R_P requires at most R_P affine parities, including balanced linear terms. The resulting coefficient is an arbitrary function of the enlarged controls, exactly the class of section 3. No bias loss or additional outside conditioning occurs. The counts T_0, then T_1, then T_P are therefore noncircular.

## Arbitrary quadratic offset

Equation (11) has coefficient absolute sum two, so a phase bias at least epsilon forces one of A,A+U,A+V,A+U+V to have absolute bias at least epsilon/2. It need not have positive bias, and the normal-form argument correctly does not require that. Its quadratic Gauss parity dimension is at most floor(2log_2(2/epsilon)).

The completed-product identity (13) has the correct crossed constants: (U+v)(V+u)=UV+uU+vV+uv, which cancels against S+uv. It preserves the complete function and its positive bias, not just its cubic or quartic top part. Own-coordinate invariant parity representations can be chosen because the initial factors were projected first. Applying T_P at the original positive threshold then proves the finite direction bound and the stated order of density limits.

The prefix-linear all-odd signing is in the class by taking U=0 and A linear; it supplies the matching limiting lower bound. Thus equality of this restricted class's limiting extremal density with one half is supported.

## Frontier and conclusion

The section 6 example is exact. Private linear bits make the four quadratic evaluations independent uniform bits, while the disjoint paired quadratic terms give every nonzero combination polar rank at least 2r. The means of the two independent quadratic products are both 1/2, and the independent ps offset contributes another factor 1/2, producing mean 1/8. The example is properly classified as a function-level barrier, not an admissible dense graph.

The two new positive classes must remain distinct: adding this quadratic product to a linearly controlled quadratic or cubic presentation can introduce zero reference branches, destroying the even-sign argument above. No addition-closure or all-quartic result is proved by the reviewed text. The stated limitations agree with the argument.

No correction requested. The review did not rely on rerunning the author's finite checker.
