# Vanishing mean edge-error closure for the cubic theorem

The class of graphs with cubic-or-lower F2 edge phases is closed under
coordinate restriction. The theorem in PROOF.md establishes that its C4-free
extremal densities a_m^cub decrease to1/2.

Let G_n be any C4-free cube graphs, and let H_n have cubic-or-lower edge
phases. H_n need not be C4-free. If their edge disagreement fraction eta_n
tends to zero, then limsup density(G_n)<=1/2.

Indeed choose a uniform coordinate m-face. Its expected number of
disagreements is m2^(m-1)eta_n, so the probability of any disagreement is
at most min(1,m2^(m-1)eta_n). Without disagreement its restriction is both
C4-free and cubic, hence has density at most a_m^cub. Otherwise its density
is at most1. Averaging the face densities gives

    density(G_n) <= a_m^cub
       +(1-a_m^cub)min(1,m2^(m-1)eta_n),    n>=m.

Fix m, let n tend to infinity, then let m tend to infinity. This proves the
corollary. It is the same finite-face closure principle proved in cycle8,
now applied to the larger cubic class.

No approximation theorem for arbitrary extremal graphs is asserted. An
arbitrary Boolean vertex gauge may raise the edge-phase degrees beyond3;
the corollary does not cover it without the stated approximation condition.
The unrestricted Erdős86 conjecture and its prize are not settled.
