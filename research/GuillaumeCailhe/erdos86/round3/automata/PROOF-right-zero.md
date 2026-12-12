# A zero-density obstruction for synchronizing monoid templates

This is an obstruction for the automaton construction studied in this folder,
not a solution of the unrestricted Erdős #86 conjecture.

## Template and exact square condition

Let M be a fixed finite monoid with identity e and two generators g0,g1.
For an edge in coordinate i, let p be the ordered product of the letters
strictly before i and s the ordered product strictly after i. The lower
endpoint has bit i=0. Retain the edge exactly when T(p,s)=1, for a binary table T.

For every p,m,s in the generated monoid, impose

`T(p,m*g0*s) * T(p,m*g1*s) * T(p*g0*m,s) * T(p*g1*m,s) = 0`.  (1)

Every square is represented by a word A0B0C with p=prod(A), m=prod(B),
s=prod(C). Its four edge indicators are exactly the four factors of (1).
Thus (1) is sufficient for C4-freeness in every dimension. It is also necessary
for a single fixed table to work in every dimension: every product is realized
by some finite word, so concatenate representative words A,B,C to realize any
triple. No commutativity or independence of monoid elements is assumed.

## Theorem

Suppose the generated monoid contains a **right-zero element** z, meaning

`x*z=z` for every x in M.

If z is represented by a binary word of positive length L, then every table
satisfying the **full all-products condition (1)**, even such a table chosen
separately for each dimension n, has edge
density at most

`min(1, 2*L*2^L/n)`.

In particular its density tends to zero as n grows. This rules out an
asymptotic density greater than one half in this class, without computing a
stationary law. In a transformation monoid with product meaning "apply the
left map, then the right map", every constant map is a right zero, so the
theorem applies whenever the two generators are synchronizing.

## Proof

Let R be the set of all right-zero elements. For r in R and g in M,

`x*(r*g)=(x*r)*g=r*g`,

so r*g is again a right zero. Thus R is closed under all later right products.

For p,s in R, set m=p in (1). Since both p and s are right zeros,

`m*g0*s=m*g1*s=s`,
`p*g0*m=p*g1*m=p`.

All four factors in (1) equal T(p,s), so T(p,s)=0. This is a deterministic
consequence of a single square clause, not a statistical approximation.

Now read an iid uniform binary word from left to right. Let P_l be its product
after l letters. A disjoint block equal to a representative word w for z sends
every current product u to u*z=z, hence into R forever. Each length-L block
equals w with probability q=2^(-L), independently of the other disjoint blocks.
Consequently

`P(P_l not in R) <= (1-q)^floor(l/L)`.

For an edge in coordinate i, indexed from zero, the prefix length is i and the
suffix length is n-1-i. Their products are independent because they use
disjoint iid letters; however even that independence is unnecessary for the
following union bound. A retained edge must have at least one product outside R:

`E[T(P_i,S_(n-1-i))] <= P(P_i not in R)+P(S_(n-1-i) not in R)`.

Average over the n coordinates. Each direction has exactly 2^(n-1) edges, so
this average is exactly the edge density. It is at most

`(2/n)*sum_(l=0)^(n-1) (1-q)^floor(l/L)`
`<= (2/n)*L*sum_(k>=0)(1-q)^k`
`= 2*L/(n*q) = 2*L*2^L/n`.

If e itself is a right zero, M has only one element and (1) forces the entire
table to be zero; this degenerate case needs no positive-length representative.

The monoid is fixed here. The theorem does not rule out sequences of larger
monoids with synchronizing length growing so rapidly that L*2^L is comparable
to n. It also says nothing about non-synchronizing monoids without right zeros.
It does not assert the same bound for arbitrary tables T_n known to be C4-free
only in their single target dimension: the full condition (1) can be stronger
than the set of triples realizable at that dimension. The searched tables are
certificates valid in every dimension, and this distinction is essential.

## Exact finite certificates

For each tested monoid with a right zero, `right-zero-certificates.json` gives
its index z, a representative binary word, the multiplication table already
stored in results.json, and the recurrent-support consequence T(p,s)=0 for
p,s in R. Checking the word product, x*z=z, closure of R and the repeated-cell
square clause requires only finite integer operations. The all-n density bound
is the preceding argument, not a finite extrapolation.

No cash prize is claimed. The unrestricted problem remains open in this work.
