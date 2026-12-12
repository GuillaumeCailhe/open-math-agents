# Measured example development

12 December 2026. Base checkout: 37add416de450ee4ea12fd46b305abc66e396413. Published-path validation: Windows, Node 20.10.0; core 6.2.4, CLI 6.2.11, MCP 0.2.4, box 0.1.2. Dependencies were installed in an isolated runtime outside the checkout, with install scripts disabled.

1. Baseline: attach the reviewed component list (42 CCX/1005 CX); test 144 multiplication basis inputs at zero accumulator. This finite test alone is insufficient for a general circuit proof.
2. Added an independent symbolic ANF verifier on all 36 input variables and an independent polynomial-convolution/long-division oracle. All 36 output identities hold; 64 additional concrete nonzero-accumulator cases pass. Negative checks reject wrong modulus, removed CCX, unknown phase vocabulary and aliased gate operands.
3. First real end-to-end run: files-only box build/export, five notes searchable and fetched by MCP, five actual CLI receipt exports/verifications/citations. Image-byte corruption and wrong receipt pin rejected. Host abstained for wrong modulus, missing topics and failed circuit flag.
4. Improved candidate: pin the exact circuit byte digest in the accumulator note and check parsed bytes/digest/identity in the host. New image SHA d122d1e92b7eb27818d92f43f920b908d99896af6e6d597e030c07cbe283742f. Five verified/cited receipts and five topics still pass; five host abstention fixtures pass, including unbound bytes and incomplete receipts. Logical proof coverage remains all 2^36 assignments.
5. During development, a local path error stopped one editing helper and an accidental local variable shadow stopped one runner before querying. Both corrected; those attempts are not counted as passed evaluations. The final complete execution is archived in proof/results.json. Prettier 3.6.2 formatting passed; all nine focused tests passed, and all five archived receipts were reverified and cited after formatting.
6. Best=current iteration 2. No upload, account, hosted model, spending, private scopes, publication, or submission made by this runner. Whole-repository release:check is an integration responsibility and is not represented as run here.

The output report is diagnostic and the proof scope is the attached component. Neither a verified receipt nor an exact component identity demonstrates a benchmark improvement or earns a prize.
