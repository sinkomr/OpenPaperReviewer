# Verification log

Done in a fresh context: yes
Web access: yes (limited; some hosts are blocked)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Tyan and Lue 1994 [21] | metadata | could not open | none | kept as unverified; B-06 changed to Cannot Evaluate |
| C-009 | Darlinski and Halbritter 1987 [11] | metadata | could not open | none | kept as unverified; no verdict rests on it alone |
| C-010 | Ermolieff et al. 1985 [40] | metadata | could not open | none | kept as unverified |
| C-013 | Knehr thesis [37] | none | could not open | none | kept as unverified; C-04 rests on C-001 |
| C-014 | Ref. [23], unpublished | none | could not open | none | kept as unverified |

Valid: C-001 to C-007, C-011 (8 sources). For C-001 to C-006 the quotation or the point relied on was found in the saved full text; C-007's quotation likewise; C-011 was checked against the recorded abstract quotation only. Records: all identifiers match except a year difference for C-006 (arXiv 2000, journal 2001), which is correct as cited. C-012 is an unused id. C-003 supports edge damage after Ar ion milling, not CF4 etching; the wording was narrowed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-3 | A_0s above fit by 7, 16, 23% | 7.1, 15.7, 23.4% | 3.18/2.97, 2.51/2.17, 1.74/1.41; points checked on the Fig. 3(a) crop | yes |
| C-03 | eta 0.40, 0.39, 0.45, 0.46 | 0.403, 0.390, 0.446, 0.464 | Isw(0)/Idep(0), Table II | yes |
| C-03 | eta 0.30-0.36 with D = 0.32 | 0.30-0.36 | eta x sqrt(0.32/0.53) | yes |
| C-03 inputs | Jdep(A) 17.8 MA/cm2 | 17.8 | 0.74 x (2.0 kB 12.13)^1.5 / (e x 213.2e-8 x sqrt(hbar x 5.3e-5)) | yes |
| C-06, D-02, D-03 | B, C, D lower than A at 4.2 K by 6-21% | 5-21% | 1-5.9/6.2 = 5% | no, corrected |
| B-06 | 0.19 K linear, 0.57 K logarithmic | 0.19, 0.57 | 6.3x0.207/7; 6.3xln1.207/ln8 | yes |
| D-02 | xi/d about 0.35 | 0.32-0.36 | 4.1/12.9, 4.1/11.4 | yes |
| A-08 | interior O/N about 1.2 | about 1.2-1.3 | 0.87/0.72, 0.94/0.75; peak heights and widths checked on Fig. 2(g),(h) | yes |
| B-02 | Tc spread 0.42 K | 0.42 | 12.19-11.77 | yes |
| B-04 | mean ratio 2.49 | 2.49 | 2.52, 2.47, 2.54, 2.43 | yes |
| B-05 | RRR 0.919 | 0.919 | 1.207/(1/0.904+0.207) | yes |
| C-12 | D = 0.53 cm2/s | 0.530 | 4kB/(pi e 2.07) | yes |

## 3. Quotations

All 41 claim texts were matched against the paper text: 38 exact, A-03 as words only (subscripts in Nb2O5), C-11 and E-03 not matched because of column interleaving. C-11 and E-03 were checked by hand (Appendix A; Sec. I) and are verbatim.

## 4. Consistency

claims.json was rebuilt from the registry and the blocks. The synthesis table was updated for every changed claim. Group verdict counts were recomputed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | identical sputtering keeps the A/D comparison valid | partly | reply added; Major kept (headline, one depth, other substrate) | Sec. III A 2 |
| A-07 | the text says "suggests" | yes | none | Sec. III A 1 |
| A-08 | the conclusions rest on A = D, not on absolute oxygen content | no | severity lowered, Major to Minor | Sec. III A 2, Fig. 2(e)-(h): the treated/untreated overlap carries the conclusion |
| A-10 | a side inference; Sec. V does not use the location of oxygen | no | severity lowered, Major to Minor | Sec. V: conclusions compare interiors only |
| A-11 | follows from A-04 | partly | none | |
| B-02 | values and scatter are given; no dose trend | partly | reply added; confidence High to Medium; Major kept by the headline rule | Table I; Sec. III B 1 |
| B-06 | the value rests on the curve in [21] | no | verdict Unsupported to Cannot Evaluate; Minor | Table I and Sec. IV C: C_40s keeps Tc but loses supercurrent early, so the conclusion does not rest on 0.06 K |
| C-02 | R2 and the collapse in Fig. 3(b) | no | reply added and answered; Major kept | |
| C-03 | D from a matched film; upper bounds stated; arithmetic right | no | verdict lowered to Supported (missing uncertainty is a note) | Appendix A; Sec. IV C; Table II |
| C-06 | constant dc/optical ratio excludes chip-to-chip edge effects | partly (B-04) | reply added; etch time may follow from the oxide; Major kept | Sec. IV B does not bound weak edge regions |
| C-10 | the same sentence compares treated with untreated; abstract states no trend | no | severity lowered, Major to Minor; confidence High to Medium | Sec. V second half of the sentence; Abstract: conclusions stand with the dose wording replaced |
| C-11 | D measured on a matched film | no | severity lowered, Major to Minor | Appendix A: efficiencies do not rest on the sentence |
| D-01 | claim says only "consistent with" | partly | reply added; Major kept | Sec. IV C presents it as what remains after exclusion |
| D-02 | only a weaker low-temperature effect is needed | no | severity lowered, Major to Minor | Sec. III B 2: 4.2 K differences unresolved against scatter; Sec. IV C mechanism survives with "smaller" |
| D-03 | geometry claim is supported by [46], [38] | yes | Major kept (edge damage open) | |
| D-04 | resistive Tc unchanged in a wire that loses supercurrent early | no | verdict raised to Partially Supported; Major to Minor | Table I (C_40s); Sec. IV C |
| D-06 | low-temperature half is supported | yes | none | |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-04 said normalised spectra do not show relative content | one scale factor per sample keeps element-to-Nb ratios | group_A, synthesis | A-04 | no |
| 2 | "6-21%" | "5-21%" | group_C, group_D | C-06, D-02, D-03 | no |
| 3 | C-07 judged Supported, but A_0s departs from the KL curve by about 7-11% in Fig. 3(b) | Partially Supported, Minor | group_C, synthesis | C-07 | yes |
| 4 | B-06 judged on an unread source's data | Cannot Evaluate | group_B, ref_21, methods, synthesis | B-06, D-04 | yes |
| 5 | D-04 ignored Table I evidence | Partially Supported, Minor; block removed | group_D, synthesis | D-04 | yes |
| 6 | C-03 Major for a missing uncertainty | Supported | group_C, methods, synthesis | C-03, C-04 | yes |
| 7 | Severity too high (see defence pass) | Minor | groups A, C, D; synthesis | A-08, A-10, C-10, C-11, D-02 | severity only |
| 8 | [36] edge damage is from Ar ion milling; wording implied etch damage in general | narrowed | citations, group_D, methods, synthesis | D-03, C-06 | no |
| 9 | Garbled literature note in E-01; "et al. et al." in two references | rewritten | group_E, citations, synthesis | E-01 | no |

Final sweep: no source is marked as an error, so none is in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 [21] (B-06, size of the disorder shift); C-009 [11] and C-010 [40] (XPS assignments and oxide thicknesses in A-03, A-10, E-01, E-02); C-013 [37] (width comparison as cited by the paper; C-04 rests on C-001); C-014 [23] (XRR thicknesses, ellipsometry: A-07, B-01, B-03, B-09).
