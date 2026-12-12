# Exact finite-field circuit candidates — cycle 11

These are standalone multiply-accumulate components, **not complete Kaggle
submissions**. No leaderboard improvement, official verifier acceptance,
novelty, eligibility or award is claimed.

## Reproducible result

`python gf4096_tensor.py` generates the tensor, elementary-gate circuit and
exact checks for the polynomial basis of
F₂[X]/(X¹²+X⁶+X⁴+X+1). Registers are disjoint, little endian, and implement

    |a,b,c> -> |a,b,c XOR (a*b mod polynomial)>.

The candidate uses **42 CCX, 1,236 CX, 36 total qubits, zero scratch**.
All 16,777,216 operand pairs are checked with bit-sliced exact gate
simulation for each of c=0 and c=4095: 33,554,432 trajectories, zero failures.
An independent 144-basis-pair bilinear comparison also passes. Arbitrary c
is covered by the termwise conjugation identity below, rather than an
extrapolation from those two accumulator values.

The generic recursive `gen_gf_mul.cc` at pinned Qualtran commit
`f559b12af459e7e97e6c6c382434431c03b903c9` has recurrence
T(n)=2T(ceil(n/2))+T(floor(n/2)), T(1)=1, giving T(12)=63.
The earlier DQI paper separately reports a **51-Toffoli, 1,506-CX** GF(2¹²)
multiplier. Thus 42 is 9 below that reported component count and 21 below
the inspected generic recurrence. These are **component comparisons**,
not measured reductions in a competition circuit. The full decoder's
in-place, controlled and measurement-uncompute interfaces still need
integration and separate verification.

`gf512_tensor.py` is an initial 9-bit experiment and supplies the standard
library arithmetic helpers used by the 12-bit generator. It produces
30 CCX / 674 CX / 27 qubits, checked on 262,144 operand pairs and 524,288
gate trajectories. **The DQI task uses 12 bits, not 9**; the initial 9-bit
candidate is not a DQI improvement.

## Construction and exact argument

Use F₈=F₂[t]/(t³+t+1). For three-bit u,v write d_i=u_i v_i and
e_ij=(u_i+u_j)(v_i+v_j), i<j. Then

    uv = sum_i d_i [t^(2i) + sum_(j != i) t^(i+j)]
         + sum_(i<j) e_ij t^(i+j),

with powers reduced modulo t³+t+1. Expansion cancels each unwanted
diagonal occurrence twice. This gives six scalar binary products, with
only binary linear work around them.

The 12-bit construction uses K=F₈[Y]/(Y⁴+Y³+1). The generator checks
irreducibility by excluding every monic linear and quadratic divisor;
one cannot infer quartic irreducibility just from absence of roots.
Represent operands by polynomials in Y of degree at most three. Their
product has degree at most six. Evaluation at the seven distinct F₈
points 0,...,6, followed by Vandermonde interpolation and reduction by the
quartic, recovers the product exactly. Seven six-product multiplications
therefore give at most 42 binary rank-one terms.

The polynomial-basis conversion is explicit: theta=1582 in the tower is
a root of X¹²+X⁶+X⁴+X+1. Columns 1,theta,...,theta¹¹ form a binary basis,
verified by the 4,096 distinct linear combinations. This is an explicit
field isomorphism; evaluation, interpolation, reduction and basis change
are all F₂-linear. The tensor contains rank-one terms

    (left_parity(a) AND right_parity(b)) * output_vector.

For each nonzero parity choose a pivot wire. CNOTs from the other selected
wires into that pivot expose the parity; their reverse restores the
operand after the CCX. For a nonzero output vector w choose a pivot r
with w_r=1. Let M be the CNOT fanout r->i for all other w_i=1. Then
M²=I and M e_r=w. Conjugating a CCX targeting r by M toggles exactly w
times its control product, for **every previous accumulator value**.
The operand and accumulator conjugations use disjoint registers. Their
composition is precisely the XOR sum of tensor terms, restoring both
operands. Only CX and CCX occur, hence the classical permutation is an
exact phase-free unitary on arbitrary superpositions as well.

## Remaining work and money

The competition's full current geography/IP rules were not readable with
the available tools. Its advertised prize pool is not money earned and
is not added to the tracking site's historical offers. No registration,
terms acceptance or submission was made. The standalone exact component
is useful research while eligibility and full-circuit integration remain
open. CX cost is reported even where the benchmark's score counts only
non-Clifford operations: instruction count and runtime can still matter.

Sources (accessed 12 December 2026):

- [Official competition announcement](https://opensource.googleblog.com/2026/10/announcing-verifiable-quantum-circuit-compilation-competition-on-kaggle.html)
- [Competition and rules](https://www.kaggle.com/competitions/google-verifiable-quantum-circuit-compilation/rules)
- [Benchmark paper, section III.2](https://arxiv.org/abs/2610.23832)
- [Earlier DQI paper, Appendix C / Table VIII](https://arxiv.org/abs/2510.10967)
- [Pinned generic multiplier](https://github.com/quantumlib/Qualtran/blob/f559b12af459e7e97e6c6c382434431c03b903c9/kickmix/src/kickmix/gen/gf_arithmetic/gen_gf_mul.cc)
- [Pinned field convention](https://github.com/quantumlib/Qualtran/blob/f559b12af459e7e97e6c6c382434431c03b903c9/kickmix/src/kickmix/util/gf2_field.cc)

The tower/interpolation method is classical algebra. No priority for this
method or globally minimal bilinear rank is asserted. These files contain
our independently written generators, not copied competitor circuits.
