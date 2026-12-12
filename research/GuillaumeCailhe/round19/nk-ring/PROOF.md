# Uniform K=1 NK: a small exact finite-ring corollary

Research note, not a new growth-constant precision record, cash claim or solution of the remaining main target. No originality priority asserted. No external submission made.

Let H be the CDF of the sum of two independent base fitness variables, with continuous distribution F, and let T have symmetric kernel H(x+y) on L²(F). For uniform F on [0,1], H(s)=s²/2−(s−1)_+² on [0,2]. Write λ for the largest eigenvalue, and P_N for the probability the all-zero genotype is a local peak on a cyclic N-locus K=1 landscape, N>=2.

## Ring identity and universal second moment

Condition on the N baseline table entries X_i=φ_i(0,0). Flipping locus i replaces two baseline contributions by two independent alternative entries. Alternatives for different flips are distinct table entries, even at N=2. Conditional local-maximum probability is therefore product_i H(X_(i−1)+X_i). Thus P_N=trace(T^N); the kernel integral is the trace of this trace-class power for N>=2. Symmetry of genotypes gives E[number of peaks]=2^N P_N.

The probability integral transform gives E H(X+Y)=1/2 and E H(X+Y)^2=1/3. Consequently <1,T1>=1/2, and ||T||_HS²=1/3. These facts hold for any continuous base F, not just Gaussian or uniform. Compact self-adjoint spectral theory yields a largest positive eigenvalue λ>=1/2. It is simple, and all remaining real eigenvalues ν_j satisfy

    sum_j ν_j² = 1/3−λ² = R < λ².

Indeed a second eigenvalue of magnitude >=λ would force HS norm squared >=2λ²>=1/2, contradicting 1/3. This uses order-positivity only where justified; T need not be positive semidefinite.

For N>=2, absolute convergence and the ℓN/ℓ2 inequality give

    |P_N/λ^N−1| <= sum_j |ν_j/λ|^N
                  <= (R/λ²)^(N/2) = θ^N,
    θ = sqrt(1/(3λ²)−1).

At N=2 equality holds, since the remainder is exactly the sum of squares. If at least two remaining eigenvalues are nonzero, then for every N>2 the second inequality is strict. Thus N=2 uniquely maximizes the Nth root of absolute relative error, with maximum θ. Rank-two kernels are an exception to uniqueness: one remaining mode can give equality for every N.

For the uniform operator the rank is infinite: direct integration gives T(y^j) a polynomial of degree j+3 with nonzero leading coefficient. Its images for j=0,1,... are linearly independent. Therefore the unique-maximizer statement applies.

## Exact rational certificate θ<1/7, requiring no previous high-precision submission

For each j>=0 direct splitting at y=1−x gives

    T(y^j)(x)=1/[2(j+3)]+x/(j+2)+x²/[2(j+1)]
      −sum_(r=0)^j 2(-1)^r binom(j,r)x^(r+3)/[(r+1)(r+2)(r+3)].

Take g=T(1+3x)=13/24+(3/2)x+(5/4)x²−(4/3)x³+x⁴/4. Rayleigh's principle and exact polynomial integration give

    λ >= L = <g,Tg>/<g,g> = 8696591/15212670,
    L²−49/150 = 31754368507/231425328528900 > 0.

Hence θ² <= 1/(3L²)−1 <1/49. For every cyclic size N>=2,

    |E[number of peaks]/(2λ)^N −1| < 7^(−N).

The independent small script `verify_ring_bound.py` computes the polynomial and exact quotient, verifies the strict squared bound, and checks 81 symmetric monomial moments. The spectral argument above is required; the script alone is not a finite enumeration of all ring sizes.

## Prior contributions and limits

The operator and cyclic NK setting are from Durrett–Limic, [Rigorous results for the NK model](https://sites.math.duke.edu/~rtd/reprints/paper127.pdf), Ann. Probab.31(2003),1713–1753. The [LeftToSolve target](https://lefttosolve.com/biology/p/nk-model-uniform-local-maxima-growth-constant) specifies certified λ intervals. PRs [22](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/22), [24](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/24), [178](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/178), [226](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/226) already treat uniform K=1; #226 explicitly notes the ring trace identity. [356](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/356) uses the HS norm 1/3 for Gaussian K=1 and an open-chain asymptotic argument. [276](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/276) treats Gaussian spectral corrections; [341](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/341) and [373](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/373) treat uniform K=2 finite-ring corrections. The underlying spectral tools are standard and these sources deserve credit.

The inspected warm-up README files do not state the uniform all-ring 1/7 bound or its exact N=2 maximizer. This limited check is not proof of novelty across all literature/code/discussions. This note does not improve their λ precision and does not satisfy the registered request for a new λ interval record. No primary cash offer was found. A reviewer should decide whether this supplementary finite-size lemma merits adding to a research note; no standalone automated-contract acceptance is claimed.
