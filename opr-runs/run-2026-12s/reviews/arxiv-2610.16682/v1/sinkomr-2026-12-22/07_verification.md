# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Pelissetto and Vicari 2002 | metadata | could not open | — | kept as unverified; only checklist item P-18 uses it |
| C-009 | Hill and McMorrow 1996 | metadata | could not open | — | kept as unverified; the point stays marked as recollection |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources).

Records: the lookup matched all nine entries (C-001 on a second attempt after a rate limit). The seven supporting quotations were found in the downloaded preprint texts by a letters-only match. All seven were read as arXiv preprints, not as published versions. C-008 had been listed in Phase 1 as unused although P-18 names the source; it now has an entry.

## 2. Numbers

The plotted points were checked against a 300 dpi rendering of the source figure of Fig. 2 by locating markers in pixels against independently read axis ticks. Sparse points of Gq1, Gq2 and G2q2 agree with the extraction to within 0.009 a.u. and 0.1 K. G2q1 agrees to the same precision except at five overlapping markers, where the pixel search settled on a neighbour. Fig. 3 points were not re-located in pixels. One error bar was missing from the extraction (Gq1 at 25.5 K, about ±0.033); the refit was repeated with it.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, I-1 | rms 0.04 to 0.10 a.u. | 0.047 to 0.095 | refit, T > 25 K, 132 points | yes; restated as 0.05 to 0.10 |
| C-01, I-1, Topic 3 | reduced chi-square about 29 | 29.5 | same, with the missing error bar | restated as about 30 |
| C-01 | about 1 with 0.05 a.u. added | 1.2 | same | yes |
| C-02, I-1 | k = 0.54, 0.75, 0.93, 1.11, 1.50 | the same | (G2q2 − G2q1)/(Gq1² − Gq2²) | yes, for equal amplitude ratios |
| C-02 | rms 0.057 on G2q1 | 0.068 | refit | corrected |
| C-06 | beta 0.323, TN 44.28 K, T1-4 38.11 K | 0.311, 44.14, 38.07 | refit, T > 25 K | corrected |
| C-06 | beta 0.27 to 0.35 | 0.265 to 0.350 | window and weight variants | yes |
| D-02 | chi-square 0.76 and 0.798 | 0.761 and 0.802 | (Rwp/Rexp)² | yes |
| D-02, D-03 | longitudinal 0.3, c component 0.70 | 0.29, 0.70 | unit vector at phi 66.2°, theta 45.9° | yes |
| C-07 | offsets 1.3 and 0.9 K | 1.29, 0.86 | 45.7 − 44.41; 39.0 − 38.14 | yes |
| B-01 | ratio 0.99 to 1.05, 22 to 37 K | 0.99 to 1.04 | G2q2/Gq2² | yes |
| B-03 | factor 10 in intensity | 10.3 | (1.148/0.357)² | yes |
| C-05 | ratio 0.097 to 0.12 | 0.097 to 0.120 | Gq1+2q2/(Gq1 G2q2) | yes |

## 3. Quotations

All 29 claim texts were matched against the paper's text: 28 exactly and 1 (C-05) on words only; it agrees with the printed sentence on p.4. The seven source quotations are covered in section 1.

## 4. Consistency

No verdict, severity or confidence differed between blocks and the synthesis table before the corrections below. `claims.json` was built from the registry and the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Major) | The fit is phenomenological; p.4 says beta is a shape parameter used beyond the critical region | partly | answered with evidence; severity kept; confidence High to Medium, since how closely "reproduces" must hold is a judgement | — |
| C-02 (Major) | Eqs. 6 and 7 have independent constants, so k need not follow from equal arm amplitudes; the channels may differ in temperature | partly | answered with evidence (other ratios, shifts, free linear fit); statement of the size of the variation narrowed; verdict and severity kept | — |
| D-02 (Major) | An independent refinement has an a-axis moment of 1.00(23), and with many data points a small chi-square change can be significant | partly | answered in the block; severity kept (no test or uncertainties in the paper); confidence High to Medium | — |
| D-03 (Major) | The sentence concerns the coupling scheme; double-Q is only tentative and moments could rotate gradually | partly | wording corrected to allow gradual rotation; a single-Q Phase 4 would need a new second arm, so the sentence is still incomplete; severity kept | — |

No finding is Critical and no claim is Contradicted.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 check said G2q1 and G2q2 coincide within a few percent above 38 K; at 41.5 K they are 0.72 and 0.59 | Block rewritten | group_B, synthesis, claims.json | B-02 | yes: Supported to Partially Supported, Minor |
| 2 | Variation of k stated as about three without saying it assumes equal amplitude ratios | Assumption stated; at least 1.5 under other choices | group_C, synthesis | C-02 | no |
| 3 | Refit numbers computed with one error bar missing; rms 0.057 on G2q1 | Numbers updated | group_C, 05_methods, synthesis | C-01, C-02, C-06 | no |
| 4 | D-02 did not report that the independent a-axis value is 4 standard errors from zero, or that a b-c helix fits identically; "tilted SDW" read as established | Added; wording now "b and c components" | group_D, synthesis | D-02 | no; confidence High to Medium |
| 5 | C-01 confidence | High to Medium | group_C, synthesis | C-01 | no |
| 6 | D-03 said q2 must lose its c component at T1-4 | "at T1-4 or gradually below it" | group_D | D-03 | no |
| 7 | B-04 attributed the absence of 2q for a proper screw to the cited work | Marked as the reviewer's algebra | group_B | B-04 | no |
| 8 | C-008 marked unused | Entry and listing added | 01_checklist, synthesis, citations.json | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (the remark that a second-order resonant magnetic term could contribute at 2q: claim A-02, checklist P-17, methods Topic 1); C-008 (benchmark of checklist item P-18). No verdict or severity rests on either alone.
