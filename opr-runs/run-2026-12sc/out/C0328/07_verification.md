# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 15 of 15 records match (C-007 and C-013 titles compared by eye). Notice on the record: a correction to C-002 (not opened).

Opened or re-read in this phase: C-001 (arXiv v1 text: 0.3 %, inductive argument, 90 samples, Fig. 20 medians, map depth), C-002 (PMC: loop inductance, f3dB), C-003 (OpenAlex abstract). Recorded quotations matched against the source text: C-006, C-008 to C-011. Accepted on the Phase 4 quotation and URL: C-004, C-005, C-007, C-012.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Linde 1982 | metadata | could not open | — | added to the table as unverified; no finding rests on it |
| C-014 | Planck 2018 X | metadata | could not open | — | as above |
| C-015 | Battistelli et al. 2008 | metadata | could not open | — | as above |

Valid: C-001 to C-012 (12 sources). C-013 to C-015 were not opened; only their records were checked.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05 | 7.9 | 7.89 | 0.3 / 0.038 | yes |
| D-05 | 6.0 (3.9–11) | 5.97 (3.91–10.8) | 0.227 / 0.038, / 0.058, / 0.021 | yes |
| D-05 | about 8–10 for a smoothed 0.03 % | 7.6–10 | 0.227 / 0.03, 0.3 / 0.03 | approximately; upper end uses the text value |
| D-05 | about 2 at 1.24 µs | 2.1 | 0.3 / 0.14 | yes |
| C-02 | 12.6 %, 10.9 %, 11.7 %, 7.6–17.6 % | same | (1.19 − m)/1.19 for m = 1.04, 1.06, 1.051, 1.10, 0.98 | yes |
| D-03 | 0.141 %, 0.148 % | 0.1409 %, 0.148 % | 0.175 (0.085/0.175)^0.3; 0.175 − 0.3 × 0.09 | yes |
| D-04 | 1.46 µs | 1.46 µs | 1.26 + 0.2 | yes |
| B-05 | about 24 % more depth | 23.8 % | 9.9 / 8.0 | yes |
| B-03 | 15 pairs | 15 | 10 + 50/10 | yes |

Fig. 4 and Fig. 5 values that Major findings rest on were checked on the page images. The digitised slopes in B-05 were not re-measured; the finding also holds on the legend's modulation depths.

## 3. Quotations

All 31 claim texts were matched against the paper text by script: 29 exact. D-05 matches as words only (subscript in "trow"); A-04 was not found because "world-leading" is split over two lines. Both were checked by hand and are verbatim. Source quotation C-001 does not match by script (two-column layout) and was checked by eye.

## 4. Consistency

Verdict, severity, confidence and tier agree between the synthesis table and `claims.json` for all 31 claims; `claims.json` is built from the registry and the blocks. No difference.

## 5. Defence pass

Each of these is a headline claim rated Partially Supported, so the rubric's rule (a narrower form stands: Major) applies unless the verdict changes.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | Sec. 2 states higher gain by design and Sec. 2.3 shows the 3x2 SSA with more modulation depth | yes: one of two candidates, none selected, no SQ1 gain shown | none | — |
| C-03 | Settling time is the bandwidth that matters for TDM, and both systems are compared through the same legacy electronics (Sec. 2) | partly | answered in the block and I-3; kept, because chips, SSA and wiring of the current data are not described and no frequency response is given | — |
| D-05 | At 1.78–1.98 µs the ratio to 0.3 % is 8–14, and a bare module isolates the readout (Sec. 2) | partly | answered in the block: the paper calls its test a settling-time crosstalk measurement, the benchmark is mainly inductive | — |
| E-04 | Sec. 2.3 limits the priority to CMB readout, and [10] may not be fully differential | yes: the conclusion drops the limit, [10] also names CMB-S4; rests on an abstract, confidence Medium | none | — |
| F-01 | The sentence refers to what was measured, and the paper says the parts are still in characterization (Sec. 2) | yes: the abstract's wording is not limited to the two quantities | none | — |
| F-02 | Mitigation follows from lower settling time and crosstalk; on-sky work is named as future | yes: bench results only, stated in the present tense | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 named BICEP2 with only the BICEP3 paper cited | BICEP2 dropped | group_D.md | D-01 | no |
| 2 | D-05 block and I-1 did not take up the authors' likely reply | reply and answer added, with the paper's own "settling time crosstalk" wording | group_D.md, 06_synthesis.md | D-05 | no |
| 3 | C-03 and I-3 did not say that the comparison uses the same legacy electronics | added | group_C.md, 06_synthesis.md | C-03 | no |
| 4 | Refs. 1, 2 and 12, mentioned in the review, had no table entry | C-013 to C-015 added as unverified | citations.json, 06_synthesis.md | none | no |
| 5 | Limits listed unopened "checklist benchmark sources" that no part of the review cites | removed | 06_synthesis.md | none | no |

Final sweep: no source was found in error, so none marked as an error is in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013, C-014, C-015 (the paper's refs. 1, 2 and 12); only the statement that their records were checked. No claim verdict or severity rests on them.
