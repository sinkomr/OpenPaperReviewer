# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Falus et al. 2006 | abstract | could not open | — | stays unverified; no finding rests on it |
| C-010 | Jakeman et al. 1971 | abstract | could not open | — | stays unverified; no finding rests on it |

Valid: C-001 to C-008, C-011, C-012, C-014 (11 sources). All 13 records match the identifier lookup, with no notices reported.

- Quotations of C-002 to C-005, C-007, C-008 and C-012 were matched mechanically against the downloaded copies. C-001, C-006 and C-014 were compared with the abstracts fetched again from OpenAlex.
- C-011 had no logged search for an open copy. The search was run now; the publisher's open-access PDF opened (the DESY repository was refused by the network and not pursued). It supports the gamma distribution for the linear SASE regime only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-13 | rolling/350 per minute 0.59–0.82 | 0.59–0.82 | 13.8/23.3, 25.3/34.3, 25.0/33.4, 19.0/28.1, 14.9/21.3, 13.0/15.9, 8.5/10.6 | yes |
| D-13 | rolling/100 per minute 0.39–0.58 | 0.39–0.58 | 13.8/35.7 … 13.0/22.3 | yes |
| D-13 | ≈397 trains, 6.6 min | 397; 6.6 min | 794/2; 397×10/10 Hz | yes |
| B-01 | SNR 106 at 6000 trains | 106 | 0.014×0.139×0.973×√(349×6000×2986)/√2 | yes |
| B-01 | ≈2.5× at first point | 2.5 | read 1.76 and 4.4 from Fig. 2a at 400 dpi, same abscissa (Nrep ≈ 10) | yes |
| B-01 | ratios without CV term 1.00–1.05 | 0.98–1.05 | (1.01 … 1.08)×(1−CV²) | no, corrected |
| A-03 | (1−CV²)⁻² = 4.00, 2.25, 1.56 | same | CV² = 0.5, 1/3, 0.2; E[1/k] = M/(k̄(M−1)) | yes |
| D-03 | 0.975 g2⁰ ≈ 0.997, not reached near 3.61 | 0.997 | 0.975×1.023; fit ≈1.022 at 3.6, ≈1.002 at 40 (Fig. 4a) | yes |
| D-08 | 1.40–1.53 | 1.39–1.53 | 115.7/75.5 … 126.4/91.2 | no, corrected |
| D-09 | 8–34 × the 100-pulse values | 9–13 × (100); 25–34 × (350) | 1.2561/0.1465 …; 1.2561/0.0509 … | no, corrected |
| D-11 | excess 0.0032–0.0046, k 2.7–6.5 | excess agrees; k 2.0–6.5 | quadrature of (g2−1)/SNR; Table 1 k | k corrected |

## 3. Quotations

All 32 claim texts were matched by script: 28 exact and 2 as words only (A-06, C-02); D-05 and D-06 were not found. These four were checked by hand and are verbatim (line breaks, a page number and combining marks defeat the match). The paper passages now quoted in the defence replies were read in the text.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the synthesis appendix agrees with it.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | Eq. 11 states the estimator and Eq. 13 the sparse regime; weighting is mentioned for CV ≥ 1 | partly | reply added to the block; Major kept: the paper does not say the penalty comes from weighting, and Sec. 4 builds on it | — |
| B-01 | the claim concerns sequential sparse data, where it matches; the factor 0.97 is disclosed; rolling data are outside ⟨k⟩ < 1 | partly | reply and regime added; Major kept: the abstract calls the framework, fluctuations included, validated | — |
| D-13 | numbers disclosed; "in the present implementation"; sequential may still be preferable | partly | reply added; Major kept; confidence High → Medium, since "close to" is a judgement | — |
| E-01 | the sentence is hedged ("can", "in certain cases") and the estimator is defined | no | severity Major → Minor | Sec. 2.4, Eq. 11 (estimator); Sec. 4 ("can reduce", "may be disadvantageous in certain cases"). With equal weighting named as the condition, the sentence stands; the substance of the objection is already carried by A-03 |

No verdict is Contradicted at Critical or Major severity; D-03 (Contradicted, Minor) was checked against Fig. 4a and holds.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Rolling-mode mismatch presented without the paper's stated regime ⟨k⟩ < 1 | regime stated | group_A, group_B, synthesis | A-03, B-01 | no |
| 2 | Ratio range without CV term | 0.98–1.05 | group_B | B-01 | no |
| 3 | Per-pair SNR factors, overall-SNR ratio range, k range | recomputed values | group_D | D-08, D-09, D-11 | no |
| 4 | Geloni unverified; described as not stating the distribution | opened; gamma law limited to the linear regime | group_A, ref_12, citations.json, synthesis | A-03 | no |
| 5 | E-01 severity | Major → Minor; main problem I-2 moved to minor points, I-3 renumbered I-2 | group_E, synthesis, claims.json | E-01 | no |
| 6 | D-13 confidence | High → Medium | group_D, synthesis, claims.json | D-13 | no |
| 7 | Decking correction said to affect nothing, though not opened | reworded | synthesis | none | no |
| 8 | Selection-rule requirement attributed loosely to Leonau | reworded to what the source has | 05_methods | none | no |
| 9 | Rauer 2026 missing from the reference summary | added | synthesis | E-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Falus 2006) and C-010 (Jakeman 1971), cited by the paper for the variance expression (A-01, which rests on the review's own derivation) and, for C-009, for checklist item P-21 and methods Topic 1.
