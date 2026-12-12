# One cubic gate plus an arbitrary quadratic offset

This note does not prove the half-density theorem for exponents q=LQ+A with an arbitrary quadratic A. It proves the bounded-offset normal form at a fixed positive bias and gives an exact obstruction to carrying over the pure-gate bad-edge matching step unchanged. This obstruction is a single-function example, not a C4-free graph counterexample to the desired extension.

## 1. Fixed-bias normal form, with the sign retained

Suppose q is an edge exponent, invariant under its own coordinate flip e_i, with q=LQ+A, where L is affine linear and Q,A are quadratic. Assume

    E(-1)^q >= epsilon > 0.

One can first make all three factors independent of x_i: substitute x_i=0 in their displayed polynomials. Their product still equals q by edge invariance. If the substituted gate is constant, q is quadratic, and the usual nonzero-bias quadratic lemma gives parity dimension at most 2log_2(1/epsilon). Otherwise L is nonconstant and L(e_i)=0 for its linear part.

Write delta_b for the sign mean on the affine branch L=b. Both branches have probability one half, and (delta_0+delta_1)/2>=epsilon. At least one branch has **positive** sign mean at least epsilon. Complement L if necessary so that this is branch zero; the representation remains one gate plus a quadratic offset.

On L=0 the polynomial is quadratic. Its nonzero mean gives bilinear rank, and canonical parity dimension, at most

    r = floor(2log_2(1/epsilon)).

Choose a vector g with the linear part of L taking value one on g. The affine retraction R(x)=x+L(x)g maps onto L=0, fixes that branch, and commutes with the i-coordinate flip. Pulling back the branch polynomial gives a quadratic A_low which depends on at most r affine parity forms, is still i-edge-invariant, and has full-space positive sign mean delta_0>=epsilon. The residual q+A_low vanishes on L=0. In coordinates (z,y) with z=L(x), its unique multilinear polynomial is z Q'(y), with Q' quadratic. Therefore

    q = A_low + L Q',                                      (1)
    dim(parity span of (-1)^A_low) <= r,
    E(-1)^A_low >= epsilon.

All statements are exact, including positive rather than absolute bias of the selected branch. The low-rank offset is independent of the gate coordinate in these affine coordinates. The retraction proof does not assert preservation of the original cube edges under a general coordinate change; that change is used only to establish a polynomial identity.

This is a useful reduction but leaves a bounded-dimensional offset **per direction**, not one common offset space. The common-control and interaction-coloring hypotheses cannot simply be inserted at this point.

## 2. Why a pure-gate matching step does not transfer verbatim

For a pure gate, the entire branch L=0 is retained. Here that branch can have retained density only (1+epsilon)/2. Its missing edges can block the square that a pure-gate proof would force.

The following eight-state example makes this issue exact. Use independent parities z,u,v and put

    A_low = uv,
    q = uv + z(1+u)(1+v).

This is one linear gate times a quadratic, plus a rank-two quadratic offset. On z=0 the sign mean is 1/2. On z=1 one has q=1+u+v and sign mean zero. Hence its full-space sign mean is 1/4, a fixed positive bias. It satisfies the normal form (1) for epsilon<=1/4.

Consider the two possible cross-direction shifts

    F:(z,u,v)->(z+1,u+1,v),
    B:(z,u,v)->(z+1,u,v+1).

Both flip the gate, as in a homogeneous 11 cross-gate case. For the retained indicator f=1-q, the exact table is:

| z | u | v | f | f(x)f(Fx) | f(x)f(Bx) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 1 | 1 | 1 |
| 0 | 0 | 1 | 1 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 | 0 |

Every retained bad-branch state z=1 has one of its two candidate good-branch mates missing. No retained bad-branch state has both mates retained, despite the positive good-branch bias and a bounded-rank offset. These two shifts can be realized by ordinary coordinate flips of different ambient coordinates, with z,u,v taken as suitable affine parities and an additional unused own edge coordinate.

Thus a deduction that all retained bad-branch directions participate in the same matching obstruction as pure gates is false from the individual bias/rank data alone. A complete graph argument may still exploit the resulting two types, triangular ordering, or other pairs of faces. This table does not exclude that possibility and does not claim to extend to an arbitrarily large C4-free directional family.

## 3. Exact remaining obligation

To remove the quadratic-offset restriction, one must control the offset-missing-edge blockers simultaneously across the selected directions. A bounded parity span and a positive good-branch bias do not make every good-branch edge retained; regular sunflower cores can also move under cross flips, as shown in the main note. No common alignment is proved by (1), and no full C4-free counterexample is furnished by the eight-state table.

The normal form is proved. The arbitrary-quadratic-offset half-density extension remains unresolved here. No additional search or publication was performed.
