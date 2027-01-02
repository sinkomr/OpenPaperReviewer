# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Ref. 28, Chem. Eng. J. 500, 157559 (2024) | metadata | could not open | none | stays unverified; no finding rests on it (the publisher refused automated access in Phase 4) |
| C-013 | Correction to ref. 1, doi:10.1038/nature17673 (entry added in this phase) | metadata | could not open (record only) | none | unverified; no finding rests on it |

Valid: C-001 to C-008, C-010, C-011, C-012 (11 sources). Reopened in this phase: C-001, C-004, C-005, C-006, C-011, C-012 (abstracts via OpenAlex, matching the recorded quotations) and C-003 (PubMed Central page: 2.68 at 10 GHz, FAPI-0 made with TFDB and 6FDA, 3.1 GPa). For C-002, C-007, C-008 and C-010 the recorded quotation and URL were kept. Record lookup: 11 of the 12 earlier entries matched; C-003 was flagged only because the reference text had no authors, which were added.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-08 table | η 90.1, 87.8 % at 400, 500 MV/m | about 90.4, 87.8 % | marker centres against the paper's own 90 % dashed line in Fig. 5c | yes, within ±0.7 % |
| E-08 | crossing 400 to 440 MV/m, Ud 3.0 to 3.6 | 404 to 431 MV/m, 3.04 to 3.43 | linear interpolation, η(400) = 90.1 or 91 | yes (3.6 is the generous upper bound) |
| B-01 | 4.2 (200 °C), 4.85 (150 °C), 4.7 (Fig. 5e) | 4.21, 4.85, 4.74 | 2U/(ε0E²); D/(ε0E) | yes |
| B-01 | 12.5 J/cm3 at 644 MV/m | 12.54 | 0.5 ε0 6.83 E² | yes |
| B-01 | bound 5.9; fraction needed 0.40 | 5.94; 0.400 | 4.1/(1-0.31); 1-4.1/6.83 | yes |
| B-02 | Δε 0.02 to 0.1 | 0.024 to 0.095 | N p²/(3ε0kT), N = 8.1e25 m⁻³ | yes |
| A-10 | at most about 2 % of carbonyls | 2.2 % | 9.3 mmol OH / 429 mmol | yes |
| C-03 | 1.5 to 2 standard errors | 1.5 (2L), 2.1 (L) | difference over combined standard errors (5.9, 3.8, 4.7 MV/m) | yes |
| F-04 | 92 % predicted | 91.9 % | 81^(-1/52) | yes |
| C-04 | 28.9 %, 8.8 % | 28.9, 8.8 | (598-425)/598; (706-644)/706 | yes |
| Methods, Topic 3 | impedance/D-E ratio 0.45 to 1.4 | 0.45 to 1.63 | 2.05/4.54; 6.83/4.21 | no; corrected |
| G-01 | "below most points of Fig. 6b" | above 4 of 11 at 3.0, 7 of 11 at 3.6 | count of plotted points | only at the lower value; corrected |

## 3. Quotations

All 61 claim texts were matched mechanically against the paper's plain text: 55 exact. A-05, A-10, E-01, E-02, E-08 and F-05 were checked by hand; each is verbatim, the mismatch coming from a line-break hyphen or a page break.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after rebuilding it from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-08 (Critical) | 4.4 to 4.5 J/cm3 is reached at about 88 %, 2 points under the criterion | partly | none; answered in synthesis I-1. The claim is the value at 90 % or more, the criterion behind Figs. 5d and 6, and no passage states or supports it there | — |
| E-10 | The sentence compares only with pristine FPI; 3L leads at 150 °C | no | verdict lowered (Contradicted to Partially Supported), severity Critical to Major | Sec. 2, the sentence itself ("compared with pristine FPI") and Fig. 5b,c: 3L is top at 150 °C and above FPI at both temperatures, so that narrower statement stands |
| G-01 | "Most" allows some higher works; 9.93 tops Fig. 6a | no | verdict lowered (Contradicted to Partially Supported); severity stays Major | Fig. 6a: the 150 °C point is highest, so the comparison holds there; at 200 °C it is not shown |
| B-01 | Impedance is at 1 kHz and low field; loops differ | yes (flat dispersion, layer bound) | none | — |
| B-02 | The mechanism is a side explanation | no | severity Major to Minor | Abstract and Conclusion attribute the polarization gain to KNbO3; no conclusion rests on the hydroxyl attribution |
| A-10 | The paper says only "may be associated with" hydrogen bonding | no | answered: abstract and conclusion drop the hedge; side-feature argument removed | — |
| A-11 | Tg and modulus rise (Figs. 2f, 3f) | yes | none | — |
| A-18 | Cellulose films clearly outperform FPI | yes | none; activation is still untested | — |
| B-07 | 3L stores more at equal field (Fig. 5c) | yes | none | — |
| C-05 | Higher efficiency of filled films indicates less conduction | no | answered in block; verdict and severity kept | — |
| C-07 | Both quantities rise against pristine FPI | yes | none | — |
| D-04 | The model is declared idealized (Sec. 2) | yes; the abstract states the effect without that limit | none | — |
| E-02 | Ordering holds at every common field | no | severity Major to Minor | Fig. 5c: 3L above L and 2L from 400 to 600 MV/m; 7.76 is in neither abstract nor conclusion |
| E-06 | Efficiency data indirectly show lower loss | yes, under C-05 | none; the described panel is still absent | — |
| E-07 | A single fitted number | no | severity Major to Minor | Sec. 2 is its only appearance; the Conclusion does not use it |
| E-09 | The point is plotted with η about 95 % | yes | none | — |
| G-02 | Both quantities exceed pristine FPI | yes | none | — |
| G-03 | Stiffness data exist (Fig. 3f) | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-10 judged more strictly than its wording allows | Partially Supported, Major | group_E, synthesis, claims.json | E-10 | yes |
| 2 | G-01: a few higher works and the upper reading were taken to refute "most" | Partially Supported; counts of Fig. 6b stated | group_G, synthesis, ref_30, ref_34, ref_47, claims.json | G-01 | yes |
| 3 | Three severities above what the rubric tests give | Minor | group_B, group_E, synthesis, claims.json | B-02, E-02, E-07 | no |
| 4 | A-10 counted the NMR side features as independent evidence; they appear to be spinning sidebands | argument removed; main-line argument kept | group_A, synthesis | A-10 | no |
| 5 | Ref. 34 treated as a comparison source and given "Does not support" | it is cited for Weibull analysis; citation verdict "Could not access" | ref_34, 01_checklist, synthesis, citations.json | G-01 | see 2 |
| 6 | C-003 comparison did not say it is a more rigid polyimide; authors missing | chemistry stated; "unusually low" softened; authors added | group_A, group_C, methods, synthesis, citations.json | A-11, C-06 | no |
| 7 | Impedance/D-E ratio range | 0.45 to 1.6 | methods | B-01 | no |
| 8 | C-011 quotation did not show the comparison of data sets it is cited for; correction notice had no citation entry | quotation extended; C-013 added | citations.json, synthesis | none | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (ref. 28; no finding rests on it) and C-013 (the statement that ref. 1 carries a correction, confirmed from the record only).
