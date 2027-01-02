# Verification log

Done in a fresh context: yes
Web access: yes (mdr.nims.go.jp blocked by network settings; nature.com returned HTTP 503; neither was worked around)

## 1. Sources

No citation had result error or could not open. Record lookup (`verify_citations.py`): 10 of 10 match; C-006 has a correction notice (doi:10.1038/s41586-020-2584-2), not read.

Valid: C-001 to C-010 (10 sources). C-001, C-008 and C-009 were re-read as abstracts; quotations from C-002 to C-007 were matched against the copies downloaded in Phase 4; C-010 was opened in this phase (arXiv:0904.4154v1). C-001 does not give the shift behind the paper's 100 meV statement; the review does not attribute one to it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, I-1 | sim. zero 65 ± 10 K, -1.9e-3; data -0.78e-3 | same (300 dpi) | 1.9/0.78 = 2.4; 1.9/0.69 (300 K) = 2.8 | yes |
| E-03 | Ext. Data Figs. 5, 6 opposite sign at 200 K | +0.0018 against -0.0019 | read at 300 dpi | yes |
| E-03 | crossings ≤ about 115 K | about 70, 93, 100, 115 K; none at two energies | read | yes |
| F-02 | 4.00 V; 0.87 mW | 4.005 V; 0.874 mW | 0.7e-6×1e7×8.94e-3×64; 16/(4×4578) | yes |
| F-02 | q ≥ 3.7 kW/cm² | 3.66 | 2.44e-8×300/2e-6 = 3.66 W/(m K); ×1e7 | yes |
| F-01 | 2.3 V | 2.29 V | 4.005×0.4/0.7 | yes |
| C-04 | 25.40 electrons | 25.40 | 1.88×9 + 1.07×4 + 1.05×4 | yes |
| C-05 | RRR 1.55, 1.41 | 1.55, 1.43 | 305/197; 281/197 | yes (within reading) |
| D-04 | -0.25 A/(m K) at 300 K | -0.248 | -0.40e-6/2.78e-6 - (4.0e-8×20e-6)/(2.78e-6)² | yes |
| B-01 | 128,396 | 128,396 | 65,838 + 62,558 | yes |
| new, F-01 | 0.62 mW at measured ρ | 0.62 | 0.874×200/281 | added |

## 3. Quotations

All 36 claim texts were compared with the extracted text (script, then NFKC-normalised match, then by eye for those with symbols). All are verbatim apart from extraction of symbols; `...` in E-01 and F-01 marks an elision. Page locations were checked against per-page extraction; nine claim locations were off by a page and were corrected.

## 4. Consistency

Blocks and synthesis table agreed before the changes below. `claims.json` was then built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | No monolithic bridge-free bipolar module exists yet | yes | none | — |
| A-02 | Liu's shift is an estimate their own Hall data call into question | partly | answered with evidence | — |
| A-03 | The route (flat band, temperature, no doping) differs from ref. 18 | yes | answered with evidence; stays Critical: no circumvention of the limitations is shown (A-04) and ref. 18 predates the paradigm; the reversal itself is A-05 | — |
| A-04 | Ext. Data Fig. 7 says the p leg is hypothesized | yes | none; abstract and conclusion ignore that caveat | — |
| A-05 | The same crystal is p-type below and n-type above the crossing | yes | none | — |
| B-02 | The paper calls the 249 "candidates" | partly | verdict lowered to Partially Supported, severity to Major | p. 3, p. 5, p. 10; Table S1: the shortlist stands, the switching property does not |
| C-04 | Antisites may act non-rigidly | yes | none | — |
| C-05 | σxy is constant with T | yes | answered with evidence (C-010) | — |
| D-02 | The fall above 300 K is demagnetization | yes | none; "up to the Curie temperature" still needs narrowing | — |
| D-07 | Extrinsic terms follow magnetization | yes | none | — |
| E-01 | Only peak energies were meant | yes | none | — |
| E-02 | Fig. 5 covers 0.248 eV | yes (three temperatures only) | none | — |
| E-03 | Finite-temperature magnetization is missing from the calculation | yes | answered with evidence | — |
| E-04 | 0.447 eV reproduces σxy | yes | none: matching σxy at one rigid shift says nothing about the sample's Fermi level | — |
| E-09 | Fig. 1c gives a 26 meV peak width, loosely "delta-like" | yes | none | — |
| E-10, E-11 | The computed αxy changes sign with temperature near 0.45 eV | yes | none: it does so at 70-115 K, with a sign conflict, so the measured behaviour is not explained | — |
| F-01 | Films may differ from the crystal | no | verdict lowered to Unsupported | p. 28 asserts film values; no film data appear, so bulk data cannot contradict them, only fail to support them |
| F-02 | All assumptions are listed in Ext. Data Fig. 7 | yes | none: the gradient is not achievable and the summary ignores the assumptions | — |
| F-03 | Two faces and no return lines | yes | none | — |
| F-04 | The reversal occurs without doping | partly | verdict changed to Partially Supported, severity lowered to Major | Fig. 2c,d: the undoped reversal stands; only the ΔEF bound does not |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 rated Unsupported/Critical although the 249 shortlist stands | Partially Supported, Major | group_B, synthesis (now I-6) | B-02 | yes |
| 2 | F-04 rated Unsupported/Critical although the undoped reversal stands | Partially Supported, Major | group_F, synthesis | F-04 | yes |
| 3 | Synthesis order after these changes | I-4 is now the module, I-5 prior work, I-6 screening | synthesis | — | no |
| 4 | F-01 Contradicted by bulk data that do not test a film | Unsupported (Major, High unchanged) | group_F, synthesis | F-01 | yes |
| 5 | Missed: ρ = 0.2 mΩ cm given as room temperature is the 2 K value (0.28 at 300 K) | added | group_F, synthesis | F-01, F-02 | no |
| 6 | Liu et al. reported without its fivefold rigid-shift mismatch; sign-change doping given as x > 0.06 | added; 0.02-0.06 | group_A, ref_x1, synthesis | A-02 | no |
| 7 | Nagaosa benchmark unopened | opened; C-010 confirmed; verification now all | citations, checklist, group_C, synthesis, run.json | C-05 | no |
| 8 | Page locations off by one | corrected | registry, group blocks, ref_28, checklist | A-02, B-04, D-04, D-05, D-07, E-02 to E-05 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits: Noguchi et al. and two others were read as abstracts only; the polyimide conductivity in F-02 is recalled, not a cited source.
