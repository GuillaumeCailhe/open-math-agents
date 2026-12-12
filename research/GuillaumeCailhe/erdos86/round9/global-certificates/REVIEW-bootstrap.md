# Independent line-by-line review of the bias bootstrap

Reviewed `../bias-bootstrap/PROOF.md`, raw SHA256

    b916af73ba14336babc36885ad43cc35ebed650f726846b927c429de3a09eafb

and independently consulted the cited primary Balogh--Hu--Lidicky--Liu paper, arxiv1201.0209v2, Theorem1. The source gives the asymptotic C4-free hypercube density bound0.6068. Its computer-assisted certificate was not recomputed here. No root manuscript or earlier-campaign files were modified.

Verdict: PASS as a mathematical proof relative to the explicitly cited external theorems. I found no gap after checking the induction class, all order-of-choice issues, degeneracies, rank restriction, factor replacement, base case, and final cubic application. This is an agent's independent written review, not external human acceptance, formal proof verification, or a novelty assessment.

## 1. The external bound gives a bounded NUMBER of dense directions

The imported asymptotic bound is strictly below beta=39/64, so a finite D exists for which every C4-free Q_d graph with d>=D has density at most beta. No explicit D is needed for the stated existence theorem. The manuscript correctly avoids asserting this bound in small dimensions.

If s>=D directions each have p_i>=79/128, averaging over outside assignments to their coordinate set gives an s-face of density at least79/128>39/64. This is a contradiction regardless of any polynomial structure. Thus the finite directional bound D-1 is valid even when all other directions are arbitrary. It requires no rank hypothesis to survive the new restriction.

The ordinary global extremal densities are nonincreasing by averaging over ALL coordinate faces of a fixed dimension, not one arbitrary direction subset. The manuscript explicitly invokes uniform coordinate-face averaging, which suffices.

## 2. The induction statement is sufficiently strong and closed

The class is

    q_i=G_i(C_i)+sum_a H_ia(C_i)Q_ia,

with r bounded linear controls, arbitrary Boolean G_i, affine H_ia and k quadratics. A presentation is needed only for the high directions being counted. This quantifier is essential and is used correctly at the irregular-direction step.

Projecting every factor to x_i=0 preserves this presentation and its counts because the full q_i is own-coordinate invariant. Controls remain linear, Q factors remain quadratic, and coefficients are affine functions of the projected controls. This gives the annihilation C_i(e_i)=0 required by the Ramsey step. Zero and repeated factors/controls are allowed.

After Ramsey selection and an outside assignment, the controls are exactly c_i+bP_i+aS_i. Replacing them by the two actual forms P_i,S_i keeps G arbitrary and H affine. The quadratic factors are those on the CURRENT M-cube. This is an exact representation, not a degree approximation or an assumed independent factorization.

## 3. Averaging, thresholds, and the quarter-grid

Starting with original biases at least epsilon, the selected directional mean is at least epsilon. Averaging coordinate fibres therefore gives one current M-cube with mean bias at least epsilon. The proof does not assert that every direction or every fibre retains the original bias.

For numbers mu_i in[-1,1] with mean at least epsilon, at least epsilon*M/(2-epsilon) are at least epsilon/2. Bounding low biases by epsilon/2 and high ones by1 proves the displayed count. Negative biases do not affect its validity.

Rank classification occurs only AFTER the large-codimension outside assignment. On the resulting cube, conditioning P_i,S_i has codimension at most two and reduces the polar rank of any fixed quadratic combination by at most four. The proof never transfers an old high rank through the arbitrary outside restriction.

On a control branch the coefficient vector h is fixed. If h is nonzero, the regularity hypothesis includes that exact global combination of Q factors, so its conditional quadratic bias is bounded by tau. If h is zero, the whole phase on the branch is the constant G_i of those control values. No arbitrary quadratic offset is missing: it is represented as a Q factor with coefficient1 when present.

Every nonempty P/S branch has probability1,1/2 or1/4 according to the actual rank of those two forms. The constant-branch contributions therefore sum to a multiple of1/4. The other contributions have total absolute value at most tau. This proves the quarter-grid statement even at endpoints, with zero controls, or with dependencies. Joint independence of the quadratic factors is not used: only the Gauss bound on each possible nonzero combination is used separately.

The stated

    R=4+2ceil(log_2(max(64,4/epsilon)))

is an even integer, and tau=2^{2-R/2} is at most both1/64 and epsilon/4. If mu_i>=epsilon/2, its constructed grid value is at least epsilon/4>0, hence at least1/4. Thus mu_i>=15/64 and p_i>=79/128, exactly as written. Section1 then bounds the number of regular high directions by D-1.

## 4. The low-rank replacement genuinely lowers k

An irregular direction has a nonzero combination F of polar rank s<R. In characteristic two, a quadratic of polar rank s depends on at most s+1 affine parity forms: its s-dimensional nondegenerate part plus at most one linear form on the radical. Hence at most R forms suffice under the strict rank inequality. This includes balanced linear terms and constant/zero F. The forms can be chosen on the M-1 coordinates excluding i since F ignores i.

Choose p with lambda_p=1 and solve Q_p=F+sum_{a!=p}lambda_aQ_a. The remaining coefficients become H_a+lambda_aH_p and are still affine in the existing two controls. H_p times the truth table for F is absorbed into G, which is permitted to be arbitrary. The resulting presentation has k-1 quadratics and at most R+2 controls in the SAME current cube, computing the SAME original phase and preserving its bias exactly.

No bound on the algebraic degree of the new truth table is needed. Requiring that truth table to remain affine or cubic would be an error, but the stated induction class imposes no such requirement. No simultaneous alignment of the new control spaces is needed because the induction property is uniform over their choices.

## 5. The base and recursion are noncircular

For k=0 all directions are regular, and the grid statement is exact. The same current-cube bias count and the universal D-1 bound therefore prove the base. No earlier sunflower theorem or conditional-independence statement is necessary.

For k>=1, R depends only on epsilon. U=T(k-1,R+2,epsilon/2) is finite by the induction hypothesis for every control count and threshold at the smaller k. Choose M strictly greater than(2-epsilon)(D-1+U)/epsilon, as the floor-plus-one formula does, and only then choose the initial finite Ramsey threshold using2^{2r} colors.

The resulting current cube has more than D-1+U directions above epsilon/2. At most D-1 are regular. Every other such direction has the smaller presentation, so the induction hypothesis bounds their number by U, a contradiction. It applies directly because other directions are allowed to be arbitrary. There is no new restriction at this step and no assumption that low ranks survive into another cube.

Each recursion decreases k. Halving epsilon finitely many times may make constants enormous but does not introduce dependence on the original ambient dimension. The displayed Ramsey bound minus one is consistent with the strict count contradiction, including epsilon=1 and r=0.

## 6. Application to all cubic-or-lower phases

Haramaty--Shpilka's biased-cubic structure supplies, at fixed epsilon, boundedly many linear-times-quadratic terms and a function of boundedly many linear forms. Combining those forms into C gives the required presentation with affine H coefficients. If an affine conversion leaves an explicit quadratic offset, it can be included as an extra quadratic factor with coefficient1. Lower-degree phases are also included by that convention. All counts can be padded to fixed bounds depending only on epsilon.

Therefore T bounds the number of positive epsilon-biased cubic directions, uniformly in n. The stated density estimate follows by bounding all other p_i by1/2+epsilon/2 and exceptions by1. Fix epsilon, let n grow, then let epsilon decrease to zero. This proves asymptotic upper density1/2 for all cubic phases relative to the cited inputs. The canonical prefix-linear graph is in the class and approaches1/2, so the limiting extremal density is exactly1/2. The ordered two-gate class has a direct presentation with three quadratic factors and two controls and is covered too.

This conclusion concerns bounded-degree edge phases. It does not give a presentation with uniformly bounded k,r for arbitrary Boolean phases, so it does not settle unrestricted Erdos86. The manuscript's scope statement is correct.

## 7. Independent exact algebra checks

`check_bootstrap_algebra.py` uses a different exact calculation from a full truth-table scan in large dimension. It sums interacting quadratic variable pairs symbolically, with rational normalized biases. Its engine agrees with630 brute-force quadratic examples in dimensions0 through6.

The main check uses nine random quadratic families in24 variables, each with three factors and EVERY nonzero combination of rank at least20. It calculates192 conditional quadratic restrictions by exact algebra, including first/last coordinates, and checks2259 coefficient/truth-table choices against the quarter-grid error1/128. All288 positive cases satisfy the amplification inequality. Three examples genuinely have grid value1/4, so the test exercises that denominator. No2^24-point cube is enumerated.

Separately,40 low-rank factor replacements satisfy10240 exact phase equalities, including arbitrary control truth tables and affine coefficients. The observed run is PASS in0.267seconds with one CPU and BelowNormal priority. The frozen output records its source hash. These tests validate the delicate algebraic transformations; the all-dimension result rests on the written induction, not on finite extrapolation.
