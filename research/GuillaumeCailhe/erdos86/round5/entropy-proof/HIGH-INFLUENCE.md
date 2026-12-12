# An exact obstruction to automatic low-influence regularity

This deliberately reuses the earlier prefix/suffix-weight mechanism, with a simple final-direction modification. Indeed sum_(a<b<i)x_a x_b=binom(|prefix|,2), and the second sum is suffix-weight parity. Without that boundary modification it is exactly a prefix/suffix-weight rule from the already investigated class. It is used here solely to refute an influence/entropy shortcut, **not** presented as a new construction family or a renewed search for density above1/2 in that excluded class.

For n>=3 number coordinates1,...,n. For i<n put

    s_i(x)=(-1)^[ sum_(a<b<i) x_a x_b + sum_(b>i) x_b ],

and put s_n(x)=+1. This is a well-defined edge signing because s_i is independent of x_i. Retain the positive edges.

For a square with directions i<j, the two parallel i-edges have opposite signs: flipping x_j changes the second sum in s_i by one. Every square therefore contains an edge of each sign. Both the retained graph and its complement are C4-free.

For i<n, the unused future bit x_n makes s_i balanced, so p_i=1/2. Direction n is all retained. Consequently

    p(H_n)=1/2+1/(2n).

For i<j<n the square curvature is

    c_ij(x)=-(-1)^[sum_(l<j,l!=i) x_l],

while c_i,n=-1. It changes under exactly j-2 coordinate directions when j<n and under none for j=n. Therefore

    sum_(i<j) sum_(k notin{i,j}) Inf_k(c_ij)
       = sum_(j=1)^(n-1) (j-1)(j-2)
       = (n-1)(n-2)(n-3)/3,

    alpha_n = 2(n-3)/(3n),    beta_n=(n-3)/n.

The mean normalized curvature influence tends to its maximum2/3 despite density being strictly greater than1/2. Every c_ij is a single Walsh character (possibly constant), so each curvature has Fourier entropy zero. Thus entropy zero cannot substitute for low mean Fourier level in Theorem2.

This is not a counterexample to Erdős86: its density tends to1/2. It is an explicit counterexample to the intermediate assertions “density above1/2 forces alpha→0” and “Fourier entropy small forces alpha small.” No gauge search or optimizer is involved. Since curvature is gauge-invariant, even maximizing the edge count within each of these gauge orbits cannot make alpha small; that does not address unrestricted global extremizers.
