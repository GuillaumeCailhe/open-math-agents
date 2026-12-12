# What a direct annihilator propagation must retain

Write X,Y,Z,W for the four indicator **sequences**, and T for their ordinary forward shift. The integer decimation identities include

    a(2j)=a(j)-2Z(j)-W(j),
    a(2j+1)=a(j)+1-3W(j).                         (1)

For a polynomial Q(T)=sum_r q_r T^r with Q(1)=0, (1) gives, at every j,

    (Q(T²)a)(2j)   =(Q(T)a)(j)-2(Q(T)Z)(j)-(Q(T)W)(j),
    (Q(T²)a)(2j+1) =(Q(T)a)(j)-3(Q(T)W)(j).        (2)

Consequently, over Q, if Qa vanishes on a block, lifting the **same** Q to both parity branches vanishes on that block if and only if QZ and QW also vanish there. Since a=1+Y+2Z+3W, this then forces QY=0, and X=1-Y-Z-W forces QX=0. Conversely, annihilation of all four indicator channels is preserved by either letter substitution and all subsequent decimations.

This is not a theorem that scalar annihilators cannot be transformed in some more elaborate way. It precisely identifies the extra information lost by the simplest Q(T)→Q(T²) argument.

## Exact small counterchecks

The legal triple a(4),a(5),a(6)=(2,3,1) is annihilated at that position by Q=2-T-T², which has Q(1)=0. But

    (Q(T²)a)(8)=2a(8)-a(10)-a(12)=2,

so even the twofold zero-length amplification fails without the extra channels.

For the square2323 at positions2..5, Q=T²-1 annihilates two positions, L=d=2. Its doubled polynomial T⁴-1 annihilates exactly positions4..7, four positions, and fails at position8. Thus the paperfolding auxiliary's extra boundary zero (2L+1 rather than2L) cannot be imported to a, even for this polynomial divisible by T²-1. These examples do not create a zero integer Hankel: the original question needs L>=d+1.

## Four channels are really generated, in any characteristic

For a letter function f, let δ_b f be its decimated output map. The smallest linear output space containing a and the constant function and closed under δ0,δ1 is all four-dimensional letter-function space over **every** field.

If the characteristic is neither2 nor3, use

    δ1a-a-1=-3W,    δ0a-a=-2Z-W,

then recover Y from a=1+Y+2Z+3W and X by normalization. In characteristic2, the first identity still produces W, then δ1W=Z, then Y. In characteristic3, δ0a-a=Z-W, and applying δ0 to this difference gives W because δ0Z=W and δ0W=0; again recover Z,Y,X.

Hence an argument based on a linear output space cannot simply discard two indicators by working modulo a clever prime. This does not exclude nonlinear, bordered, or matrix certificates.

## Required Diophantine input

A singular Hankel of order n produces a nonzero Q of degree d<=n-1 for which Qa has n consecutive zeros at the relevant shift. For a fixed shift k, this corresponds to an unusually accurate rational approximation to the shifted series A_k(z)=(A(z)-prefix_k(z))/z^k. A propagation argument that doubles both the shift and the degree must account for the growing shift in its height and valuation estimates. The ordinary real irrationality exponent of A(1/b), or an unproved ordinary formal exponent2, is not a uniform bound on all shifted defects.

A sufficient usable input would be a proved uniform bound on L-d for the appropriate shifted auxiliary sequences, together with a propagation of a positive defect that grows past it. Such a bound has not been proved for this candidate here. The primary paper gets its bound from a special paperfolding theorem; the present integer Mahler relation by itself does not supply it.
