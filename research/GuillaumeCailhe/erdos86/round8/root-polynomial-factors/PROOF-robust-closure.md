# A finite-subcube principle for robust extensions

All distances below are fractions of all hypercube edges. This is a general
averaging lemma, with no novelty claim. Its application uses the independently
proved gated-cubic theorem from the adjoining workshop, not a conjectural
extension to all cubic phases.

Let A_n be classes of subgraphs of Q_n closed under restricting to any
coordinate subcube. Suppose every C4-free member of A_m has edge density at
most a_m. Let G be C4-free in Q_n, let H belong to A_n, and let eta be their
edge disagreement fraction. For n>=m>=2,

    density(G) <= a_m+(1-a_m) min(1,m*2^(m-1)*eta).        (1)

Choose an m-dimensional coordinate subcube uniformly, including its free
coordinates and its fixed outside bits. Its expected density in G equals
the density of G: every ambient edge is sampled with the same probability.
Its expected number of disagreements is m*2^(m-1)*eta. By the union bound
(or Markov), the probability it contains any disagreement is at most that
number and at most1. If there is no disagreement, the restricted graph is
simultaneously C4-free and in A_m, hence has density at most a_m. Otherwise
its density is at most1. Averaging proves (1).

In particular if limsup a_m<=1/2 and eta_n->0, then

    limsup density(G_n)<=1/2,                              (2)

even though the approximating H_n need not themselves be C4-free. Fix m
before taking n->infinity, then let m->infinity. No rate for eta_n beyond
convergence to zero is required. This order of limits is essential.

## Application to one gated quadratic plus an affine term

Use A_n consisting of all edge functions whose Boolean phases can be written

    q_i=L_i Q_i+ell_i,

where L_i and ell_i are affine linear and Q_i is quadratic over F2. All may
vary with direction and dimension. The total phase need only be invariant under
its own edge flip: replacing each factor by its restriction x_i=0 preserves
the representation because the total phase itself is invariant. Restriction to
any coordinate subcube preserves this class. The adjoining gated-cubic proof
shows its C4-free densities have asymptotic upper bound1/2. Thus (2) applies
to arbitrary edge functions approximating this class in vanishing mean edge
distance. The approximation graph may contain C4s.

This extends beyond exact phases of this form, but supplies no such
approximation for general cubics or general extremal graphs. It does not
resolve the fixed-bias cubic extraction or Erdős86.

## A direction-threshold version

Fix delta>0 and choose m with a_m<=1/2+delta/2. Suppose m selected directions
have true directional densities at least1/2+delta, and each has a phase
approximation of the displayed form with disagreement at most eta in the
ambient uniform measure. Restrict to those m directions and average only
over outside bits. The same argument gives (1), using the mean of their
directional errors. Consequently these m directions cannot exist if

    (1-a_m)*m*2^(m-1)*eta < delta/2.

This uniform bound requires approximations only for the high-density
directions. It is not a statement that every biased cubic admits them.
