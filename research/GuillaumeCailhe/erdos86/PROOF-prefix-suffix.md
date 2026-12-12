# Exact extremal count for rules based on prefix and suffix Hamming weights

## Scope: a restricted class, not a solution of Erdős #86

Fix n>=2 and an ordering of the n coordinates. For every edge in direction i,
take its endpoint x with x_i=0, and put

`a=sum_(j<i) x_j`, `b=sum_(j>i) x_j`.

Assume that the edge is retained precisely when `s(a,b)=1`, for a binary rule s
on `{(a,b):a,b>=0, a+b<=n-1}`. The rule may be chosen separately for every n.
It does not otherwise depend on i, the number of zero bits before or after i,
or the locations of the one bits. No assumption about square-parity curvature
is made.

**Theorem.** Among C4-free subgraphs in this class, the maximum number of edges
is exactly

`(n+1)*2^(n-2)`.

In particular their density is at most `1/2+1/(2n)`. Thus this entire class
cannot produce the positive asymptotic density gap needed to refute Erdős #86.
The unrestricted conjecture and its 100-dollar prize remain unresolved by this
result. No novelty priority is claimed for the restricted theorem without a
further literature check.

## 1. The exact square condition

For a diagonal t=a+b, with 0<=t<=n-2, define

`V_a(t)=s(a,t-a)*s(a,t-a+1)` for 0<=a<=t,

`H_b(t)=s(b,t-b)*s(b+1,t-b)` for 0<=b<=t.

Then the rule produces a C4-free graph **if and only if**

`V_a(t)*H_b(t)=0` whenever `0<=a<=b<=t<=n-2`.  (1)

To see necessity, choose a square in directions i<j with a one bits before i,
b-a one bits strictly between i and j, and t-b one bits after j. The two free
bits are zero at its lower corner. Such a square exists because t+2<=n; pad
with zero bits if needed. Its two i-edges have indicators s(a,t-a) and
s(a,t-a+1), while its two j-edges have indicators s(b,t-b) and s(b+1,t-b).
Consequently all four are retained exactly when the product in (1) is one.

Conversely every square in directions i<j has those parameters: a counts ones
before i, b counts ones before j excluding the free bit i, and t counts all
ones outside i,j. Therefore every square is covered by(1).

## 2. A threshold on each diagonal

For each t, let k_t be the smallest a for which V_a(t)=1, or t+1 if there is
no such a. Thus

`V_a(t)=0` for a<k_t.

If a>=k_t and a V-entry exists, condition (1) gives H_a(t)=0. If no V-entry
exists there are no indices a>=k_t. In either case,

`H_a(t)=0` for a>=k_t.

Now link each cell `(a,t-a)` to the next diagonal as follows:

* for a<k_t, link to `(a,t-a+1)`;
* for a>=k_t, link to `(a+1,t-a)`.

The linked cells cannot both have s=1: their product is, respectively, a
forbidden V-entry or a forbidden H-entry.

This map is injective. Its images on diagonal t+1 have first coordinates
`0,...,k_t-1,k_t+1,...,t+1`; exactly the cell with first coordinate k_t is
missing. Each cell has one successor until the final diagonal and at most
one predecessor. Hence the triangular grid is a disjoint union of n paths,
exactly one path born on each diagonal b=0,...,n-1. The path born at b has
exactly one cell on every diagonal t=b,...,n-1. The selected cells form an
independent set on every path.

This decomposition depends on s, but the list of birth diagonals does not.
It introduces no assumption about a fixed rule as n changes.

## 3. Exact edge weights

For a cell(a,b), the number of hypercube edges described by that cell is

`sum_(i=0)^(n-1) binom(i,a)*binom(n-1-i,b) = binom(n,a+b+1)`.  (2)

A direct bijection proves(2): choose a+b+1 coordinate positions from n and
designate their(a+1)-st position as the free edge direction. The earlier a
positions and later b positions are the one bits; all other fixed bits are
zero. This is a bijection with edges having the specified a,b counts.

Therefore every cell on diagonal t has the common positive weight
`w_t=binom(n,t+1)`, and

`|E(H)|=sum_(a,b with s(a,b)=1) binom(n,a+b+1)`.

## 4. The weighted-path optimum is explicit

Let A_b be the largest weight of an independent set on a path whose vertex
weights are w_b,w_(b+1),...,w_(n-1). The ordinary path recurrence is

`A_b=max(A_(b+1), w_b+A_(b+2))`, with `A_n=A_(n+1)=0`.

We claim the exact formula

`A_b=sum_(k=b)^(n-1) binom(n-1,k)`.  (3)

Proceed backwards. Pascal's identity gives

`w_b+A_(b+2)`
`=binom(n-1,b)+binom(n-1,b+1)+sum_(k=b+2)^(n-1) binom(n-1,k)`
`=sum_(k=b)^(n-1) binom(n-1,k)`.

This is at least A_(b+1), since their difference is binom(n-1,b)>=0.
The terminal cases follow with the usual zero convention outside the
binomial range. This proves(3), including attainability by taking the first
vertex and then every other vertex of the path.

There is one path born at every b. Summing(3),

`|E(H)| <= sum_(b=0)^(n-1) A_b`
`=sum_(k=0)^(n-1) (k+1)*binom(n-1,k)`
`=(n-1)*2^(n-2)+2^(n-1)`
`=(n+1)*2^(n-2)`.

This is an all-n combinatorial proof. It does not rely on an optimizer's
reported optimum or on testing finitely many dimensions.

## 5. Attaining the bound

Use the simple rule `s(a,b)=1` if and only if b is even. On every square in
directions i<j, exactly one of the two i-edges is retained because flipping j
changes suffix parity. The two j-edges have the same status. Thus every
square has either one or three retained edges, and no square has four.

Equivalently choose k_t=t+1 throughout the path construction. Its paths have
fixed first coordinate a, are born at(a,0), and move by increasing b.
The suffix-even rule takes their first vertices and then every other vertex,
so each path attains(3), and the total count attains the upper bound.

More generally any thresholds0<=k_t<=t+1 define the same path birth list.
Selecting alternate vertices from each path's birth gives another exact
extremizer. For those chosen thresholds, each forbidden linked pair is
absent; hence V-entries can occur only at or above the threshold and H-entries
only below it, which implies(1). These constructions explain why many
different finite witnesses can have the same extremal count.

## 6. The class includes nonconstant-curvature examples

For n=4 take

`S={(0,0),(0,1),(0,2),(1,2),(2,0),(2,1)}`.

It is C4-free and has20=(4+1)*2^2 edges, as checked by the exact certificate.
Number bits from 0 at the least significant position. For directions (0,2),
the square based at0000 has three retained edges, whereas the square based
at1010 has two. Thus its square-parity curvature depends on the base point.
The theorem is consequently not confined to the constant-curvature family.
This is not a counterexample to the unrestricted conjecture: the theorem's
own asymptotic bound applies to it and to all other rules in this class.

## 7. Reproducible exact certificate

`verify_prefix_theorem.py` uses only the Python standard library. It:

1. checks condition(1), constructs the thresholds and path decomposition;
2. verifies selected cells are independent on every path;
3. evaluates the weighted-path recurrence using integers and checks(3);
4. verifies the sum is exactly(n+1)*2^(n-2);
5. independently constructs the full hypercube graph and enumerates every
   square for the saved small finite witnesses;
6. rejects the all-retained Q3 rule as a negative control.

The saved run passes 236 independently constructed extremizers over n=2..60,
and certifies the MILP-proposed witnesses for n=2..10 without trusting any
floating-point objective bound. `prefix-exact-certificates.json` records the
integer certificates. Finite testing is a regression check of the proof's
implementation; Sections 1–5 supply the unbounded theorem.

`attack86.py` was a proposal generator and also exhaustively checked all 4096
subgraphs of Q3. Of 2902 square-free graphs, some do not extend to the fixed
fully frustrated signing family; the largest such Q3 examples have 8 edges.
Those exhaustive finite facts are diagnostic only and are not needed for the
prefix/suffix theorem.

## 8. What remains for the prize

The full statement quantifies over all subgraphs of Q_n, with no prefix/suffix
rule assumption. A proof would have to remove that assumption, or another
construction would have to give a fixed positive density gap above 1/2 in
arbitrarily large dimensions. Neither is achieved here. The 100-dollar prize
is not claimed, and this restricted result should not be advertised as a
solution of Erdős #86.
