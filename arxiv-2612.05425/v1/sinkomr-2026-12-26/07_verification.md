# Verification log

Done in a fresh context: yes (separate agent with the phase files, not the reasoning that produced them)
Web access: yes

## 1. Sources

All twelve records already in the table were checked by `verify_citations.py` (12 matches). Recorded quotations of C-001 to C-006, C-008, C-010 to C-012 were found in the downloaded copies; the abstracts for C-007 and C-009 were fetched again from OpenAlex and hold the recorded quotations. The pre-filled statuses were re-set from these checks.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Pécréaux et al. 2004 (ref. 16) | metadata | could not open | — | unverified; not used as evidence |
| C-014 to C-021 | refs. 45, 35, 3, 11, 12, 47, 48, 49 (named in the review, no entry before) | metadata or none | not opened | — | added as unverified; no verdict rests on them |

Valid: C-001 to C-012 (12 sources). Three statements about sources were imprecise and were reworded (section 6, items 9 to 11). C-005, C-006, C-007, C-009 and C-012 were read as abstracts only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-06, I-2 τ | 2×10⁻¹⁰ s (q 0.1), 2×10⁻¹¹ s (q 1); 1×10⁻¹⁰ s | 2.2×10⁻¹⁰, 1.8×10⁻¹¹, 1.2×10⁻¹⁰ s; ratio to 0.25 s about 10⁹ | 4η/(σq+κq³), η = 10⁻³ Pa s | yes |
| A-02 blur | 0.11, 10⁻⁴, 7×10⁻³⁶ | 0.105, 1.2×10⁻⁴, 6.6×10⁻³⁶ | exp(−q²s²), s = 1.5 nm | yes, for an untruncated Gaussian only; S1 gives a 5×5-pixel kernel |
| A-02 Rose | 14–40 nm (32 frames) | 14–42 nm; 2.5–7 nm with one frame | 5/(C√n), 46 e⁻/nm² | yes; frame assumption now bounded |
| B-08 | 0.016 mN/m, 10⁴ times low | 0.0166 mN/m, 1.1×10⁴; 1.7 mN/m at R = 5 nm | κ/R² | yes |
| A-01 PC check | 1.9×10⁻² nm⁻² at q = 1 | 1.8×10⁻²; also 0.22 at q 0.32, 2.9×10⁻⁴ at 4, 6.4×10⁻⁵ at 6, all on the plotted curve | 1/(43.7q²+10.8q⁴) | yes; the data follow Eq. 2 |
| A-01 planar contour | (kBT/2σL)[1/q − 1/√(q²+σ/κ)] | same; limits q⁻¹ and q⁻³ | partial fractions | yes |
| B-02 slopes | PC −1.8, −3.3; Aβ42 −3.1, −2.6; DOPC −2.0, −2.2 | −1.8, −3.3; −3.0, −2.5; −2.0, −2.15 | pixel endpoints on embedded images | yes; but Eq. 2 with PC values predicts about −2.2 and −3.3 over the same windows, which the review had not tested |
| B-05 implied κ | 660 and 220 kBT | about 620–830 and 230 kBT | κ = (1/S − σ'q²)/q⁴, σ' = 30.7 nm⁻² | yes |
| D-01 | b = 0.58 ± 0.15 | 0.57 ± 0.13 (29 points), r = 0.64 | unweighted log-log | yes |
| D-03 | 9 and 0.09 mN/m; b = 0.37 ± 0.16 | 9.3 and 0.087; 0.29 ± 0.14 (28 points) | pure power law; own digitization | yes |
| D-03 range below 40 nm | 13 to 49 mN/m, median 36 | about 9 to 49, median about 35 | digitization | no; corrected |
| C-04 ratios, C-03 dose | 1.6–4.8, 1.1–3.5; fifteenfold | 7.9/4.8 = 1.65, 42.4/12 = 3.5; 7.06/0.46 = 15.3 | Fig. 4, Table S1 | yes |
| E-02 means | about 9 kBT, 215 mN/m | 9.0, 215 | four micelles 51.4–53.5 nm | yes |
| E-05 | five bars equal single points | confirmed by eye against Figs. 2, 5, 6 | — | yes |
| A-03, E-03 | 2000-fold; 60% | 6000/3; 95/60 = 1.58 | — | yes |

## 3. Quotations

All 42 claim texts were matched against the paper text with `build_claims.py --paper`: 40 exact. C-03 matched as words only (a page break falls inside the sentence) and A-09 was not matched (line-break hyphen in "low-electron-dose"); both were checked by hand and are verbatim.

## 4. Consistency

No difference between blocks and synthesis table was found before the changes. After the changes the appendix table was rewritten from the blocks and `claims.json` was built from registry and blocks. Group summary counts for B, D and E were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Eq. 2 fits the PC data closely | no | answered with evidence (fit quality does not make it the contour spectrum) | — |
| A-02 | The kernel is 5×5, and the frame count may be far below 32 | no | answered: caveat added; dose bound holds with one frame | — |
| A-06, F-01 | Motion in liquid cells is much slower than in bulk | partly | answered in A-06; the paper neither invokes nor measures it | — |
| B-02 | The PC segments are the crossover form of Eq. 2 | no | verdict lowered (Contradicted to Unsupported), severity Critical to Major, confidence Medium | Fig. 2B (p.6): data and dashed curve follow Eq. 2 with the Fig. 2C–D means. B-02 is not a headline claim; no asymptotic −4 is shown and Figs. 3C, S4b do not follow the pattern, so the validation must be narrowed, not dropped from this finding alone |
| B-03 | 10.8 ± 2.3 overlaps 11–16 | no | verdict lowered (Contradicted to Partially Supported); Minor kept | Fig. 2C (p.6): mean 10.79 ± 2.26 kBT |
| B-07 | The sentence only says the values are higher than in free bilayers, and calls σ "apparent" | partly | verdict lowered (Contradicted to Partially Supported); Major kept | p.5: the comparison itself holds; the values still cannot be tensions of intact liposomes |
| B-08 | Confinement supplies the rest | partly | verdict lowered (Contradicted to Unsupported); Major kept | p.5 (first mechanism, unquantified): it can be neither confirmed nor excluded from what was opened |
| C-04 | "Independent" means present at all sizes | no | answered in C-04; confidence High to Medium | — |
| D-05 | The paper says these data are too few to fit | partly | verdict lowered (Contradicted to Partially Supported), severity Major to Minor | p.11: "insufficient for reliable power-law fitting" and "cannot establish a shared mechanistic origin"; no other conclusion rests on the Aβ40 half |
| E-01 | The sentence concerns ~52 nm only | no | answered: particles near 52 nm also exceed 10 kBT | — |
| E-02 | The plotted particles are at the stated size | partly | answered: the micelle nearest 52 nm is not the one plotted; wording on σ changed from reversal to tie | — |
| E-04, E-03 | Over all of Fig. 6 tau averages highest, and Aβ40 exceeds Aβ42 | no | answered in the blocks and synthesis; verdicts kept (tension not established); E-04 now blocked by A-01, A-06, confidence Medium | — |
| E-06 | Aβ42 and tau do rise | partly | verdict lowered (Contradicted to Partially Supported); Major kept | Figs. S2a–b, S3a–b: both rise; Aβ40 (S2c, S3c) does not, so the sentence must be narrowed |
| A-04, A-07, A-08, A-10, B-01, B-04, B-05, B-06, C-01, C-02, C-03, D-01, D-02, D-03, D-04, D-06, D-07, E-05, F-02 | Fit offsets, example thickness map, published protocols, literature agreement and similar | yes, or covered by the block's alternatives | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fitted slopes were held against −2/−4 without testing the crossover form | B-02 re-judged; I-1, summary, B-01, C-01 reworded | group_B, group_C, synthesis | B-02, B-01, C-01 | B-02 yes |
| 2 | Blur estimate ignored the stated 5×5-pixel kernel; Rose estimate hung on an assumed frame count | Caveat and one-frame bound added | group_A, 05_methods, synthesis | A-02 | no |
| 3 | Three verdicts harsher than the text supports | B-03, B-07, B-08 lowered | group_B, synthesis | B-03, B-07, B-08 | yes |
| 4 | D-05 and E-06 judged Contradicted although part holds | Partially Supported | group_D, group_E, synthesis | D-05, E-06 | yes |
| 5 | Aβ42 σ range below 40 nm wrong | 9 to 49 mN/m | group_D | D-03 | no |
| 6 | E-03, E-04 omitted the all-particle averages that favour the paper | Added | group_E, synthesis | E-03, E-04 | no |
| 7 | E-01 did not address the ~52 nm restriction; E-02 overstated the σ reversal | Reworded | group_E, synthesis | E-01, E-02 | no |
| 8 | C-04 confidence | Medium | group_C, synthesis | C-04 | no |
| 9 | Faizi 2020's statement on accuracy of spherical harmonics concerns decay rates, not contour spectra | Reworded | group_A | A-04 | no |
| 10 | Olbrich lysis tensions misstated ("3 to 5 with two cis double bonds") | About 5 with two, 3 for diC18:3 | group_B | B-07 | no |
| 11 | Quotations for C-001 and C-008 did not show what the source is cited for as well as they could | Replaced with better verbatim quotations | citations.json | — | no |
| 12 | Sources named in the review had no entry | C-013 to C-021 added | citations.json, synthesis, ref_16 | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 to C-021. None carries a verdict; they are named only as not opened (A-01, B-08, C-02, C-05, D-02, F-03). The remark on slow motion in liquid cells (A-06) and the composition of soy PC, the Rose criterion and the Gaussian transfer function are from background knowledge, not opened sources.
