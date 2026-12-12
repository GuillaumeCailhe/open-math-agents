# Independent review of the local-control alignment note

Reviewed `../alignment/PROOF.md` algebraically, without editing the author file or running a new computation. No gap found in the stated coloring criterion, obstruction, fixed-threshold limitation, or appendix. This is an independent proof review, not formal verification or a novelty assessment.

## Characteristic two and the radical argument

The four-linear formula (5) is correct over F2. It is the sum of the three pairings of omega, not an exterior square obtained by dividing by two. On four distinct coordinate basis vectors, exactly one pairing is nonzero precisely when the four coordinates form two matched pairs. This matches the fourth derivative of R. If two arguments coincide, the pairing containing omega(a,a) vanishes and the remaining two equal terms cancel in F2. Multilinearity extends the basis verification to arbitrary vectors.

Contracting this four-linear form with the coordinate vector e_i gives exactly the cubic top derivative in (6). Translation to an affine U-fibre changes lower-degree terms but not this derivative. The affine prefix and constant c_i contribute nothing to it.

The implication C_t => codim(rad T_i)<=t is valid even when the truth table G has no degree bound. If b annihilates the linear parts of its at most t affine forms, then D_b G(M_1,...,M_t)=0. Thus D_b q=D_b Q has degree at most one; applying two more differences shows T_i(b,v,w)=0 for all v,w. This annihilator has codimension at most t and lies in the radical, as required. In particular t=0 forces T_i identically zero.

For the rank estimate, with lambda_i nonzero and r>=4, a radical vector a with lambda_i(a)=1 would express A as lambda_i tensor A(a,.) plus its transpose. Its rank would be at most two, a contradiction. Therefore lambda_i(a)=0 and A(a,.) must be a multiple of lambda_i. The preimage of its one-dimensional span has dimension at most d-r+1, whether or not lambda_i lies in the image of A#. Hence codim(rad T_i)>=r-1. Alternating ranks remain even in characteristic two, so the case r<4 really gives r<=2. The displayed uniform rank bound and the floor in (4) follow.

For t=0 the stronger argument is sound. Vanishing for every coordinate contraction implies T_R(a,b,c,d')=0 for all ambient d'. If omega(a,b)=1, nondegeneracy of the ambient omega then forces c=omega(a,c)b+omega(b,c)a for every c in V. Thus dim V<=2. Otherwise V is isotropic and dim V<=B. Since B>=2, both cases yield dim U>=B. No step invokes a characteristic-zero symplectic identity.

## Coloring and accounting

The retracted local controls annihilate their own direction. A proper interaction color class makes every relevant local control also annihilate all other free directions of that class. Restriction to an ordinary coordinate subcube therefore places every exponent in C_t, while retaining the original graph edges and C4-freeness. Averaging the finite bound is legitimate without any independence assumption about quadratic evaluations.

The bounded-support sufficient condition correctly controls the degeneracy of D: every induced vertex set has at most D_n times its size directed support arcs, hence undirected average degree at most 2D_n. Coloring with at most 2D_n+1 colors follows. This hypothesis bounds coordinate supports rather than merely dimensions of the control spaces.

The appendix uses the actual number K_a of evaluation functionals within each block correctly. Retraction for one realized functional makes its kernel annihilate every coordinate direction in that class. No outside-block direction must obey the same representation. For a color class, summing its local control spaces gives a common space whose forms all annihilate the class, so K_a=1 as stated. For the whole directional family, K>=dim U follows because the distinct columns of a matrix for U must span a column space of rank dim U.

## Example, biases, and limits

The derivatives (2), perfect-matching interaction graph, and all-odd square curvatures are correct. Direction constants preserve curvature. Conditioning on the partner bit gives the stated biases: each preceding paired quadratic with the prefix modulation has Gauss mean -1/2, and each subsequent unmodulated pair has mean +1/2. The exceptional first two directions sum to bias one; all remaining absolute biases equal 2^-B. This yields the stated exact density after choosing c_i.

Consequently every bias is strictly positive, but only two are bounded below uniformly in B. The example cannot refute alignment restricted to a fixed positive bias threshold. The note states that limitation explicitly. The lower bound on common control dimension also permits arbitrary fixed residual C_t representations and is not confined to the displayed partner controls.

All asymptotic uses keep residual t and m fixed first, then let n grow, and finally let m grow. Neither the coloring condition nor a partition with sum K_a=o(n) is extracted for general cubic families. The note therefore remains a restricted theorem plus an obstruction to automatic alignment, and does not claim the unrestricted half-density conclusion.
