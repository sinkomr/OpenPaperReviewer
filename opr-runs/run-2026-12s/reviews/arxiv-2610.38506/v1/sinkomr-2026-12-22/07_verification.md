# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Daimon et al., Nat. Commun. 7, 13754 | full_text (relevant passages) | error | unsupported | patched: kept for lock-in imaging of current-induced temperature modulation; removed as a benchmark for background level and lock-in settings |
| C-007 | Author Correction to ref. 9, Nature 584, E37 | metadata | could not open beyond the record | none | added to the table (it was cited without an entry); marked unverified in the synthesis |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). C-001 (ref. 25) was opened in full and Figs. 2 and 6 and the transverse-thermopower section checked. The record lookup flags only C-001, for online year 2025 against volume year 2026. Two statements attached to C-006 or to no source were reworded as the reviewer's judgement: the "vanishing-effect control" in methods Topic 5 and checklist items P-8 and P-9. Record lookups of the paper's own references (phase 1) were not repeated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, frame corners | 3 A: left +0.07 to +0.13, right -0.15 to -0.20 K (included clip boxes) | left +0.066, -0.049; right -0.147, -0.203 K | mean of 0.4 x (R - B)/255 in corner boxes of the embedded images | no; corrected |
| C-03, 0.6 A | left -0.03 to -0.06, right +0.10 to +0.21 K | left -0.030, +0.016; right +0.189, +0.211 K | same | no; corrected |
| C-03, 1.2 and 1.8 A | large areas uniformly positive | holds at 1.8 A only | same | no; corrected |
| Synthesis, left-right difference at 3 A | about 0.3 K | about 0.2 K in corners (0.30 K only between clip boxes) | mean right minus mean left | no; corrected |
| C-03, top-bottom background at 3 A | 0.06 to 0.12 K | 0.056, 0.115 K | top minus bottom corners | yes |
| C-04, background gradient | -0.08 K/mm, -0.05 K at 0.54 mm | corners -0.05 K/mm, -0.03 K; clips -0.10 K/mm, -0.05 K | scale about 74 image px per mm; 0.18 K over 265 px, 0.30 K over 230 px | in part; both now given |
| C-04 refit | about twice the errors, R^2 0.954 | (-0.1066, 0.1716), se 0.0064, C se 0.0045, angle 121.8, R^2 0.954 | least squares on 51 vector markers | yes |
| B-01, B-02 refit | (10.09, -20.75), -64.1 deg, R^2 0.951 | same; fit RMSE 4.11 | least squares on 56 points; 28 pairs, largest sum 0.17 uV/mm | yes (RMS now given as 4.1) |
| B-02, lead-corrected angle | near -76 deg | -76.3 deg | atan2(-21.29, 10.18 - 2 x 2.5) | yes |
| B-04 | S_aa 7.1, S_cc -10.0 | 7.06, -10.01; (5.87, -11.20) at delta -2 | Eqs. 3-4 with gradient 2.5 K/mm | yes |
| D-05 | residuals and RMSE doubled | line RMSE 0.027, panel 0.054 K | line through origin, slope 0.114 K/A | yes |
| D-04 | intercept -0.057 K; 1.8 A point 0.8 K high | -0.057 K, slope 0.140; 0.81 K | free line; fit of I^2 | yes |
| E-01 estimate | 330, 160, 65 K/m; image 320 | 319, 159, 64; 319 K/m | Pi I/(kappa w t); 0.172 K / 0.54 mm; kappa 70 and 122 from ref. 25 Fig. 2b | yes |
| C-07 ratio | near 0.4 | 4.3/10 = 0.43 | (1.8 + 2.5)/10; copper value recalled | yes |
| D-03 | factor about five | 6.4 / 1.25 = 5.1 | ROI value over FEM colour reading | yes |

## 3. Quotations

All 25 claim texts were matched against the paper's text: 22 exact. A-04, B-05 and C-06 were checked by hand; they differ only by hyphenation and line breaks. The quoted caption phrase "low-contact-resistance copper clips" is verbatim. Source quotations in `citations.json` were matched against the text or abstract opened.

## 4. Consistency

No claim differed between its scrutiny block, the synthesis table and `claims.json` before the changes; `claims.json` was rebuilt from the blocks after them. The group C summary counts were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (was Contradicted, Major) | Noise means non-signal; the variations are small beside the contrast, the clips are excluded, and the ROI half-difference removes a uniform offset. | no | verdict lowered to Partially Supported; severity lowered to Minor | Figs. 4c-e and the ROI definition ΔT = (ΔTh − ΔTc)/2 (p. 4): the transverse contrast is top-bottom and much larger than the top-bottom background at high current, so C-01, C-05 and E-01 stand. It does not answer the 0.6 A case, which the narrower verdict keeps. |
| C-07 (was Major) | The interface term acts along the current and cannot make a top-bottom contrast; the full FEM with interfaces reproduces the image. | in part, in C-05 | severity lowered to Minor | Figs. 3b and 3c and p. 3 ("Opposite temperature modulations appear near the upper and lower edges"): the headline claims rest on the contrast across the current, so every conclusion stands. The claim itself stays Cannot Evaluate. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Off-crystal values included clip regions, which the claim excludes, and misdescribed some corners | recomputed from corners only | group_C, synthesis | C-03 | yes: Contradicted to Partially Supported; Major to Minor |
| 2 | Severity of C-07 did not meet the rubric test for Major | lowered | group_C, synthesis | C-07 | severity only, Major to Minor |
| 3 | C-008 cited for a benchmark it does not state | attributions removed | group_C, 05_methods, 01_checklist, citations | C-01, C-03 | no further change |
| 4 | Vanishing-effect control attributed to C-006 | marked as reviewer's judgement | 05_methods | none | no |
| 5 | Background gradient estimate rested on clip regions | corner estimate added | group_C | C-04 | no |
| 6 | Ref. 9 correction cited without a table entry | C-007 added, unverified | citations, synthesis | none | no |
| 7 | Fit RMS given as 4.2 for the refit | 4.1 | group_B | B-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the removed statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref. 9 carries a publisher correction; record only, background, no claim depends on it).
