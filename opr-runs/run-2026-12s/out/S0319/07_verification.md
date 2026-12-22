# Verification log

Done in a fresh context: yes
Web access: yes (ScienceDirect refused the request for ref. 30; the repository copy of ref. 30 and the HAL search host were blocked by the network and were not pursued further)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Burgemeister and Ammerlaan (1980) | abstract | error | other | patched: "measured calibration" reworded to an indication (vacancy numbers are calculated); type-I result added to D-01 |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-013 (10 sources). Records: the lookup script matched all 11 entries. Abstracts were re-read through OpenAlex; refs. 21, 22, 29 checked against the arXiv texts; C-013 upgraded to full text (relevant passages).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Methods Topic 4, C-03, C-06 | Apd 1.82, 3.92, 9.77, 4.05 e-3 | 1.84, 3.94, 9.79, 4.06 e-3 | Eq. 3, V0 5.67e-30 m3, v 13.3 km/s, 13C and N terms plus vacancies | yes (within 1%) |
| D-01, I-1 | about 4% for cV = cN | 4.2% | 1/(1/26 + 2.4e-21*7.1e17) = 24.90 W/cm/K, against 26 | yes |
| C-06 | 2570 for 30% | 2566 | same with 0.3*7.1e17 | yes |
| D-01, I-1 | about five times N | 5.4 | (1/21 - 1/26)/2.4e-21/7.1e17 | yes |
| C-09 | 3.88; 7.7%; about 28 | 3.88; 7.74%; 27.6 | 0.3*92/7.12; 7.12/92; 0.3*92 | yes |
| A-07 | 7.12 | 7.12 | 9.11/1.28 | yes |
| A-04 | 3.1e-6, 3.6e-3 | 3.13e-6, 3.58e-3 | n/1.76e23 | yes |
| D-02 | about 19% | 19.2% (22% if the curve is read as 2700) | 1 - 2100/2600 | yes, within curve reading |
| Extraction | T^-0.86 | -0.856 | ln(2100/1250)/ln(550/300) | yes |

Figure readings behind Major findings (Figs. 2a-d, 3d, 4a, 4b) were looked at again on crops of 300 dpi or more and agree.

## 3. Quotations

All 33 claim texts were matched against the paper text by script. Not matched or matched only as words: A-06, C-03, C-09 (restored symbols, below) and B-02, C-05, C-06, E-02, A-07 (the latter five compared by hand with the layout text: verbatim apart from line breaks, superscript reference numbers and symbols). The symbols in the texts of A-06, C-03 and C-09 had been garbled by text extraction and were restored from the printed page. E-02, E-03 and E-04 were located on the wrong page (p. 3 or 5 for p. 4).

## 4. Consistency

Before the corrections the draft had no claims.json; it is now built from the registry and the blocks. The synthesis appendix was updated for C-04, C-06, C-08, D-01, D-03, E-02 and E-05.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Critical) | Worded "may"; vacancy number admitted unknown; no mechanism claimed; NV fraction from PL is far below 30% | partly | rating kept; reply added to D-01; confidence High to Medium | p. 14 and p. 20 state the limits, but the abstract and Conclusions still draw the suggestion |
| A-07 | Called semiquantitative and the equal-fraction step stated as an assumption | yes | kept | abstract quotes 7.1-fold without the assumption |
| C-01 | Shortfall also visible against Wei's data in Fig. 4a | no | point added to D-02; C-01 kept, since the model predictions still rest on the unseen fit | — |
| C-04 | The statement is made for Model III's inputs, with -6 then held and cV varied | no | verdict Unsupported to Partially Supported; severity Major to Minor | p. 14 ("does not establish the validity of this concentration assumption") and p. 15 (Models III, IV condition on -6); no conclusion changes once the condition is stated |
| C-05 | Value is attributed to ref. 20 | yes | kept; still unchecked | — |
| C-06 (headline) | The paper says the 30% was calibrated and that Models II and IV both match | no | reply added; kept Major because the first-principles origin is unchecked and the headline rule requires Major for Partially Supported; confidence High to Medium | — |
| C-08 | Hedged sentence; not repeated in abstract or Conclusions | no | severity Major to Minor | abstract and Conclusions (p. 21-22) report only that the temperature dependence is not captured, which C-07 supports |
| C-09 | Within the paper's one-vacancy-per-NV assumption the argument holds | yes | kept | — |
| D-02 | Fig. 4a shows B14 below literature data with more 13C | no | point added; rating kept (attribution still not isolated) | — |
| D-03 | No plotted literature point reaches 19% | no | verdict kept; severity Major to Minor; confidence High to Medium | p. 20: B14 "occupies an unusual region of the plot"; Fig. 4b still shows that with the corrected range |
| E-02 | The claim is restricted to isotope-purified diamond; ref. 2's crystal is not | partly | verdict Partially Supported to Supported; severity Major to none; omission kept as a minor point | p. 4-5: "in highly isotope-purified diamond remains unclear" |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Irradiation study presented as a measured per-vacancy calibration; its type-I result omitted | reworded; result added | group_C, group_D, synthesis, checklist, methods, citations | C-04, C-06, D-01 | no (from this alone) |
| 2 | C-04 judged Unsupported for a statement conditional on its stated inputs; blocked-by C-05 although it did not fail only for that | Partially Supported, Minor; blocked-by removed | group_C, synthesis | C-04 | yes |
| 3 | C-08 severity | Minor | group_C, synthesis | C-08 | no |
| 4 | D-03 severity and confidence | Minor, Medium; moved to minor points | group_D, synthesis | D-03 | no |
| 5 | E-02 judged on an omission rather than on the claim as written | Supported; synthesis I-5 retitled | group_E, synthesis | E-02 | yes |
| 6 | "at or below 2100" for 2130; Wei comparison in Fig. 4a not considered | wording fixed; added | group_D, synthesis | D-01, D-02 | no |
| 7 | Confidence High on abstract-only or contestable bases | Medium | group_C, group_D, group_E, synthesis | C-06, D-01, D-03, E-05 | no |
| 8 | Page numbers and garbled symbols in quotations | corrected | registry, group_C, reference notes, triage | A-06, C-03, C-09, E-02, E-03, E-04 | no |
| 9 | Citation verification recorded as partial although every source relied on was opened | all | run.json, synthesis, citations (C-013) | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits that remain: several sources were read as abstracts only; the S = -6 value in ref. 20 and the β value in ref. 12, which are statements of the paper, could not be checked.
