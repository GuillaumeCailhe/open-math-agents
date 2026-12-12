# Erdős 86: the proposed exchange structure fails already in Q3

12 December 2026. The whole family of admissible gauges of one orbit need not be a delta-matroid. It also need not be lopsided/ample. Both failures occur for the empty-graph orbit in Q3. These are elementary finite counterexamples to the proposed mechanism, not counterexamples to Erdős86 or to the separate conjecture that an edge-maximizing admissible gauge with D≤0 exists.

Vertices are0,...,7, adjacent when their three-bit binary representations differ in one bit. The initial graph is empty; gauge S retains exactly its cut delta(S). Fix vertex0 outside S, leaving seven gauge coordinates. There are68 admissible gauges in this orbit.

## Symmetric exchange fails

Take X={1,2,3}, Y={4}, e=4. Both delta(X) and delta(Y) are forests, hence C4-free. Their edge sets are respectively

    delta(X)={01,02,15,26,37},
    delta(Y)={04,45,46}.

Now X symmetric_difference Y={1,2,3,4}. Every permitted choice of f fails:

|f|X symmetric_difference {e,f}|A full retained square|
|---:|---|---|
|1|{2,3,4}|0–2–6–4–0|
|2|{1,3,4}|0–1–5–4–0|
|3|{1,2,4}|0–1–3–2–0|
|4|{1,2,3,4}|0–1–5–4–0|

For f=e=4, the set {e,f} has just one element, so this correctly tests the single-coordinate flip. Since0 is not in X symmetric_difference Y, the same counterexample also works without anchoring: the symmetric-exchange axiom cannot choose coordinate0.

This disproves the required axiom

    for every X,Y in F and e in X△Y,
    some f in X△Y has X△{e,f} in F.

## The anchored family is separately not lopsided/ample

This is checked separately: delta-matroid failure does not logically imply non-lopsidedness. Use the standard characterization that an ample/lopsided family strongly shatters every coordinate set that it shatters; see [Chepoi et al., Two-dimensional partial cubes](https://www.ub.edu/comb/koljaknauer/review_partial_cubes_VCdim2_ejc.pdf). Shattering T means realizing all restrictions to T. Strong shattering means that, for some single fixed assignment outside T, every assignment on T is feasible.

Let T={1,3,5}, three vertices of the square1–3–7–5–1. It is shattered. To realize any assignment (a,b,c) on(1,3,5), put coordinates2,4,6 and0 equal to0. Put coordinate7 equal to1−a when b=c=1−a, and otherwise equal to0. The square1–3–7–5 is then not alternating. Every other square has two adjacent vertices fixed to0, so cannot be alternating either. This gives an admissible cut for all eight restrictions.

But T is not strongly shattered. For **any** fixed outside assignment, let d be its value at7. Choose values on(1,3,5)=(d,1−d,1−d). The square1–3–7–5 then alternates d,1−d,d,1−d, so its four cut edges are retained. Thus no fixed outside assignment contains the full T-subcube.

## Exact verification and stopping point

`test_exchange.py` enumerated the first orbit only and found the counterexample after1427(X,Y,e) triples. It did not launch a Q4 search.

`verify_small_certificate.py` independently reconstructs graph cuts with Python sets and tests C4-freeness by common-neighbor counts, without bit masks or imports from the search. It checks the two forests, all four failed exchanges, all eight shattering witnesses, and a forbidden completion for all16 anchored outside assignments. It saves the complete small certificate in `small-certificates.json`.

Commands:

    python test_exchange.py
    python verify_small_certificate.py

Best/latest result: both specified structural mechanisms are falsified by one tiny orbit. No relaxed exchange axiom was introduced after this failure, and no additional brute-force search was run. A different argument would be required to control squared degrees among gauge maximizers.
