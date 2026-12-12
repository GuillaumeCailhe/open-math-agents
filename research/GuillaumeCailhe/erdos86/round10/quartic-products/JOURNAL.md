# Cycle10 quartic-products journal

## Baseline and goal

Cycle9 established half-density for all cubic edge phases through a rank-decreasing bias bootstrap. Biased quartic structure includes quadratic products, which are not automatically linear-control coefficients. This workshop focused on one arbitrary product UV plus a quadratic offset A, without assuming a quadratic gate is stable under cross-direction flips.

## Attempt1: normalize the quadratic offset directly

The exact identity for(-1)^{UV} has four Walsh coefficients of magnitude1/2. Positive bias at least epsilon of UV+A therefore forces some S=A+uU+vV to have absolute bias at least epsilon/2. Gauss gives bounded parity dimension for S. Completing the product removes its extra linear factor terms exactly. This supplies a bounded-control offset without conditioning on a quadratic gate, avoiding the translation-stability problem.

## Attempt2: regular product pairs and arbitrary coefficient closure

After Ramsey the offset depends on only prefix/suffix parity. If U,V and U+V have large polar rank in the current fibre, their conditional biases are small. The bent two-bit sign of a product has constant coefficient1/2 and three other coefficients of magnitude1/2, so each branch mean is near plus/minus1/2. Averaging four such values gives a quarter-grid because the sum of four signs is even. Degenerate control images give subgrids.

An irregular pair has one low-rank combination. The three possibilities reduce the product to F times one quadratic or(1+F) times one quadratic, using the Boolean identity U²=U. F is a bounded-control truth table, possibly nonaffine. Thus an explicit auxiliary lemma with ARBITRARY coefficient H(C) is required; imposing affine H would be an unjustified closure restriction. The auxiliary lemma follows by the same one-quadratic rank-grid argument, with a parity-only base. Finite constants are chosen in the order T0,T1,TP, independently of ambient dimension.

## Attempt3: two products expose the next limit

Two independent product phases each have mean1/2, so their sum has mean1/4. Multiplying by the sign of an independent two-bit product of mean1/2 yields exact bias1/8. Private linear bits make high-rank quadratic factors exactly independent, with every nonzero combination still of arbitrarily high polar rank. This refutes the same quarter-grid amplification for TWO products, but supplies no C4-free graph counterexample and no impossibility theorem for other methods.

## Sources and independent review

Primary Haramaty--Shpilka arxiv0908.2853 Theorem3 was re-read for the true biased-quartic scope: bounded sums of linear-times-cubic and quadratic-times-quadratic products. Our proof does not cover that entire decomposition. The external graph gap is Balogh--Hu--Lidicky--Liu arxiv1201.0209 Theorem1, already independently read in cycle9. The quadratic facts have an elementary radical/Walsh proof and agree with Carlet Section5.2.1.

Scout read the complete proof independently and returned PASS, recording raw proof SHA256 ef99916f54d1d832995930743614ae23f5362e2004d66d5185d55d06369cec22 in quartic-audit/REVIEW-quartic-products.md. The proof was not modified after that review. Root independently reviewed the conceptual closure and constants.

## Exact validation and final state

Verifier PASS in0.4903486seconds, CPU1 BelowNormal. It covers5296 quadratic triples,1747 positive normal forms,269 negative chosen offset biases,10784 completion identities,144 product-grid cases in24 variables,2304 coefficient cases including1152 nonaffine ones, and120 low-rank reductions with30720 pointwise identities. Two-product exact-bias obstructions at14,38,70,134 variables are computed symbolically, never by a2^n scan. Full output and source hashes are in checks.json.

Best=latest: the single quadratic-product theorem modulo arbitrary quadratics, explicit finite high-direction constants, and the two-product method obstruction. No all-quartic or unrestricted solution, no publication, and no modifications outside this assigned directory. A separate written counter-review of affine-cubic/PROOF.md passed and is stored here as REVIEW-affine-cubic.md; its checker was not rerun.
