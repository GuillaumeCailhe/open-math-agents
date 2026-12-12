# Measured journal

Exclusive workspace: this directory. No external contact, publication, package installation or upstream edit. Numerical proposal search used SciPy already installed; exact certificates require only Python standard library. Main computations one CPU, BelowNormal.

Success criterion set before tests: an exact reduction plus a proved invariant giving nonzero determinants for every shift/order, or an exact integer singular matrix. The criterion was not met.

1. Baseline: scalar parity block identities already known. Avoided the invalid det(AC−B²) formula. Coordinated with the companion branch to avoid duplicating its sparse indicator and integer-Mahler work.
2. Derived congruence using E+O=5−2δ1, obtaining the rank2 update M+5URU^T. Extended odd order with one border, then odd shift with one asymmetric border. Proved the polynomial double-border formula including singular M.
3. Tested a proposed weight enlargement only after asking the companion branch about prior counterexamples. Its t=−2 example had already ruled out a valuation-only invariant v2(t)=1; that search was abandoned before implementation.
4. `python work/prize-round4/shallit-elimination/pencil_probe.py`:2944 small pencils; floating roots merely proposed brackets; five exact Bareiss sign-change certificates. Runtime0.812s. Found the fixed positive singular parameter near1.997367, while original t2 determinant is−3. No Shallit counterexample.
5. `python work/prize-round4/shallit-elimination/coupled_recurrence.py`:1304 exact entrywise/determinant comparisons passed, 326 bit-Gaussian parity recurrence checks passed. Latest runtime2.218s. Preserved a singular-M/nonzero-original control and the noncommuting negative control.
6. `python work/prize-round4/shallit-elimination/fixed_pencil_certificate.py`:standard-library exact degree10 polynomial certificate and rational endpoint signs. Passed. No floating dependency in this retained certificate.

Best result: the proved all-shift/order division-free coupled identity, plus half-order parity recurrence(4). Latest result: exact fixed-pencil certificate confirms that a broad positivity enlargement around t2 is false. No meaningful regression or discarded better solution; no full solution ever existed in this branch.

Next missing lemma: a family of mixed Hankel/bordered matrices closed under decimation whose combined expression in(3) cannot vanish. No evidence supports assuming M or individual borders nonzero. The investigation is stopped at this explicit gap rather than repeating finite determinant scans already covered much farther by the main branch.
