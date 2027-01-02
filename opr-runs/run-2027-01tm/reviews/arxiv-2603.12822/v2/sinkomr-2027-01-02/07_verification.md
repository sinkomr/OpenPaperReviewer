# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open. Records of all nine citations were looked up (`verify_citations.py`: 9 matches; titles of C-006, C-007 and C-009 differ only by markup).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources).

Checked in this phase: the arXiv texts of C-001 to C-007 were searched for the statements the review attaches to them (C-001 also by page images of its Figs. 1–3). Recorded quotations C-002 to C-007 match their texts mechanically; the C-001 quotation differs from the extracted text only in the typesetting of B_int and was read by eye. C-009's abstract was compared in the downloaded OpenAlex record. C-008 was not reopened; its recorded quotation supports the statement, and no Major finding rests on it. The published versions of C-001 to C-007 were not opened.

Reference [34]: the Lifshitz attribution is not in the preprint (reference card: "Could not access" for the published text). The review states this limit and uses C-003 only for what the preprint does say.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | factors 5, 10, 20 | same | 10/2, 2/0.2, 1/0.05 | yes |
| B-03 | 0.13, 0.15, 0.19 %; volume 0.48 % | same | (paper − [26])/[26] | yes |
| B-05 | 2θ = 12.18° | 12.18° | 2 asin(1.5418/14.5276) | yes |
| B-06 | 4.949 | 4.949 | 83.19/16.81 | yes |
| C-03 | frequency ≈1 T | ≈1.0 T | 1/B = 2.63, 1.64, 0.625; spacings 0.99, 1.01 | yes |
| C-03 | drop by a factor of about 17 | ×11 drop, ×17 recovery | 0.225/0.02; 0.35/0.02 | no, reworded |
| C-05 | µ_q ≈ 2.6 × 10^4; [12] 1.5 × 10^5 | same | 1/0.38 T; 1/0.067 T | yes |
| C-06 | n = 9.3 × 10^16 cm−3 | 9.3 × 10^16 | 1/(1.602e-19 × 6.7e-5) m−3 | yes |
| C-07 | 5.6 and 7.9 × 10^5 cm2/Vs | 5.58 and 7.88 × 10^5 | 6.7e-5/1.2e-6; 6.7e-5/0.85e-6 | yes |
| C-07 | Hall slope within ±0.1 T ≈1.5 × fit (±20 %) | 10.1 (two-point) to 11.4 (least squares) mΩ cm/T, 1.5–1.7 × 6.7 | Fig. 4c redigitized at 900 dpi | yes, within stated error |
| C-09 | last maximum 1.6 T; smooth at 1.3 T | same | Fig. 4b viewed again | yes |
| C-07, C-09 comparisons | [12] µ ≈ 5 × 10^5; last maximum ≈1.25 T | same | [12] Figs. 1d and 3a viewed | yes |

## 3. Quotations

All 33 claim texts were matched against the paper's reading-order text: 29 exact, 1 as words only (C-07, superscripts), 3 not found (A-03, E-04: line-break hyphenation; B-09: table row). All four were compared by eye and are verbatim and correctly located. Quotations inside the blocks from [12] and [26] agree with the preprints.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the corrections (rebuilding `claims.json` changed nothing). The A-02 row of Appendix A was cut off mid-word; now completed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | The paper says the baseline is our own run, and the gain over it is real | partly | severity lowered to Minor | §III.A, "Initially, we reproduced typical single crystals…": the comparison is declared as internal; A-01 stands, so a caveat suffices |
| A-03 | The recipe as a whole enlarged the crystals, and cycling is known to help | yes (strongest reading, [34], [13]) | none: no run isolates either change and nucleation was not observed | — |
| A-04 | The paper says purified Te was not characterized directly | yes | none: that concerns the Te, and no crystal data for raw Te are shown | — |
| A-05 | n ≈ 9 × 10^16 cm−3 is low | yes | none: no comparison or impurity analysis ties it to purification or filter | — |
| C-05 | 0.38 T is low in absolute terms, at 1.9 K | yes | none: [12] reports ≈0.067 T for the same direction and the paper offers no comparison | — |
| C-07 | The value follows from Figs. 4b and 4c; other choices give higher mobility, so "ultra-high" holds | partly | none: a lowering to Minor was tried and withdrawn, because the rubric makes a headline claim that stands only in narrower form Major; the three-figure value is not established, several 10^5 is | — |
| C-09 | A frequency near 1 T puts the quantum limit within a few tesla, and the Hall bend is at ≈1.3 T | yes | none: no passage fixes the field, and ρxx still rises at 1.3 T | — |
| D-01 | Size, diffraction and oscillations show good quality | yes | none: superiority and the effect of the optimization are not compared | — |
| D-02 | The literature, cited in §I, shows that growth matters | yes | none: "These results demonstrate" is not borne out by data from one recipe | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 rated Major | Minor, with reason; moved out of I-1's list into section 4 | group_A.md, 06_synthesis.md, claims.json | A-02 | no (severity only) |
| 2 | C-07 summary said "not above" earlier ZrTe5, which did not fit the review's own 8 × 10^5 | "comparable to earlier ZrTe5" | group_C.md, 06_synthesis.md, claims.json | C-07 | no |
| 3 | C-03 "drop by a factor of about 17" | Drop ×11, recovery to 0.35 mΩ cm | group_C.md | C-03 | no |
| 4 | D-01 "not better than [12]" for mobility | "higher onset field, comparable mobility" | group_D.md | D-01 | no |
| 5 | Reference [26] marked "Supports in part" for a crystal size the paper does not attribute to it | "Supports"; row and alignment reworded | ref_26.md, 06_synthesis.md | A-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those the review relies on. Preprints stand in for the published versions of C-001 to C-007; C-008 and C-009 were read as abstracts only. References [1]–[4], [15] and [17] and the other references of the paper not in the citations table were not opened, and no statement of the review rests on them.
