# Approximate parities and low edge Fourier entropy

The proof in [PROOF.md](PROOF.md) extends the parity-sunflower argument to
approximation. On m sunflower directions, Boolean approximations with error
at most η yield the exact bound

    mean directional density ≤ 1/2+1/(2m)+√η+η.

Entropy truncation and fixed-sign rounding supply the approximations. The
explicit sunflower recurrence then proves asymptotic density at most1/2
when the mean Fourier entropy of the EDGE SIGNS is o(log log n).
This assumption has not been proved for unrestricted extremizers.
Entropy of square-curvature signs is a different condition.

An independent agent reviewed the proof and constants. Fixed ties sign(0)=+1
and k≥2 in the AND example are explicit. Run `python verify.py` for small
exact rational regression checks. No numerical logarithm or optimizer is
used in the checker. These checks support, and do not replace, the proof.

This is a restricted-class theorem, not a solution of Erdős86 or a priority,
peer-review, formal-verification or prize claim.
