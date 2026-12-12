# Independent review — GF4096 tower multiplier

Reviewed2026-12-12: gf4096_tensor.py, its sibling arithmetic in gf512_tensor.py, circuit12.json and checks12.json. No author files modified. No package installation or official DQI verifier run.

Reviewed gf4096_tensor.py SHA256: `dd4b8381ad2230d8a6c740f3775c2137dfb5c902ee61abf30d08a5fadeba7c47`. Export circuit12.kmx SHA256: `72bb0b96fc860221784eb70fe89c42de35ad276ff460f1fbfd15ad3dc7d38a1d`. Text-level export check:1318lines,36register appends,3named registers,1236CX and42CCX lines. Official parser acceptance remains untested.

**PASS for the standalone exact multiply-accumulate construction; no full DQI score claim is established.**

## Field correction and primary contract

The competition-author [paper2610.23832v2](https://arxiv.org/pdf/2610.23832), sectionIII.B.2, PDFpage12, equation39, specifies b=12, not9. Its modulus is x^12+x^6+x^4+x+1, hence0x1053 including the leading bit; its polynomial basis is little endian. The corrected source uses exactly this polynomial. The DQI score in sectionIII.B.3 is R(error_bound)*Q^2*T, with syndrome restoration, zero workspace and target sign requirements; a local arithmetic gate reduction is not itself a measured improvement of that score.

## Arithmetic and conjugation

The degree-four tower selection exhausts all monic degree-one and degree-two divisors. A reducible monic quartic must have a factor of degree at most two, so this is sufficient. The returned coefficients[1,0,0,1] mean Y^4+Y^3+1. The earlier cubic no-root test was correctly strengthened for degree four.

The selected theta is a root of the external modulus in that tower field. Its first12powers supply the binary basis map; the asserted4096distinct forward images certify an isomorphism. Both interpolation inputs and outputs pass through this map, so the external basis is preserved.

Seven distinct GF8 points interpolate the degree-at-most-six product of two cubic coefficient polynomials. GF8 multiplication uses six symmetric bilinear products, giving42terms before merging. The diagonal weights correctly compensate the extra diagonal contributions from pairwise-sum products. Merging equal input masks by XORing output vectors preserves the tensor exactly.

Each term adds (a·left)(b·right)*out. All three register blocks are disjoint. The pre-CX gates compute the input parities and apply an invertible output transformation with pivot column out. Its inverse follows the CCX. Thus every term adds the desired output vector to ANY accumulator and restores both inputs. This proves arbitrary-accumulator semantics; testing c=0 and c=4095 alone would not do so. Only CX and CCX occur, so this is an exact phase-free permutation with no scratch qubits.

The remainder/reduction loops need not zero the discarded high coefficients in reduce_poly: later operations only touch lower degrees and the return discards high coefficients. The separate divisor routine does clear the leading coefficient during long division. No reduction-order error was found.

## Evidence and its limits

The144basis-pair comparisons certify the bilinear candidate tensor against ordinary multiplication modulo0x1053. The packed lane convention k=a*4096+b and independent schoolbook bit-sliced expected product cover all2^24operand pairs. Gate simulation checks both input restoration and output for two accumulators, totalling2^25trajectories. I checked these test constructions and the saved zero-failure report; I did not rerun their large packed computation. The termwise conjugation supplies the missing universal accumulator proof.

Saved counts are42CCX,1236CX,36qubits,0scratch. These counts are compatible with the reviewed construction. They are standalone counts, not independently parsed kickmix counts or a full decoder benchmark result.

## Baseline distinction

[Current generic official gen_gf_mul.cc](https://github.com/quantumlib/Qualtran/blob/main/kickmix/src/kickmix/gen/gf_arithmetic/gen_gf_mul.cc) has recurrence P1=1,Pn=2Pceil(n/2)+Pfloor(n/2), hence P3=7,P6=21,P12=63. Its intervening linear maps use CX. Thus42versus63 is a valid comparison with THIS generic generator's uncontrolled degree12 multiplication, at equal external register width.

But [primary DQI paper2510.10967v2](https://arxiv.org/pdf/2510.10967), AppendixC/TableVIII, PDFpage47, already reports51Toffolis and1506CNOTs for degree12 multiplication. The actual competition reference must be inspected before identifying either figure as its installed multiplier cost. Do not call a42/63 ratio a full DQI score gain. Quantum-controlled call sites may add temporary clean registers and controlled-add costs; their wrappers and cleanup must be preserved separately.

## KMX export

[Official textual format](https://github.com/quantumlib/Qualtran/blob/main/docs/kickmix/kickmix_format.md) permits UTF8/ASCII instruction lines, APPEND_TO_REGISTER qi rj, REGISTER rj with quoted name, CX control target, and CCX control control target. Metadata has no state-changing effect. The accompanying standalone circuit12.kmx defines a=q0..q11,b=q12..q23,c=q24..q35 and serializes the reviewed gates. It contains no reset, measurement or phase operation. Do not reset c: it is an arbitrary accumulator.

The standalone a,b,c names are not the complete DQI verifier's named-register contract. The export has not been parsed or simulated by official kickmix here. Remaining work: parser check, actual reference multiplier identification, integration preserving basis/control/cleanup interfaces, and complete authoritative DQI verification/scoring. Eligibility and winner IP terms remain unverified; this review certifies neither prize entitlement nor novelty.
