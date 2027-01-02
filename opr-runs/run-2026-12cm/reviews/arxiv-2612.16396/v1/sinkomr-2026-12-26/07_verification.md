# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Zimmerman et al. 2013 | none | could not open | — | stays unverified; F-04 remains Cannot Evaluate |
| C-011 | Babiarczuk et al. 2023 | none | could not open | — | stays unverified; F-04 remains Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources). The record lookup gave 10 matches and 1 mismatch: C-006 is dated 2020 online and 2021 by volume, which is not an error. Re-opened in this phase from the copies held for the run: C-001 (OSTI manuscript, text and Fig. 5) and C-009 (arXiv copy, quotation found). For the other sources the recorded quotation was checked against the statement attached to it; no Major finding rests on an outside source.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, C-07, Fig. S2 slopes | window spread 0.11-0.50; batch 1 2.09 to 2.59 | 0.11-0.50 (points even in log q); 0.14-0.59 (all points equal) | own path extraction; x ticks 0.1 and 1 nm^-1; curves assigned by colour and label height | yes, weighting now stated |
| C-06, C-08, Fig. 4a slopes | 1.86, 2.09, 1.95, 2.29 | 1.86, 2.09, 1.98, 2.29; standard errors 0.001-0.009 | same method | yes within 0.03; standard errors are new |
| C-06, E-04, Figs. 5c, 7b | batch 1 plotted 2.17 | 2.165 and 2.170; other batches within 0.015 of Table V | marker centres against axis ticks | yes |
| B-07, Fig. 3a against Tillotson Fig. 5 | agree within about 16 % | modulus ratios 0.87-1.06, density 1.01-1.06 | Fig. 5 read with a skew-corrected axis calibration: (4.0, 5.2), (10.0, 5.4), (15.0, 9.2), (39, 646), (47, 360), (59, 1289) | yes |
| C-02, Fig. 3b | densest point at 19.9 | 20.1 mg/cm3, error bar ± 1.1 | ticks: 0 at x=346.68, 25 at x=520.63; marker 486.46 | no, corrected |
| D-04, Fig. 5d | D = 5, 8 plotted at 4.8, 8.1 d | 4.8, 8.1 | marker centres against ticks | yes |
| D-01, E-01 | 8.4-fold; density predicts at most 1.2 | 29.5/3.51 = 8.4; (20.9/19.9)^3.7 = 1.20 | E-01 summary said (20.7/19.9), 1.16 | summary corrected |
| E-02 | rank correlation -0.21, -0.62 | -0.21, -0.65 | ties given average ranks | corrected |
| B-03 | 2.12 ± 0.27 | 2.118 ± 0.266 | unweighted log-log fit of Table IV | yes |
| B-06 | 5.4-66, median 22 | 5.4-65, median 22 | 11 plotted points at 3-26 mg/cm3 over the fit | yes |
| D-09 | 1 in 3, 1 in 12 | 2/3!, 2/4! | — | yes |

## 3. Quotations

All 42 claim texts were compared mechanically: 34 exact, 2 as words only (D-09, E-06), 6 not matched (A-05, B-04, B-05, B-08, E-05, F-01). All eight were checked against the extracted text. Their differences come from line breaks, page breaks, figure captions, subscripts and reference marks. No claim text was changed.

## 4. Consistency

No disagreement between scrutiny blocks, synthesis table and `claims.json` was found before the changes below. `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Major) | Secs. II and III.A say one batch per condition and within-batch errors; the B and T series are ordered | partly | none; passages now cited | Sec. IV.B's caveat covers only the density exponent. The abstract and Sec. V state the variable effects without it |
| D-09 (Major) | same; Sec. IV.C uses "suggest" for mechanisms | partly | none; D-series Dm added | the hedges attach to mechanisms, not to the trends stated in Sec. V |
| C-06 (Contradicted, Major) | "uncertainty" means the fit error, in a caption about the four Fig. 4 samples; the paper draws no quantitative conclusion from Dm | no | verdict to Partially Supported, severity to Minor | Fig. 4 caption; end of Sec. IV.B ("prevent a quantitative scaling interpretation"; Dm "alone does not provide a quantitative explanation"). Fit errors on Fig. 4a are below 0.01. The B trend and the lower Dm at 22 C survive every window. The D-series dip and the 65 to 90 C step are judged in D-06 and D-08 (both Minor) |
| E-02 (Major) | "no consistent correlation" is what the paper shows: it reports the B and T trends with Dm itself and says the D series breaks them | no | verdict to Supported | Sec. IV.C.4, Fig. 7 paragraph, and Sec. V. Batches with Dm 1.83-1.86 differ 3.4-fold in E, so the conclusion does not depend on Dm precision. Batch scatter is charged to D-01 |
| B-07 (Contradicted, Minor) | the published figure may differ; Gross et al. may report the same points; labels may only be swapped | yes, except the second | none; answered with evidence | the OSTI manuscript gives these as its own compression data and cites Gross separately. A swap would still leave the legend wrong |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-06 rated Contradicted although the fit-error reading holds | Partially Supported, Minor, Medium | group_C, synthesis (I-2 moved to minor points) | C-06 | yes |
| 2 | E-02 narrowed a claim the paper words and qualifies correctly | Supported | group_E, synthesis, 05_methods | E-02 | yes |
| 3 | E-06 faulted a point the claim does not make | Supported | group_E, ref_59, synthesis | E-06 | yes |
| 4 | Fig. 3b point position misread | 20.1 mg/cm3 | 00_extraction, group_C, 05_methods, synthesis | C-02 | no |
| 5 | D-06 did not say the dip vanishes over the widest window when all points are weighted equally | block updated | group_D | D-06 | no |
| 6 | E-01 summary used the wrong density pair; rank correlation ignored a tie | 1.20; -0.65 | group_E | E-01, E-02 | no |
| 7 | Single-batch passages and B-07 defence incomplete | Sec. II and IV.B cited; Tillotson's wording noted | group_B, group_D, synthesis | B-07, D-01, D-09 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (Zimmerman) and C-011 (Babiarczuk), on which only F-04 (Cannot Evaluate) rests. Other limits: C-002, C-003, C-004, C-007 and C-008 were read as abstracts; B-04 stays Cannot Evaluate for that reason.
