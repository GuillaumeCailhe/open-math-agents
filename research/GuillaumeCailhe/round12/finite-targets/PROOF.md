# Exact, deliberately limited arithmetic result

This is a reproduction of an elementary special case of known results, not a solution of Erdős #1052 and not a novelty claim. The much stronger classification for 2-adic valuation at most 2 was already known to Subbarao–Warren (1966); Wall (1975), p.116, explicitly recalls it.

Write n as a product of powers b_j of distinct primes. Its unitary divisors are exactly the products of subsets of these blocks. Thus sigma*(n)=product_j(1+b_j). The empty product gives sigma*(1)=1, so 1 is not unitary perfect.

Every unitary perfect n is even. If n is odd with k distinct prime factors, 2^k divides sigma*(n)=2n, so k≤1. But a single prime power b>1 has sigma*=1+b<2b. This also excludes a one-prime even example.

With two distinct prime factors write n=2^a u, a≥1, with u an odd prime power. The equation gives

    (2^a−1)u=2^a+1, hence u=1+2/(2^a−1).

Integrality forces a=1 and u=3, giving n=6.

With three distinct prime factors write n=2^a u v, with 3≤u<v odd powers of distinct odd primes. Since u≥3 and v≥5,

    (1+1/u)(1+1/v) ≤ (4/3)(6/5)=8/5.

For a≥3, (1+2^(−a))≤9/8, so sigma*(n)/n≤9/5<2. Therefore a is either 1 or 2. Put A=2^a−1 and B=2^a+1. Multiplying out the perfect-number equation yields the exact factorization

    (Au−B)(Av−B)=B(A+B).

Both left factors are positive. For a=2 this follows from u≥3. For a=1, u=3 would make the left side zero while the right side is 12, so u≥5. Now only finitely many divisor pairs remain:

* a=1: (u−3)(v−3)=12. Both factors are positive even integers. The only ordered increasing pair is (2,6), giving (u,v)=(5,9) and n=90.
* a=2: (3u−5)(3v−5)=40. Both factors are positive even integers congruent to 1 modulo 3. The only pair satisfying these requirements and u<v is (4,10), giving (u,v)=(3,5) and n=60.

Consequently the unitary perfect numbers with at most three distinct prime factors are exactly 6,60,90, with no upper bound on n assumed.

`verify_unitary.py` checks the finite divisor-pair remainder, five known exact factorization certificates (including Wall's 24-digit number), and the formula independently against divisor-pair enumeration for every n≤5000. The last check is regression validation, not the proof of the infinite classification above. Neither this classification nor these five certificates settle whether there are finitely many unitary perfect numbers.

Primary reference: C.R. Wall, *The fifth unitary perfect number*, Canadian Mathematical Bulletin 18 (1975), 115–122, [DOI and PDF](https://doi.org/10.4153/CMB-1975-021-9). Its first page states that Wall's number is the next one after 87360; its next page credits the earlier small-valuation classification.
