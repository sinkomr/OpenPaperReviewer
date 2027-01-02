# Verification log

Done in a fresh context: yes
Web access: yes (limited to some hosts)

## 1. Sources

Cited works were checked against the copies kept from Phase 4 (arXiv PDFs and their text). Records: the lookup script matched all seven; C-001 first showed a year mismatch because the reference string carried the journal year, and the string was reworded.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Wang et al. 2022 | full_text | error | unsupported | Rayleigh speed of 5.5 m/s was not stated there (it gives a shear wave speed of 5.9 m/s); cite C-004 instead (E-02, I-1) |
| C-004 | Li et al. 2023 | full_text | error | unsupported | no DIC predictor in it; C-11 literature rewritten, DIC step attributed to C-005 |

Valid: C-001, C-002, C-005, C-006, C-007 (5 sources). C-006 ([51]): recorded access lowered from full_text to abstract. The abstract was confirmed here through a fetch tool that returns short quotations only; the body was never read whole. The direct page serves a challenge page and the Europe PMC full-text request returned an error.

[17] and [18] are named in F-01 as not opened; the review relies on neither, so they have no table entry. The remark on [7] ("van Doorn") was confirmed against the Crossref record.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06 | 20/35 = 0.57; E/3 = 35.2 kPa | 0.571; 35.2 | 105.6/3 | yes |
| E-04, I-3 | 0.28, 0.97, 1.6 kPa noise in W | 0.278, 0.972, 1.62 | 20 kPa x 0.0139, 0.0486, 0.081 | yes |
| E-04 | W = mu (det F - 1) + O(H^2) | same | tr(FF^T) - 3 = 2 tr H + H:H | yes |
| E-02, I-1 | 2 cm/s, 0.4 % of 5.5 m/s | 0.02 m/s, 0.36 % | 2 mm / (5 x 20 ms) | yes |
| C-02, I-6 | slopes 0.956, 1.002, 0.962; largest 10-11 um | 0.952, 0.992, 0.965; 11 um | own reading of Fig. 5b, least squares | yes, within reading error |
| B-08 | ratio 1.16 | 1.156 | 26.4 / (20 x (1.555 - 1/1.555^2)) | yes |
| C-06, C-12 | 1.1e4 /mm^3, 70 um, 0.4 | 1.11e4, 69 um, 0.38 | 11950 / (2.1 x 1.6 x 0.32 mm^3); 15 neighbours; 10/26 | yes |
| C-08, C-09 | PL z 0.064 to 0.047-0.051; counts 15576, 11302, 23897 | same | Figs. 13, 14 | yes |
| B-03, A-03 | 31 uN; 80 slices, 320 um | same | 0.0003 x 0.104; 4000/50, x 4 um | yes |
| C-03, E-04 | colour bars 400 um and about 12 kJ/m^3 | same | Fig. 8 | yes |

## 3. Quotations

All 38 claim texts were matched mechanically against the paper's text: 35 exact, 2 as words only (B-08, C-02: symbols), 1 not found (C-07). C-07 was checked by hand (App. E, p. 17): the text matches, broken by a line-end hyphen. No Critical or Major claim failed the match. Source quotations in the citations table were located in the kept texts, except C-006 (fetch tool, abstract).

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; the synthesis table was updated for E-02 (verdict) and C-01 (confidence). No other differences were found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | 20 ms volumes are plainly faster than confocal or tomography | partly | answered with evidence; Major kept (no timed dynamic result, field of view or voxel size) | — |
| B-05 | 10 of 11 tests follow the line with an independent modulus | yes | none | — |
| B-06 | the modulus was measured independently; the gel sits in a solvent | yes (measurement not described) | added the 30 kPa estimate of [46], which narrows the gap | — |
| B-07 | Fig. 6a gives the local displacement field | yes (no stretch extracted) | none | — |
| C-01 | Sec. 3.2 already calls the result a lower bound | no | answered; confidence High to Medium, Major kept | — |
| D-02 | App. F states the linear-motion assumption; Eq. 12 is standard | partly | answered; Major kept (the lack of a test is not stated and E-01 depends on it); experts might rate it Minor | — |
| E-01 | Sec. 3.3 and Fig. 4 describe continuous recording | yes (no times, speed or deformation field) | none | — |
| E-02 | time-ordered continuous scans are what Sec. 2.4 and Fig. 4 show | no | verdict lowered, Unsupported to Partially Supported; Major kept | Sec. 2.4 and Fig. 4: back-to-back volumes recorded as a function of time, so that part of the sentence holds; resolving rapid evolution is still not shown |
| E-03 | simultaneous recording (Sec. 2.1); gauge presumably held during propagation | no | answered; Major kept (no value reported) | — |
| E-04 | near-tip W is well above the static noise floor | yes | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Rayleigh speed attributed to C-003 | cited to C-004, marked as an estimate from the pure gel | group_E, synthesis, ref_30, ref_46, citations | E-02 | no |
| 2 | DIC predictor attributed to C-004 | C-005 for DIC, C-004 for velocity-based prediction | group_C, ref_46, ref_48, citations | C-11 | no |
| 3 | "Cited works give about 35 kPa" left out the about 30 kPa estimate in [46] | "about 30 to 35 kPa" | group_B, synthesis, methods, citations | B-05, B-06 | no |
| 4 | [51] recorded as full text | abstract; quotation and description limited accordingly | citations, ref_51, group_C, methods, synthesis | C-01, C-06, C-12 | no |
| 5 | [34] called "slower" without a stated rate | "quasi-static, stepwise" | group_A | A-01 | no |
| 6 | Defence pass | replies added; E-02 verdict, C-01 confidence | group_A, C, D, E, synthesis | A-02, C-01, D-02, E-02, E-03 | E-02 |

Final sweep: after corrections, a search of every phase file found no remaining use of a source for a statement marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none unverified. Limits: published versions were not opened except for [51]; [51] counts at abstract level only; [17] and [18] were not opened (F-01, Low confidence). Figs. 7a and 11 to 15 were not all re-read; the error pattern described in C-04 was not checked again.
