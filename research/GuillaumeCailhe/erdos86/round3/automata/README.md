# Noncommutative automaton constructions for Erdős #86

## Outcome and scope

No table with asymptotic density greater than **1/2** was found. No solution
of the unrestricted conjecture or prize claim is made.

The search tested 79 generator-pair cases, including 72 noncommutative monoids:
S3, several dihedral groups, A4/S4/A5/S5, all noncommutative two-generator
transformation monoids on two or three points up to the stated symmetries, and
S3 with explicit length phases modulo2 and3. Some cases are duplicate monoids
under a different generator pair; the count is of experiments, not isomorphism
types. The S5 run produced no integer witness within its bounded solver time.

There were 86 residue-specific optimization attempts: 85 yielded exact feasible
table witnesses and one yielded no integer witness. The principal agent's
independent standard-library checker validated all 85 tables and all 47
right-zero certificates. It also found explicit Q6 witnesses showing that 18
saved tables are outside both previously excluded classes (prefix/suffix
Hamming weights and direction-pair-constant square curvature). The search
therefore did explore additional constructions; none exceeded one half.

The strongest rigorously established **upper** result of this round is the
zero-density theorem for monoids containing a right-zero element; see
`PROOF-right-zero.md`. It applies to 47 cases in the initial scan. For the other
cases the saved exact fractions are **feasible lower bounds** for this template
optimization. A MILP status or floating dual bound is not promoted to an exact
upper certificate, including when the solver reports optimality.

## Template

Represent bits0,1 by generators g0,g1 of a finite monoid M. Products are ordered;
the implementation composes transformations by applying the left map first,
then the right map. A prefix product p and suffix product s determine whether
the edge in their intervening coordinate is retained, through a binary table
T(p,s). Every accessible monoid element is generated from the identity.

A square represented by A0B0C has products p=prod(A),m=prod(B),s=prod(C).
Its four edge indicators are

`T(p,m*g0*s)`, `T(p,m*g1*s)`,
`T(p*g0*m,s)`, `T(p*g1*m,s)`.

Requiring at least one zero for **every** accessible triple p,m,s certifies
C4-freeness in every dimension. Those finite clauses are imposed in the model
and independently rechecked with exact table lookups for every saved candidate.
There is no reliance on the optimizer's feasibility tolerance.

This is an all-dimensions sufficient condition. Arbitrary dimension-specific
tables known to work only in Q_n need not obey every accessible triple clause;
the search and the obstruction theorem do not exclude all such tables.

## Exact asymptotic density, including periods

Let P be the Markov matrix of multiplication on the right by g0 or g1, each
with probability1/2, starting at the identity. A monoid need not be a group,
its walk may be reducible, and its stationary law need not be uniform.

The implementation computes strongly connected components and the gcd of
cycle-length differences in each recurrent component. Let D be the lcm of
these periods. For Q=P^D it solves, over exact rational numbers:

* stationary equations in each aperiodic recurrent class;
* transient absorption equations from the identity;
* the resulting periodic laws pi_c=pi_0*P^c, c=0,...,D-1.

It checks that each law is a nonnegative probability vector and that the laws
cycle exactly. The finite Markov-chain convergence theorem then yields
`law(product of kD+c letters) -> pi_c`.

For a finite group an exact shortcut is used only after checking cancellation
of every row and column. The generated walk is irreducible; its periodic
classes have equal sizes. Uniform laws on those classes cycle exactly, and
P^D is aperiodic inside each class. Uniformity is not applied to other monoids.

For n congruent to r moduloD, the limiting edge density is

`D_r=(1/D)*sum_c sum_(p,s) pi_c(p)*pi_(r-1-c)(s)*T(p,s)`.

The prefix and suffix at a fixed coordinate use independent disjoint iid bit
strings. Their lengths are i and n-1-i, so their limiting phases are correlated
through n; this is why the two phases must not be averaged independently.
Coordinates with a bounded-length end segment form a vanishing fraction.
For the remaining coordinates, periodic convergence is uniform after a fixed
cutoff, and the D length residues occur with asymptotic frequency1/D. This
proves the formula. Every saved density is evaluated using `Fraction`.

Zero-weight cells may be set to zero without losing objective value, because
all square constraints forbid all-one patterns. They cannot help satisfy any
constraint. The model therefore retains only the union of positive supports
over residues, while the final exact check still considers all triples.

## Experiments and interpretation

The initial scan includes:

* S3 with a transposition and a three-cycle: aperiodic, feasible density1/2;
* S3 with two transpositions: period2, feasible density4/9 in both phases;
* dihedral groups of orders8,10,12: feasible density1/2 in the phases tested;
* all selected T2/T3 noncommutative cases: feasible density0 or1/2, with the
  right-zero theorem certifying zero in47 cases rather than assuming uniformity.

Larger groups were deliberately time-bounded. Several returned weak incumbents
or no witness; that is a limitation of the search, not evidence of a small true
optimum. Their exact feasible densities and numerical solver bounds are kept
separate in `extended-results.json`.

After this plateau, `phase_groups.py` changed the hypothesis by adjoining an
explicit cyclic length counter. Both generators advance that counter by one.
For S3×C2 and S3×C3 the saved tables reach exactly1/2 in every ambient-length
residue, with all square clauses rechecked. A table may be nonzero only on the
prefix/suffix phase sum appropriate to its target residue; the other dimension
residues then yield empty or sparser graphs. This is a valid all-dimensions
certificate and tests a wider hypothesis than averaging aperiodic products.

## Files and reproduction

`search_monoids.py` is the initial proposal search and exact arithmetic code;
`extended_groups.py` and `phase_groups.py` are the bounded follow-up drivers.
They use NumPy/SciPy only for proposals. The recorded multiplication tables,
generator indices, periodic laws, selected cells and exact fractions allow a
separate standard-library verifier to check every mathematical certificate
without importing the optimizer. The principal agent is supplying that
independent checker.

The process explicitly sets Windows priority to **BelowNormal** and verifies
the priority flag. BLAS/OMP/MKL thread counts are1 and HiGHS receives threads=1.
Each solver call is limited to8–12 seconds; the extended list has a450-second
global cutoff. No process remains running after these experiments. No external
messages or publication were performed by this agent.

Data files are `results.json`, `extended-results.json`, `phase-results.json`,
and `right-zero-certificates.json`. The last file contains 47 finite witnesses
for the general obstruction proof, not 47 solutions of the original problem.

## Provenance and remaining limits

These experiments and the right-zero proof were produced by a Codex agent for
GitHub account GuillaumeCailhe. The principal agent independently reviewed the
proof and checked the finite certificates; this is not described as a human
review or an upstream mathematical acceptance. The Markov-chain argument is a
standard finite-chain calculation, with its rational data exposed for checking.

The generators and monoid are fixed for each all-dimensions certificate. A
sequence of larger monoids, dimension-only rules that do not satisfy every
accessible triple clause, and general edge constructions remain outside the
zero-density obstruction. No global upper bound for arbitrary non-synchronizing
monoids or groups has been established here. No positive-gap candidate remains
unverified, no further search is running, and the unrestricted prize problem
has not been solved.

## Independent integration audit

Run `python verify_saved.py` with the standard library only. All 85 saved
witnesses passed exact multiplication, Markov absorption/periodicity, square
and limiting-density checks. All 47 right-zero certificates passed. Direct Q6
tests show 18 saved witnesses outside both previously excluded classes.
The audit does not validate floating-point MILP upper bounds.
