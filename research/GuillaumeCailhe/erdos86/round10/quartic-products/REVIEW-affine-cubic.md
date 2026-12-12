# Independent review: bounded linear control of cubic factors

Reviewed the complete `../affine-cubic/PROOF.md`. No author files were edited and no duplicate checker or large run was performed. This is an independent written mathematical review.

Verdict: PASS relative to its explicit external inputs. No gap found in the balanced correlation lemma, functional-rank restriction bound, mixed-factor regularity argument, closure, lexicographic induction, or asymptotic quantifiers. The conclusion remains a bounded-presentation theorem and does not automatically cover all quartics.

## Balanced low-functional-rank cubics

If F=Gamma(A_1,...,A_s), expand the sign truth table phi=(-1)^Gamma on the UNIFORM formal s-bit cube. The expansion is a pointwise identity and may be substituted into arbitrary, correlated quadratic evaluations. Multiplying by(-1)^F and averaging gives the displayed identity1=sum hat(phi)(lambda)E(-1)^{F+sum lambda_jA_j}. Parseval applies to the formal truth table, not to the actual quadratic distribution; its use is justified. The L1 bound2^{s/2} forces an absolute correlation at least2^{-s/2}, including when F itself is balanced.

F+P still has algebraic degree at most three. Applying Haramaty--Shpilka at threshold2^{-R/2}, then adding back P as one quadratic term with constant coefficient, gives finite linear-control and quadratic-factor counts depending only on R. Lower-degree cases are included separately. The requirement that F itself be cubic is important; this would not be a proof for an arbitrary function of quadratics having degree four or larger.

When F ignores its own edge coordinate, project a functional-rank representation before applying the structure theorem. This keeps at most R quadratic inputs and permits the structure theorem to run on the other coordinates. Thus all resulting factors can be chosen own-coordinate invariant.

## Functional quadratic rank under restriction

For a codimension-d affine restriction, use affine coordinates z normal and y tangent. Extend the restricted quadratic inputs independently of z. The identity

    F=F|_(z=0)+sum_j z_j R_j(z,y)

is a valid telescoping decomposition of a cubic, with every R_j quadratic. It requires2d additional degree-at-most-two inputs, namely z_j and R_j. The outer combining function may be arbitrary, so these inputs suffice to compute the original F and prove rk_2(F)<=rk_2(F|A)+2d. Cross terms between several z variables are correctly allowed inside R_j. The statement would be suspect if all R_j were required to depend only on y, but the actual proof explicitly avoids that error.

Affine origins and algebraic-degree preservation under affine coordinate substitution cause no problem. This is an algebraic identity, not a claim that a general affine map preserves cube edges.

## Ramsey compression and regular directions

Own-coordinate projection preserves the displayed presentation counts and types. Ramsey cross-evaluation colors turn the controls into affine functions of the two actual prefix/suffix parities after an outside assignment. Choosing one assignment preserves only the mean sign bias, which is sufficient for the threshold count epsilon*M/(2-epsilon). The text does not assume high conditional biases for all directions.

Both rank tests are imposed after this assignment on the current cube. For a pure quadratic coefficient vector, the polar rank loses at most four on the two-control fibre, giving the stated Gauss bound. For a nonzero cubic coefficient vector, a conditional absolute bias at least tau gives restricted functional rank at most B_3(tau). The just-proved restriction lemma then bounds the ambient rank by B_3(tau)+4, contradicting the STRICT regularity threshold. Thus the conditional mean is less than tau. Constants or lower-degree cancellations are included in these tests and are correctly classified irregular.

If all coefficient vectors vanish, the branch is the sign of a constant control value. Every branch has weight1,1/2 or1/4. Discarding the small terms therefore gives the quarter-grid with error at most tau. The positivity threshold and tau<=min(epsilon/4,1/64) imply p_i>=79/128. The universal D-1 bound applies without requiring rank preservation in a further subcube.

## Closure of the two reduction operations

For a quadratic-irregular direction, a nonzero combination of polar rank below R_2 can be encoded with at most R_2 parities, including a possible balanced linear term. Solving for one quadratic factor leaves a-unchanged, reduces b by one, and absorbs its product with the old arbitrary coefficient into the new truth table. The count(a,b-1,2+R_2) is valid.

For a remaining irregular direction, solve the mixed low-functional-rank relation for one cubic factor. Lemma1 gives new quadratic factors and controls. Coefficients of the old factors are modified by XOR with the old selected coefficient; they remain arbitrary functions of the old controls. The new G contains the product of that old coefficient and G_new. New quadratic coefficients are products H_old(C)*L_j(M), which are arbitrary functions of the enlarged controls. This is permitted explicitly. Requiring them to remain affine would leave a genuine gap, but that restriction is absent from the actual class.

The parameters(a-1,b+K_3,2+S_3) are therefore safe. Even a mixed combination that is already quadratic or constant still removes the chosen cubic label; Lemma1 includes those cases. All substitutions are exact in the same current cube and preserve the directional bias.

## Lexicographic induction and scope

Use outer induction on a, proving all b at that a by inner induction. The quadratic reduction decreases b at fixed a; the cubic reduction decreases a while increasing b by a finite amount. Both invoke already available bounds for every control count and threshold. The number of controls does not need to remain monotone because the induction statement is uniform over it.

Rank thresholds and structure counts depend on the fixed epsilon, before M and its Ramsey threshold are selected. The inequality defining M makes the current high count strictly exceed the sum of regular, quadratic-irregular and cubic-irregular bounds. The high-direction-only formulation allows the inductive bounds to apply to each class separately while the other directions are arbitrary. The(a,b)=(0,0) case has an exact quarter-grid and supplies the base.

The resulting fixed-parameter directional bound implies the stated half-density limit after first n grows and then epsilon decreases. It covers bounded sums of linear-times-cubic terms and arbitrary quadratic additions with bounded-parity perturbations. It does not supply a bounded linear-control representation for products of arbitrary quadratic gates, and Haramaty--Shpilka's quartic decomposition includes such products. The proof correctly stops short of an all-quartic theorem or unrestricted Erdos86 claim.
