# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001 to C-016 (16 sources). The record lookup reported three mismatches: C-008 and C-009 (the reference text gave no year) and C-014 (transliterated author name). The reference texts were completed; the sources and statements were right.

Sources behind Major and Contradicted findings (C-008, C-009, C-010) were reopened in the copies Phase 4 read, and the quotations and attached statements hold. Crossref lists a correction to C-010 (2023-10-16); its content was not found, and the review uses the preprint.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-1: tilt needed for 1.9–4.5 mT | 0.3–0.7° | 0.7–1.7° at 0.3 mJ/m²; 0.14–0.34° at 1.5 | tan θ = B_EB M_s t / J; M_s t = 1.96e-3 A | no: corrected |
| B-02: tilt needed for 20 mT | about 1° at 2 mJ/m² | 1.12° | 0.020 × 1.96e-3 / 2e-3 = 0.0196 rad | yes |
| C-02: mean, standard deviation | −1.2, 0.5 mT | −1.20, 0.54 | sum of ten points −12.0 | yes |
| C-02: χ² about the mean, σ = 1 mT | about 2.4 | 2.6 | sum of squared deviations | no: corrected |
| E-01: negative value against maximum | 3% | 3% | 0.08 / 2.6 | yes |
| F-04: shifts | +1.7, +3.3, −11, −3.5 mT | same within reading error | (−2.7+6.0)/2; (−1.3+7.8)/2; zero crossings | yes |
| F-04: hard-axis half-width | 47 against 15–20 mT | 47 against about 20 | Fig. 8(d) not saturated at −20 mT | no: corrected |
| I-4: hard-axis over easy-axis shift | about six | 6.5 | 11 / 1.7 | yes |
| D-06: loop centre of Fig. 5(b) | +20 mT | +20 | (−25 + 65)/2 | yes |

Values read from Figs. 4–8 were checked on 300–350 dpi renders. The figure `figures/fig7_vs_fig8.jpg` had cut off the upper half of Fig. 8(a)–(c); it was rebuilt.

## 3. Quotations

All 32 claim texts were matched against the paper's text: 30 exact, two (A-06, D-04) as words only, where a page break splits the sentence; both were read by hand and are verbatim. The short quotations in the Major and Contradicted blocks were checked against the paper.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after rebuilding.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The bottom Co is grown before the Ir and its wedge lies along y, so a tilt toward x is not expected | no | answered in the block: uncertain, not excluded; Major kept | — |
| C-02 | The points vary smoothly, so the bars overstate the noise and a second lobe is real | no | answered in the block; confidence High to Medium; Major kept | — |
| C-03 | DFT and other spacers support a damped oscillation | partly | confidence High to Medium; Major kept | — |
| C-04 | Simulations show the sign follows D | yes, D-05 | none | — |
| D-05 | The statement is scoped to the simulations | yes: the Conclusions use it to attribute the measured bias | none | — |
| E-01 | The claim is only qualitative and the simplified geometry is stated (p. 9) | yes: the only negative value is marginal and elsewhere | none | — |
| F-02 | Reversal ties the effect to the bottom layer | yes, F-02 | none | — |
| F-03 | The Co wedge along y allows D_x | yes, F-03 | wording on the hard-axis reversal corrected | — |
| F-04 | Parameters are effective (p. 9) and shapes agree | partly | answered in the block: the abstract's "account for the loop shifts" holds only for signs; Major kept | — |
| F-05 | The paper says "most likely", and no headline statement uses it | no | severity lowered, Major to Minor | p. 12 ("most likely"); Conclusions p. 13 ("may also be explained by"): the abstract and Conclusions carry only the simulated possibility (F-06, Supported) |
| D-03 (Contradicted) | The formula is offered as a qualitative picture, and its direction is right | no | verdict lowered to Partially Supported | p. 7 ("can be qualitatively understood"): enhancement for J < 0 and reduction for J > 0 relative to B_D match Fig. 4(d) |
| D-04 (Contradicted) | The layers are held perpendicular by larger anisotropy terms | no | verdict lowered to Partially Supported | p. 6: K_z^top = −10 and K_z^bot = 3 µeV exceed every J swept; only K_x^top = 0.5 µeV does not |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Tilt range did not follow from the stated J range | recomputed | group B, synthesis, methods | B-02 | no |
| 2 | Said no reversal test of the hard-axis shift is reported; the supplement's Fig. S5 includes hard-axis loops | says the figure is missing and the text does not give the result | group F, synthesis, methods | F-03 | no |
| 3 | Figure cut off Fig. 8(a)–(c) | rebuilt | figures | F-04 | no |
| 4 | D-03 and D-04 overstated | lowered as above; group counts updated | group D, synthesis | D-03, D-04 | yes |
| 5 | F-05 rated Major | Minor; moved from main problems to minor points | group F, synthesis | F-05 | severity only |
| 6 | Confidence too high for a judgement experts might weigh differently | Medium | group C, synthesis | C-02, C-03 | no |
| 7 | χ² and simulated half-width slightly off | corrected | groups C, F, synthesis | C-02, F-04 | no |
| 8 | C-010 and others described as brought in by the review, though the paper cites it as [19]; its correction notice not recorded | corrected and noted; reference [19]'s author name added as a cosmetic point | synthesis, registry, checklist, reference file, citations | — | no |
| 9 | Citation verification said partial although every source is confirmed | all | synthesis, run.json | — | no |
| 10 | Unclear wording on the DFT procedure's origin | reworded | group E | E-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several are confirmed from abstracts only, and what [20] and [22]–[24] show beyond their abstracts remains unjudged (C-06, C-07).
