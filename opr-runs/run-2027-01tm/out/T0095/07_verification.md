# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Musolino et al., arXiv:1511.04044 | full_text | error | other (reference gave no authors) | author added; status corrected; statement unchanged |
| C-011 | Liraz and Tessler 2022 | none | could not open | none | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010 (9 sources). The record lookup matched all identifiers except the C-005 author field; it did not match the C-010 title because the record carries markup (compared by hand). The supporting quotation of every opened source was found in the copy held from Phase 4.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 Eq. (1) benchmark, factor | 0.69 mV/um, 48 | 0.689, 47.9 | 2 × 1.72 mV / 5 um; 33 / 0.689 | yes |
| C-03 D2 ratios | 21 and 1.7 | 20.9 and 1.70 | 18/0.86; 8.8/5.17 | yes |
| I-1 imbalance | about 2% | 2.1% | 1/48; Da/mu_a = (kT/q)(n+p)/(n−p) re-derived | yes |
| D-05 beta | 2.1 meV per sqrt(mV/um) | 2.1 (about 2.3 from the end points) | slope 1.24 × 1.72 meV; Fig. 2c re-read | yes |
| D-05 barrier | zero at 2.0, −9 at 33, 15 meV at 47 | 1.97, −9.3, 14.7 | 3 − 2.14 sqrt(E) | yes |
| D-05 textbook beta | 0.24, ratio 9, eps_r 1.3 | 0.240, 8.9, 1.26 | q sqrt(qF/(pi eps0 eps_r)), F = 1 kV/m per mV/um | yes |
| D-07 rms | 0.28 and 0.40 mV/um | 0.28 and 0.40 | unweighted refit of Fig. 3b values | yes |
| E-04 ratio, lower edge | 45, about 6 | 48 read off Fig. 4f; 13/2 = 6.5 | D = r²/(4 tau) = 62 cm²/s | yes |
| E-07 (2/3)EF/kT, dark carriers | 16 to 70 (12 K), 2 to 7 (120 K) | 29 to 138, 2.9 to 13.8 | m* = 0.15 m0, n = 2.5e18 to 2.6e19 cm^-3 | **no, corrected** |
| E-09 | about 3.6, 5.5 at 93 uJ/cm2 | same | Fig. 4f re-read | yes |
| E-10 | mu 2000 to 3400; D/mu about 14 | about 2400 at 93 from read-off slope; 3.4 × 2000/460 = 14.8 | mu = slope × r | yes, within reading error |
| B-10 | about 240% | 239% | (950 − 280)/280 | yes |
| E-06 | 150 K 1.65–2.8; 120 K 0.94–1.17 | same | Fig. 4f re-read | yes |

## 3. Quotations

All 40 claim texts were matched by script: 36 exact, 1 as words only (A-02), 3 not found (B-01, D-07, F-03). All four were compared by hand with the paper text and are verbatim; the differences are a hyphenation, a square-root sign and "counterflow-based" broken across lines.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | In an n-type channel minority holes drift, so Eq. (1) applies | yes, I-1 states the condition | none | — |
| F-01 | Ambipolar transport predicts the opposite fluence trend | yes, in F-01 and I-1 | none | — |
| D-05 | Eb is unknown and the 3 meV estimate rough; a larger Eb keeps a barrier | partly | verdict lowered from Contradicted to Unsupported; severity stays Critical (headline claim, title depends on it) | p. 8, "unknown but a rough theoretical estimate": the data therefore do not exclude a pair, though they do not confirm one |
| C-01 | The statement is explicitly about free carriers with the Einstein relation | yes, Strongest reading | none (C-04 rests on it) | — |
| C-03 | p. 7 gives the five-device range | yes; abstract and conclusion still quote the largest | none | — |
| C-05 | The paper calls the estimate rough | yes; the abstract uses it as support | none | — |
| D-01 | The fitted model reproduces the equal shift | yes | none | — |
| D-03 | p. 10 says the proportionality constant is unknown | yes; the claim still asserts compatibility with the IQE | none | — |
| D-07 | D-06 trend stands regardless of the form | yes, Strongest reading | none | — |
| E-04 | p. 16: the factor-2 prefactor is common-mode and cannot produce the enhancement | yes: a several-fold excess survives, not tenfold at the lower edge | none | — |
| E-07 | p. 4: the ribbons are bulk-insulating | yes (A-03, E-07) | numbers corrected | — |
| E-09 | "This violation" means the tenfold one, which is gone at high fluence | no | answered in E-09 block; unchanged | — |
| E-10 | The TPVM fluence may differ from the Eq. (5) points | yes, Alternatives | none | — |
| B-06 | The tests are in the Supporting Information | yes, Cannot Evaluate | none; Major kept because both SPCM headline claims depend on the exclusion | — |
| F-02 | The paper says only "consistent with" | partly | severity lowered Major to Minor | p. 18 "consistent with an exciton condensate" and the abstract, which stops at "correlated state": no other conclusion rests on it |
| F-03 | Offered as a diagnostic complementing Hall signatures | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 called Contradicted although the inconsistency rests on an estimate the paper calls rough | Unsupported; I-2 retitled and reworded; reply and screening caveat added | group_D, synthesis, claims.json | D-05 | yes |
| 2 | eps_r comparison presented without its screening assumption | caveat added | group_D, synthesis | D-05 | no |
| 3 | Degeneracy ratios miscalculated | 29 to 140 and 3 to 14 | group_E | E-07 | no (strengthens it) |
| 4 | F-02 rated Major | Minor; moved from I-7 to minor points | group_F, synthesis, claims.json | F-02 | severity only |
| 5 | E-09 did not answer the other reading of "this violation" | sentence added | group_E | E-09 | no |
| 6 | E-04 overstated what ref. [14] says about recombination | reworded | group_E | E-04 | no |
| 7 | C-005 reference lacked authors | added; status corrected | citations.json, synthesis Appendix B | D-05 | no |

Final sweep: no source was marked as unsupported, misattributed or nonexistent; the corrected entry is in use in its corrected form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (ref. [28]); only the review's note that it could not be read. No verdict rests on it.
