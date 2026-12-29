# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (verify_citations.py): 20 of 20 records match. The recorded quotations of the 19 sources that were opened were found mechanically in the copies read. One source could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-016 | Lévy, Sheikin and Huxley (2007) | metadata | could not open | — | stays unverified; F-07 rests also on the plotted data and C-017 |

Valid: C-001 to C-015 and C-017 to C-020 (19 sources), as arXiv versions. C-010 now also supports a statement in F-03, with a longer quotation.

## 2. Numbers

Figures were re-rendered at 400–600 dpi and each panel's axis was calibrated on its own ticks.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, Fig. 4(c) highest point | 16.3 T | 14.1 T | 0–30 T axis, ticks every 5 T, about 20.9 px/T at 600 dpi: (720−426)/20.93 (crop pixels) | no |
| B-01, Fig. 4(d,e) highest point | 17.1 T | 14.8 T | (720−411)/20.93 | no |
| E-01, low-temperature SC1 fields | 7.2, 8.4, 6.3, 3.7 T | 7.3, 7.3, 5.4, 3.3 T | (b) 18 px/T; (c–e) 20.93 px/T | no |
| E-02, c-axis chord slopes | 6, 8, 10, 40 T/K | about 5, 7, 9, 30 T/K | 2 T divided by the temperature interval | roughly; trend unchanged |
| E-04, shading at T → 0 | up to 27 T | 17, 21, 23 T in (c–e) | same scale | no |
| D-03, Fig. 3 highest points | about 14.6 T | 14.7 T | 0–35 T axis in all five panels, 18 px/T | yes |
| D-03, Hm lines | 34.5, 30, 28, 26, 13 T | the same | same scale | yes |
| D-03, Fig. 3(e) points above Tc | "some red points above Tc" | one point (3.0 K) above Tc ≈ 2.89 K; two (2.5, 3.0 K) outside the shading | marker positions | in part; reworded |
| D-04, Ref. [16] Fig. 1(b) Hm at 0.67, 1.19 GPa | 24, 15–16 T | 24–25, 13–14 T | 15.1 px/T; dashed guide and points | no at 1.19 GPa |

## 3. Quotations

All 39 claim texts were matched against the paper's text by build_claims.py: 38 exactly, C-01 as words only (symbols and spacing; not a Major finding), none missing. No text addressed to a reviewer was found.

## 4. Consistency

claims.json was rebuilt from the registry and the blocks. No disagreement remains between blocks, synthesis table and claims.json.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 (was Major) | The 15 T limit is stated, Hm is sourced, lines are called guides, high-field behaviour is cited | no | severity lowered to Minor | p. 2 "at high fields up to 15 T"; Fig. 3 caption; p. 3, Refs. [4, 12]. The paper's conclusions rest on plotted points and cited work; a label on the shading leaves them all standing |
| F-01 (was Major) | The points are calorimetry; the limit, the replot and the Hm source are all stated | no | verdict raised to Supported; blocked-by removed; the shading is counted once, under D-03 | p. 2; Fig. 2 and Fig. 3 captions. No conclusion rests on the shaded regions |
| F-03 (Major) | Established work [12, 19] links the field response to fluctuations, and p. 4 also names electronic-state changes | no | answered with evidence (C-010); Major kept | — the abstract's "arising from complex fluctuations" still has to be weakened for these pressure diagrams |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Figs. 4(c–e) were read on the 0–35 T axis of panels (a,b); their axis is 0–30 T, so no point exceeds 15 T | B-01 Contradicted/Minor → Supported; values corrected | 00, 03 (B, E, F), 05, 06, claims.json | B-01, E-01, E-02, E-03, E-04, F-02 | yes: B-01; E-04 confidence High → Medium |
| 2 | Severity of D-03 above what the rubric's tests give | Major → Minor | 03 D, 06, claims.json | D-03 | severity only |
| 3 | F-01 duplicated D-03 on limits the paper states | Partially Supported/Major → Supported, Medium | 03 F, 06, claims.json | F-01 | yes |
| 4 | Ref. [16] Hm at 1.19 GPa misread; drawn lines agree within about 2 T | D-04 Partially Supported/Minor → Supported | 03 D, 04 ref_16, 06, claims.json | D-04 | yes |
| 5 | Fig. 3(e) statement was broader than the points show | reworded | 03 D, 06 | D-03 | no |
| 6 | F-03 did not address the cited ambient-pressure attribution to fluctuations | defence added | 03 F, 06, citations.json | F-03 | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining use of the misread Fig. 4 values outside this log.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-016 (Ref. [21]); the F-07 statement that the URhGe high-field data are as Ref. [21] reports. No Major finding rests on it.
