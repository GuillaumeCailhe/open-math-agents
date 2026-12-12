# Shallit9: proof investigation

The target is the fixed point a=12232314... of 1→12, 2→23, 3→14, 4→32, starting in 1. The question is whether every integer determinant D(k,n)=det(a[k+i+j]) is nonzero, for every shift k>=0 and order n>=1. No solution or counterexample is claimed here. This work is separate from the finite-coverage computation in `../`.

The primary current source is [Cora and Jeffrey Shallit, arXiv:2612.10148v2, §4](https://arxiv.org/html/2612.10148v2#S4), dated 10 December 2026. Its proved eight-letter construction and seven-letter postscript do not prove this four-letter candidate. The historical £50 offer is documented in the other branch's target.json; availability/payment are not reconfirmed here.

## An exact algebraic description of the parity sequence

Over F2, put Fi(z)=sum_{j>=0} 1[a_j=i] z^j. Decimating the substitution gives, with squaring justified by Frobenius in F2[[z]],

    F1 = F1² + F3²,
    F2 = F2² + z(F1² + F4²),
    F3 = F4² + z F2²,
    F4 = z F3²,
    F1+F2+F3+F4 = L = 1/(1+z).

Let G=F1+F3=sum(a_j mod2)z^j. Then

    F1=G²,
    F3=G+G²,
    F4=z(G²+G⁴),
    F2=L+G+z(G²+G⁴).

Substitution in the F3 equation gives

    z²(1+z)(G⁸+G⁴)+(1+z)G²+G+zL²=0,

or, clearing the unit denominator,

    z²(1+z)³(G⁸+G⁴)+(1+z)³G²+(1+z)²G+z=0.       (A)

This is an all-coefficient proof of (A), independent of any determinant scans. Its formal-series solution with G(0)=1 is unique: the difference of two such solutions has zero constant term; its lowest nonzero term cannot cancel the linear term (1+z)²Δ against terms containing Δ² or higher Frobenius powers. `algebraic_parity.py` additionally checks 4096 coefficients by bit-polynomial arithmetic as a regression check.

Equation (A) supplies a concrete input for an algebraic continued-fraction approach. It is not claimed minimal or irreducible, and algebraicity modulo2 does not itself prove integer Hankel nonvanishing. Indeed many determinants are zero modulo2.

There is also a useful square transform and differential equation. Put

    η(z)=1+(1+z)F2(z).

Using F2=F2²+z(F1+F4)², G=F1+F3, and F1+F2+F3+F4=L gives

    η²=(1+z)G+z/(1+z).                              (B)

One way to check this directly is to replace F2² by F2+z(F1+F4)² and then use F1=G² and F3=G+G²; all operations are in F2[[z]]. Alternatively its coefficient at index2n is the even decimation of (1+z)G, plus1 for n>=1, and odd coefficients vanish. Differentiating η and using F2'=(F1+F4)² yields

    η'=F2+(1+z)(F1+F4)²
       = [F2+(1+z)F2²]/z
       = (η²+η)/(z(1+z)).

Thus η satisfies the exact Riccati equation

    z(1+z)η'=η²+η.                                 (C)

The quotient is formal: its numerator is divisible by z. These identities suggest transporting continued fractions through the square/homographic transformations while carrying differential constraints. They do not yet provide a characteristic-zero or higher2-adic lift, nor an all-shifts determinant proof. The regression script checks (B) and(C) as well.

`continued_fraction.py` uses exact polynomial Euclidean division on a rational truncation of θ=t^(-1)G(t^(-1)). Keeping only convergents of cumulative denominator degree at most8192 from16384 input coefficients gives2739 partial quotients. Their record degrees are1,2,3,11,15,23,27,31,39. This is a finite exact diagnostic, not a claimed infinite pattern. In particular, assuming all quotient degrees<=3 would already be false.

## Why a small scalar valuation recursion is insufficient

`adic_wall.py` generates exact integer determinants through order256 from the prefix2048, retaining valuation v2 and the odd unit modulo8. The condensation divisions are checked exact, and all visited integer determinants are nonzero. The experiment is structural, not an extension of the counterexample scanner.

For each of these two functions, consider kernel restrictions

    f(2^e n+s, 2^e k+r), 0<=r,s<2^e,

with the first argument an order and the second a shift. On the finite test rectangle n=1..7,k=1..15, all85 restrictions of depths e=0..3 are linearly independent modulo the prime1000003. Thus they are also independent over Q. All1365 restrictions of depths0..5 are pairwise distinct. The same conclusions hold in number-wall center coordinates: with base center k+n, the sampled shift is 2^e k+r-s+1.

`verify_structural.py` recomputes the requisite integer data from prefix1024 and proves these facts with exact modular Gaussian elimination, without NumPy, network, cached tables, or solver. If the all-orders determinant functions are everywhere defined, their Q-linear kernel spans therefore have dimension at least85. The unit-mod8 kernel has at least1365 distinct functions. This only rules out proposed closures below those sizes; it proves neither nonregularity nor nonautomaticity, and does not rule out larger certificates or richer bordered states.

## Failure of a direct corank-one lift

The new eight-letter proof in §3 of the primary source uses a specially designed auxiliary sequence: its bad determinants are signed squares, have corank one modulo a selected prime, and neighbouring orders are units. These properties must be established for a new auxiliary sequence rather than assumed for a.

For the original sequence itself, exact witnesses are

| k | n | v2(D(k,n)) | rank over F2 | corank |
|---|---|---|---|---|
|128|128|63|119|9|
|256|256|128|237|19|

There are also ten consecutive orders100..109 at shift417 with D divisible by3, and six consecutive orders166..171 at shift639 with D divisible by7. All are nonzero integers. Therefore the primary paper's paperfolding property “no four consecutive vanishing orders” cannot simply be transferred to this sequence at either prime3 or7. These finite counterchecks do not prove unbounded defect or exclude a different useful auxiliary sequence.

## Sources for the next approach

[Guo-Niu Han, arXiv:1406.1586](https://arxiv.org/abs/1406.1586) develops comparisons with congruent sequences whose Hankels have evaluable continued fractions. [Han and Lihong Yang, arXiv:2611.21968, §1.2 and Theorem1.3](https://arxiv.org/html/2611.21968v1#S1.SS2) explain that an H-fraction encodes all nonzero unshifted Hankels, with its degree gaps encoding the zeros; their new formulas also handle one and two shifts. An all-shifts proof still requires a uniform description of shifted series, not merely a finite continued-fraction computation for shift0.

One search hit attributed an automatic-Hankel theorem to arXiv2611.00032 on a third-party website. The actual arXiv record is a computer-vision paper, so that citation was rejected. No result from that hit is used.

Current bottleneck: identify a structured auxiliary or H-fraction relation that controls arbitrary shifts and high coranks. Neither the79 word-kernel outputs nor the small scalar valuation kernel closes the needed determinant identities. No external message or publication was made.

## Integer Mahler reduction, without a congruence

For this section work over Z[[z]], and let X,Y,Z,W be the generating series of the four letter indicators, respectively. Write U_j=U(z^j) and L_j=1/(1-z^j). Direct decimation gives

    X=X_2+Z_2,  Y=Y_2+z(X_2+W_2),
    Z=W_2+zY_2, W=zZ_2, X+Y+Z+W=L_1.

Eliminating X first gives

    W=(1-z)Y_2+zL_2-Y,
    Z=(1-z²)Y_4-(1-z)Y_2+z²L_4.

Since W=zZ_2, equating the two expressions for W yields the scalar inhomogeneous order-three Mahler equation

    Y(z)-(1-z)Y(z²)-z(1-z²)Y(z⁴)+z(1-z⁴)Y(z⁸)
      = zL_2-z⁵L_8 = (z+z³+z⁷)/(1-z⁸).          (D)

Finally the original integer series A=X+2Y+3Z+4W=L_1+Y+2Z+3W is

    A(z)=(1+4z+3z²+4z³)/(1-z⁴)
         -2Y(z)+(1-z)Y(z²)+2(1-z²)Y(z⁴).        (E)

All these are characteristic-zero identities; no Frobenius rule is used. `integer_mahler.py` also checks8192 coefficients independently. A useful elementary skeleton property is Y(4n)=Y(n), directly from the output map δ0²=(1,2,1,1). The reduction replaces four indicator series by one scalar Mahler equation, but it does not identify the determinants of A with scalar determinants of Y. Block elimination still needs valid coupled/bordered minors.

The Riccati square-root experiment additionally rejects a simple local recoding closure: the square series S defined by S²=(1+z)(1/η+1)/z is not a function of (n mod8,a_n,...,a_{n+11}); explicit conflicting occurrences appear by n=32. This is only a finite counterexample to those particular recoding models, not to a general algebraic or automatic description.

The independent `../audit/NONHYPERQUADRATIC.md` proves that(A) is irreducible of degree8 and excludes every direct Möbius/Frobenius relation G^(2^r)=M(z,G), r>=1, including for the square-transform auxiliariesη/S. That is a genuine obstruction to the proposed scalar continued-fraction cycle, not an obstruction to integer Hankel nonvanishing. It is credited to the collaborating audit and has been mathematically reviewed here.

`sparse-hankels.md` records actual square/product and rank-one-border identities for W Hankels. `propagation.md` identifies precisely what a same-polynomial annihilator lift loses, and why every linear decimation closure needs all four indicator channels in any characteristic.

A stronger alphabet-parameter hypothesis was also counterchecked. Write B=1[a∈{2,4}], C=1[a∈{3,4}], and a_t=1+B+tC, so a_2=a. The legal factor(2,3,1,4,1), at shift8, has order-three determinant−(t+2)². Thus t=-2 is a zero despite v2(t)=1, disproving an invariance over all parameters congruent2 modulo4. At shift22, order4, the legal factor(3,2,1,2,2,3,1) has determinant−(t-8)(t²-t+1), giving a positive even-parameter zero at t=8. Neither is a counterexample to the original parameter2. The attempted stronger2-adic lifting family is therefore rejected rather than promoted to a proof.
