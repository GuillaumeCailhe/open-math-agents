# Exact degree and non-hyperquadraticity of the Shallit parity series

12 December 2026. Research note, not peer-reviewed, with no priority claim. This proves an obstruction to a proposed continued-fraction route; it does **not** prove or disprove nonvanishing of the integer Hankel determinants.

The indicator identities and polynomial below were derived in the companion structural investigation by the collaborating `rna_bound` branch. This audit supplies the irreducibility and cross-ratio arguments; `rna_bound` independently reviewed the latter. The indicator derivation is repeated here to make the argument self-contained. No literature search establishing novelty was performed.

## The algebraic equation

Work over K=F2(z), and put w=1+z. Let a be the morphic word 1→12, 2→23, 3→14, 4→32, and G(z)=sum_(j≥0)(a_j mod2)z^j. If F_i is the generating series of positions occupied by letter i, direct even/odd decimation gives

    F1=F1²+F3²,       F2=F2²+z(F1²+F4²),
    F3=F4²+z F2²,     F4=z F3²,
    F1+F2+F3+F4=1/w.

Here squaring the series replaces z by z². As G=F1+F3, these identities imply

    F1=G²,  F3=G+G²,  F4=z(G²+G⁴),
    F2=1/w+G+z(G²+G⁴).

Substitute these formulas in the F3 identity and multiply by w². This proves, for all coefficients,

    P(G)=0,
    P(X)=z²w³(X⁸+X⁴)+w³X²+w²X+z.               (1)

No finite coefficient fit is used in this derivation.

## Irreducibility over F2(z)

Use the discrete valuation v at z=1, so v(w)=1 and v(z)=0. The nonzero coefficients of P at degrees 0,1,2,4,8 have valuations 0,2,3,3,3 respectively. Let alpha be any root in an algebraic closure of F2((w)), and put s=v(alpha). Its five term valuations are

    0, 2+s, 3+2s, 3+4s, 3+8s.

If s>−3/8, the constant term has strictly smallest valuation: for negative s in this interval the other four are positive, and the same is clear when s≥0. If s<−3/8, the degree8 term has strictly smallest valuation. Indeed it is below the constant term, below the degree2 and degree4 terms since s<0, and below the degree1 term because (2+s)−(3+8s)=−1−7s>0. A sum with a unique term of smallest valuation cannot be zero. Hence every root has valuation exactly −3/8. This is equivalently the single Newton-polygon segment from (0,0) to (8,3).

Any monic degree-k factor in K[X] has nonzero constant term equal to a product of k roots, whose valuation is −3k/8. That valuation must be an integer because the constant term is in K. Therefore 8 divides k, excluding every proper factor degree1,...,7. Thus P is irreducible of degree8 over K, and G has exact algebraic degree8. Its derivative with respect to X is w²≠0, so the extension is separable.

## No Möbius–Frobenius relation, at any exponent

Claim: for no r≥1 do rational functions a,b,c,d in K with cG+d≠0 satisfy

    G^(2^r)=(aG+b)/(cG+d).                         (2)

This includes arbitrary degrees of the four rational functions, not just a bounded coefficient search.

Normalize (1) to the monic polynomial

    P0(X)=L(X)+1/(z w³),
    L(X)=X⁸+X⁴+z^(-2)X²+[z²w]^(-1)X.

The polynomial L is F2-linearized and separable. Its eight roots form a three-dimensional F2 vector space V. The eight conjugates of G are exactly G+V.

Suppose (2) holds with q=2^r. The associated fractional-linear map M(X)=(aX+b)/(cX+d) must be nonconstant. Otherwise G^q belongs to K, making G purely inseparable over K, contrary to its nontrivial separable degree8. Thus ad−bc≠0. No denominator c alpha+d can vanish at a conjugate alpha, since that would put alpha in K. Applying the K-embeddings gives alpha^q=M(alpha) for every conjugate.

For any four distinct conjugates alpha_i, Frobenius raises their cross-ratio to the q-th power while M preserves it. Therefore that cross-ratio satisfies t^q=t, and lies in the finite constant field F_q. For distinct nonzero u,v in V choose the conjugates

    G, G+u, G+v, G+u+v.

Their cross-ratio, in the convention (x1−x3)(x2−x4)/((x1−x4)(x2−x3)), is

    (v/(u+v))².

It follows that v/(u+v), and hence u/v, belongs to F_q (squaring is an automorphism of F_q). Fix nonzero lambda in V. Thus V=lambda W for some additive eight-element subset W of F_q.

The monic polynomial of W has coefficients in F_q. Scaling its roots by lambda shows that the X4 coefficient of L equals lambda⁴ times a constant c4, while the X2 coefficient equals lambda⁶ times a constant c2. But the X4 coefficient of L is 1, so c4 is nonzero and lambda⁴ is a nonzero constant. Hence lambda itself is algebraic over F2, so is constant. It follows that the X2 coefficient of L must be constant, contradicting z^(-2). This proves the claim for every r≥1.

## Consequences for the auxiliary series

The collaborating branch established

    eta=w(G+zG²+zG⁴),
    eta²=wG+z/w,
    eta=w/(w+z S²).

Conditional on those displayed identities (the first two follow from the indicator equations), eta and S are also non-hyperquadratic in the same Möbius sense. Indeed hyperquadraticity is preserved by squaring and by any invertible fractional-linear transformation over K: under q-th powers the transformation's coefficients are simply replaced by their q-th powers, still in K. Hyperquadratic eta would make eta² hyperquadratic, hence G=(eta²+z/w)/w hyperquadratic. Hyperquadratic S would likewise make S², and then eta=w/(w+zS²), hyperquadratic. Both contradict the theorem above.

This rules out a simple Möbius/Frobenius cycle for these parity series. It leaves open richer matrix recurrences, integer Mahler systems, higher-adic auxiliary sequences and all questions about their actual integer Hankel determinants.
