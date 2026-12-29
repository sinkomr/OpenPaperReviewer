# Verification log

Done in a fresh context: yes
Web access: yes

Sources were checked against the copies downloaded in this run (arXiv PDFs), and the DOI and arXiv records were looked up again with `verify_citations.py`.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | paper ref. [15], submitted manuscript without title or identifier | none | could not open | none | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Their records match (C-005 lists a correction, not opened), and each recorded quotation was found mechanically in the copy read. For F-02, the passages of [13], [21] and [16] on Si satellites were read again; [13] has no mention of isotopes. Fig. 6 of [14] was viewed for the D-06 line positions.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 weighted means | 131.311, 225.352, 276.173 | same | sum of w times E over sum of w, w = a_i a_j (times 2 if unlike), 15 rows of Table I | yes |
| E-02, E-06 predicted shifts | 3.28, 5.10 | 3.28, 5.10 | 228.634 - 225.352; 281.268 - 276.173 | yes |
| E-02 linear check | 2.71; 4.98; 276.29 | 2.72; 4.99; 276.28 | 72.640 - 69.924 = 2.716; times 1.838 | corrected |
| C-04 enriched A5g, natural Eg5 (300 K) | 299.5, 233.9 | 299.49, 233.88 | own Lorentzian fit to the Fig. 1 vector paths, axis from tick labels | yes |
| C-05 widths | 7.1, 3.15 | 7.12, 3.15 | same fit | yes |
| A-03 fraction of free-dimer shift | 97% | 97.2% | (1.04081 - 1)/(1.04200 - 1) | yes |
| C-03 mass-scaling estimate | 5.6 | 5.7 | ((72.64/69.92)^0.5 - 1) x 295 | corrected |
| F-02 Si pair shifts | 4.3, 8.4; both substituted 9, 17 | 4.34, 8.39; 8.7, 16.9 | 500 x (1 - (mu28-28/mu)^0.5) | yes |
| E-04 predicted natural lines | 298.66 to 293.06 | 298.65 to 293.06 | Table I plus 19.29 | yes |
| B-02 enrichment bound | p above about 0.97 | 0.976 | 2(1-p)/p < 0.05 | yes |
| E-06 summary: agreement of shifts | within about 0.4 cm^-1 or 10% | up to 0.5 cm^-1 (Eg5) | 3.8 - 3.28 = 0.52 | corrected |

## 3. Quotations

`build_claims.py` compared all 34 claim texts with the paper's text: 23 matched exactly, 11 only as words (B-02, B-03, C-01, C-02, C-04, C-05, D-01, D-03, D-04, D-06, E-04), none was missing. The 11 differ in symbols and superscripts. None is a Critical or Major finding; C-04, a Contradicted verdict, was checked by eye against page 2 and matches. The F-02 sentence matches page 3.

## 4. Consistency

Verdict, severity and confidence agreed between blocks, synthesis table and `claims.json` before the change to F-02; `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-02 (was Major) | The sentence's main point is that fine structure has been observed; the isotope clause is the authors' reading, which ref. [16] shares, and it only motivates an outlook. No result or conclusion depends on it. | partly: the review credited the observation and [16], but rated it Major | severity lowered to Minor; verdict kept Partially Supported, because the sentence still reads as if [13] and [21] reported isotope structure | Abstract, last sentence, and Sec. III: the paper's own conclusion is the hedged "may occur" and that related materials "remain to be investigated". It rests on the CGT result (Figs. 2 and 3), not on [13] or [21], so after correcting the attribution every conclusion stands as written, which is the rubric's test for Minor |

No other finding is Critical or Major.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-02 rated Major although no headline claim or conclusion needs narrowing | severity Minor; issue I-1 moved from section 3 to section 4 | group_F, synthesis, claims.json, ref_13, ref_21 | F-02 | no (severity only) |
| 2 | [21]'s second argument against isotopes (temperature dependence) was left out, and [16]'s earlier note of [21]'s omission was not credited | both added | group_F, ref_21, synthesis | F-02 | no |
| 3 | E-04 said Fig. 3f draws no guide for 72-74; the guide position is covered by the full-height bar, and Fig. 3c marks that line | reworded | group_E | E-04 | no |
| 4 | E-06 and E-03 understated the largest Eg5 shift difference | 0.5 cm^-1 for shifts, 10% for spacings | group_E, claims.json | E-03, E-06 | no |
| 5 | Rounding in the E-02 linear check and the C-03 estimate | 2.72, 4.99, 276.28; 5.7 | group_E, group_C | E-02, C-03 | no |
| 6 | E-05 did not say that the earlier work [14] mentions the comb model | noted | group_E, synthesis | E-05 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (paper ref. [15]); only the review's statement that it cannot be identified or checked (A-02, E-01).
