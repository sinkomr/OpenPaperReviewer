# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-018 (18 sources). Records: 18 matches with `verify_citations.py` (titles it could not match because of MathML were read against the record output). Quotations for the arXiv-read sources were matched against the opened PDFs; those for C-011, C-012, C-014 and C-018 against the abstracts fetched again from OpenAlex. The passages behind Major findings and Contradicted verdicts (7 µB, linear and H^0.75 MR, incommensurate order, positive MR at 20 K) were read in the sources. C-013's quotation was replaced with one closer to the statement it supports. The field range attached to C-004's H^0.75 behaviour was wrong in the C-08 block (see Corrections). C-011, C-012, C-014 and C-018 were read as abstracts only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-08, Fig. 4a readings (x = 0, 2 K) | -0.072, -0.011, +0.060 | -0.072, -0.012, +0.060 | read from the embedded panel at 4× | yes |
| C-08 exponent | p ≈ 1.3 | 1.3 | (0.060+0.011)/(-0.011+0.072) = 1.16; (9^1.3-6^1.3)/(6^1.3-3^1.3) = 1.17; p = 2 gives 1.67 | yes |
| C-08, 50 K and 100 K curves (added) | p ≈ 1.3, 1.6 | — | 50 K: (0.077-0.043)/(0.043-0.014) = 1.17; 100 K: (0.036-0.018)/(0.018-0.005) = 1.38 | — |
| A-04 | 1.54, 1.48, 1.50 Å | same | Δz × c from Table 1 | yes |
| B-06 moments | x = 0 ≈ 4.2, x = 0.05 ≈ 6 | same | Fig. 2c | yes |
| B-06 free-ion sum | 5.1 µB | 5.14 | 0.5×7 + 0.5×3.27 | yes |
| B-03 | Nc − Nab = 0.53 | 0.53 | (1/8.9 − 1/15) × 145.7/(4π) | yes |
| C-09 | 0.147, 0.11, 0.132 | same | differences of plotted values | yes |
| D-05 | -40 %, -29 % | -40 %, -30 % | 94/157, 210/300 | yes |
| D-06 | 6 to 48 holes/f.u. | 6.3 to 48 | n × 242 Å^3 | yes |
| D-06 ratio to 100 K values | 50 to several hundred | about 75 to 600 | 2.5e22/0.33e21; 2e23/0.34e21 | no, corrected |
| D-07 | factors 7 to 8 | 7.7, 8 | Fig. 5f,g at 200 K (at 300 K: about 3 and 6, mostly from x = 0) | yes |
| E-08 | rise 0.13 and 0.08; C2 0.005 to 0.028 | 0.132, 0.082; 0.005, 0.029 | Fig. 6a, 6c | yes |

## 3. Quotations

All 49 claim texts were matched mechanically: 40 exact, 7 as words only (symbols or subscripts), 2 not found (B-04, B-10). Both were checked by hand and are verbatim; line-break hyphenation defeated the match. The quotation added to the synthesis from p. 10 was checked against the text. B-06's claim text is a figure-caption phrase and the block judges the plotted values; this is stated in the block.

## 4. Consistency

No mismatch between scrutiny blocks and the synthesis table was found before the changes below. `claims.json` was built from the registry and blocks with `build_claims.py --write` after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | A transposed table entry; the sample fits the series | partly | severity lowered (Major to Minor) | Fig. 2a,b (p. 21): transition and susceptibilities of x = 0.75 lie in order between x = 0.5 and 1, so conclusions stand once Table 1 is corrected |
| A-04 | Loose wording; disorder is declared and no conclusion rests on the size | partly | severity lowered (Major to Minor) | p. 5 and Table 1 state the split-site disorder and positions; the Conclusion (p. 13) claims only unchanged lattice symmetry. The long-range-order argument is judged under B-12 |
| B-06 | Anisotropy and overlap do not depend on the absolute scale; no moment is quoted | partly | severity lowered (Major to Minor) | Fig. 2c (p. 21) and p. 6: the anisotropy conclusion uses curve shape and c/ab ratio, which survive a rescaling |
| B-11 | "Ferromagnetic-like" is hedged and p. 6 says the state is field-stabilized | yes | none: the Abstract still calls it a ground state and so ignores the caveat | — |
| B-12 | Cusps and ZFC/FC splitting persist (Fig. 2a,b) | yes | none | — |
| C-08 | "Nearly" quadratic; a still-varying negative term hides the true exponent | partly | answered with evidence: 50 K curve; orbital MR need not be quadratic | — |
| C-11 | Positive MR in a metal is naturally orbital | yes, I-2 | none: the evidence offered for it (quadratic form) is not there | — |
| D-06 | Linear ρyx; single-band fits at high T are used for YV6Sn6 [C-001] | no | severity lowered (Major to Minor); confidence High to Medium | p. 8 and Fig. 5f (upper): 100 K two-band densities vary about two-fold, so the inference on electronic structure keeps support |
| D-07 | Flat at 300 K for x ≥ 0.05 and similar at 100 K | partly | severity lowered (Major to Minor) | p. 8, Fig. 5f: same as D-06; the sentence is hedged and the Conclusion (p. 13) does not use it |
| D-09 | Offered only as "could", with extrinsic terms and further work noted | no | severity lowered (Major to Minor) | p. 9 states the hedge; Conclusion (p. 13) does not rest on it |
| E-08 | The attribution concerns low-field two-fold, high-field four-fold | yes | answered with evidence: p. 10 says the x = 0 negative MR is isotropic below 1 T | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Six findings rated above what the rubric's tests give | Major to Minor; synthesis problems renumbered I-1 to I-3, the rest moved to Section 4; Section 8 reordered | group_A, group_B, group_D, 06_synthesis | A-01, A-04, B-06, D-06, D-07, D-09 | no (severity) |
| 2 | D-06 omitted the precedent in Pokharel et al. | added; confidence High to Medium | group_D, synthesis, citations.json | D-06 | no |
| 3 | A-01 said the x = 0.75 anisotropy lies between x = 0.5 and 1 (c/ab is 1.7 against 1.2 and 1.5) | replaced with transition and susceptibility ordering | group_A | A-01 | no |
| 4 | H^0.75 behaviour said to run "up to 20 T" | up to 56 T | group_C | C-08 | no |
| 5 | Density ratio "50 to several hundred" | about 75 to 600 | group_D | D-06 | no |
| 6 | C-013 quotation was generic | replaced; C-08 added to its uses | citations.json | C-08, E-08 | no |
| 7 | Citation verification recorded as partial although every source is confirmed | all | synthesis, run.json | — | no |
| 8 | Synthesis said "unphysical" for the single-band values | "not usable as carrier densities" | 06_synthesis | D-06 | no |

Final sweep: no source was marked as an error, so none remains in use. No half-written output from an earlier verification attempt was found (no 07_verification.md or claims.json was present).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-011, C-012, C-014 and C-018 were confirmed from abstracts only.
