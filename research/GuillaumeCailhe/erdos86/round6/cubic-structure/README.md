# Common-control extension for C4-free cube graphs

A new restricted-class theorem extends the round5 bounded-parity perturbation result. Let C_t consist of exponents Q+G(L_1,...,L_t), where Q is quadratic, the L are affine linear forms, G is arbitrary, and t is fixed. Suppose a COMMON space U_n of s_n linear parities makes every directional edge exponent belong to C_t on every U_n fibre. If

    2^{s_n}=o(n),

then every such C4-free graph sequence has asymptotic edge density at most1/2. Functions, parity spaces and fibre representations may depend on n. The common space is an explicit additional hypothesis; the individual biased-cubic structure theorems do not supply it.

The finite bound is

    p <= 1/2+1/(2m)+2^{s_n}(F(r_t(m),m)-1)/(2n),
    r_t(m)=2t+ceil(log_2(m^2)),
    F(0,m)=m,
    F(r,m)=(m-1)+(2^{r(m-1)}-1)F(r-1,m).

The proof fixes m before n tends to infinity. Full derivation is in [PROOF.md](PROOF.md).

The key lemma makes the conditioning compatible with edge flips. For direction i, remove from U_n the forms with nonzero i coefficient, obtaining U_i=ker(a->a_i). If an exponent invariant under the i flip belongs to C_t on full-U_n fibres, it already belongs to C_t on U_i fibres. An explicit affine retraction onto one full fibre proves this. Directions split into at most2^{s_n} classes with the same evaluation functional on U_n. Their U_i cores are stable on their coordinate subcubes, where the previous theorem applies directly. No independence of quadratic evaluations is asserted.

This includes mixed exponents

    Q_i + sum_a L_a Q_{i,a} + G_i(M_{i,1},...,M_{i,t}) + A_i(U_n),

with arbitrary quadratic ranks, common L_a, and individual M_{i,b}. It contains the whole earlier class by taking U_n=0. It is strictly larger: z sum_a u_a v_a requires an increasing number of individual parity controls after subtracting any quadratic, but just one common control z makes its fibres quadratic. A sparse C4-free graph family in the proof distinguishes these function classes; it is not a dense candidate.

All cubic phases remain unresolved here. Haramaty--Shpilka and Kaufman--Lovett give individual control spaces for biased polynomials, not a common space satisfying the displayed growth condition. Taking their union can have dimension proportional to n. Nonlinear-factor independence or simultaneous rank regularity is not assumed to repair that gap. No unrestricted improvement, general cubic theorem, priority claim or prize entitlement follows.

## Reproduction and exact checks

Run `python verify.py`; standard library only, no sibling imports or default file writes. On Windows it uses one processor and BelowNormal priority. The observed [checks.json](checks.json) is PASS in4.311seconds.

The checker examines every edge exponent and every linear control space for n<=4, checking184844 intrinsic fibre-degree equalities across69420 function/space cases. It also checks7108 retraction-map points,300 affine pullbacks of the perturbed-quadratic class,88176 coordinate-subcube core-stability instances, and the strict-comparison cubic examples for r=1..4. These finite checks validate the maps and formulas; the all-dimension statement is proved mathematically.

All work is isolated to this directory. Best/latest is the common-control theorem and its precise remaining alignment hypothesis. No external publication or modification of prior-round files was performed.
