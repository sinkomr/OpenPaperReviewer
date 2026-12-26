# Verification log

Done in a fresh context: yes
Web access: yes (record lookups run again; sources read from the copies downloaded during the review)

## 1. Sources

No source had the result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-012 (12 sources). All 12 records match (`verify_citations.py`). All 12 recorded quotations are found in the text of the copy named in the citations table. The passages behind the Major findings (C-001, C-002, C-003, C-005, C-009) were read again, including Fig. 6 of C-002 (T1 about 7.4 µs, T2 about 84 ns at 1.4×10^17 n/cm^2) and Table 1 of C-003 (205 ns in h10B15N). Publisher versions were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2 | 0.4 ± 0.7 µs^-1 | 0.40 ± 0.68 | 1000/180 − 1000/194; errors 20/180² and 11/194² in quadrature | yes |
| I-2 | up to 1.8 µs^-1, 0.4 of nuclear | 1.77; 0.39 | 0.40 + 2×0.68; /4.55 | yes |
| I-2, B-04 (added here) | S2 thin-flake bound 1.1 ± 0.3; 1.7; 2.1 µs^-1 | 1.10 ± 0.29; 1.68; 2.06 | 1000/177 − 1000/220 (or /240), + 2×9/177² | yes |
| I-2 | 1/(2 T1) about 0.4 µs^-1 | 0.39 | 1/(2×1.27) | yes |
| I-1 | factor about six | 5.8 | 7.4/1.27 | yes |
| B-01, C-01, C-03 | 194(11), 181(19), 91(8), 177(12) ns | same | `fit.py` rerun on the vector markers | yes |
| D-05 | ±0.10 µs band; ±0.08–0.10 µs fit; 0.13–0.15 stretched | band 0.098; fit 0.10; stretched 0.15 | 3.67 pt / 37.29 pt per µs; refit of the 15 points | yes |
| D-01 | 0.18, 0.49, 1.35 ± 0.17, 1.40 ± 0.50 µs | 0.175, 0.491, 1.349 ± 0.17, 1.40 ± 0.50 | marker positions / 37.29 pt per µs | yes |
| C-04 table | 158–175, 674–2020 ns, ratios | same | 1/(1/T2 − 1/Tn) | yes |
| C-04 | quoted intervals follow from T2 errors | few-layer yes; bulk-like +22/−20, not +20/−30 | T2 = 99 and 85 ns | no, corrected |
| A-01 | 4–7 layers | 4.0–7.1 | (3 − h1)/0.33 + 1, h1 = 2 or 1 nm | yes |

## 3. Quotations

All 25 claim texts were matched against two text extractions of the PDF. `build_claims.py` matched 13 exactly or as words; the other 12 match on their letters once symbols and line breaks are ignored, and their numbers were compared by eye with the paper's text. No claim text was found to differ or to be mislocated.

## 4. Consistency

`claims.json` was built from the registry and the blocks. Verdicts and severities agree with Appendix A. The confidence of B-03 and B-04 was changed in both the blocks and the table (section 6).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (I-1) | Coherence means echo T2 (pp. 1–2); the short T1 is stated on p. 5 and the conclusion mentions T1 for high-field operation | no | answered with evidence; severity kept Major; confidence High → Medium | — (the conclusion's "is preserved" is not restricted to the weak-field echo, so the stated limitation is not carried into it) |
| B-04 (I-2) | Both thin flakes sit close to the nuclear floor, so the S2 thin flake bounds the surface rate too | no; the review said S2 could not help | answered with evidence; severity kept Major; confidence High → Medium | — (the bound still allows about 0.4 of the nuclear rate and the paper states none) |

Severity re-rated on the rubric's tests: both are headline claims that survive only in narrower form, so Major. Confidence is Medium because how broadly "spin coherence" and "negligible" should be read is a judgement experts might weigh differently.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said the S2 flakes cannot bound the surface rate | The S2 thin flake gives a model-dependent bound; finding, summary and block rewritten | 06_synthesis.md, group_B.md | B-04 | no |
| 2 | The authors' possible replies were not addressed | Added to I-1, I-2 and the B-03 block; p. 5 mention of surface noise added | 06_synthesis.md, group_B.md | B-03, B-04 | no |
| 3 | Confidence High rested partly on a judgement of wording | Medium | 06_synthesis.md, group_B.md, claims.json | B-03, B-04 | no (confidence only) |
| 4 | C-04 said both quoted intervals follow from the T2 errors | Bulk-like interval differs (+22/−20 against +20/−30) | group_C.md, 06_synthesis.md | C-04 | no |
| 5 | Verification line was partial although every source relied on was opened | all | 06_synthesis.md, run.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Preprint versions stand in for publisher versions where `citations.json` says so.
