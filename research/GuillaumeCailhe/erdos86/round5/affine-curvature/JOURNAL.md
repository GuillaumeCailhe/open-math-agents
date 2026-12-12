# Bounded workshop journal

Scope: affine square curvatures, arbitrary vertex gauges, homogeneous ordered triple patterns. Work was restricted to this directory; no changes to frozen round-four or other round-five sources.

1. Read the existing high-influence construction and derived the three quadratic normal forms by solving the three coefficient equations per triple. Established gauge equivalence by square path integration.
2. Ran `python probe.py` once, with OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1, for sparse largest eigenvalues at dimensions 3 through 14. Maximum observed ratio was 2.1424476912 at n=14. This is not a counterexample to a bound with an unspecified constant.
3. Exact ad hoc sparse raising-operator computation found d^4=0 at n=4 through 8. No all-dimensional proof was completed. In contrast, A^4 has nonzero four-coordinate off-diagonal coefficients even at n=4, so a direct fourth-power cancellation shortcut fails.
4. One all-ones-vector moment diagnostic ran at n=4,6,...,16. It did not resolve the spectral question and is excluded from the proof. No eigenvalue calculation above n=14 was run.
5. External keyword searches produced no primary theorem applicable to this model; no external mathematical result is relied upon.
6. Wrote the exact finite verifier and the normal-form proof. Best proved result is the normal form, not a uniform bound. Latest state is the same; no improvement in the density/prize objective is claimed. Stopped as instructed after the spectral mechanism remained unresolved.
7. Before integration, corrected the proposed spectral lemma to exclude homogeneous pattern 000: its b=0 matrix has norm n. Added an all-dimensional conditional Ramsey reduction for the three nonzero patterns only, with explicit directional-density selection, arbitrary fibre constants, gauge conjugation, and the separate constant-curvature C4-free theorem. This establishes a sufficient condition, not the missing spectral lemma or a density theorem for the affine class. No new runs were made after this documentation correction.
