# Verification log

Done in a fresh context: yes
Web access: yes

Sources were checked against the copies downloaded in this run; record lookups used `verify_citations.py`.

## 1. Sources

No source was found in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-010 (10 sources). Record lookup: 9 match, 1 (C-004) has no identifier and was checked against the downloaded paper. Quotations or the attached statements were re-read in the downloaded text for C-001, C-002, C-003, C-004, C-005, C-008 and C-009. C-006, C-007 and C-010 were read as abstracts only and rest on their recorded quotations.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, Fig. 1(b) | 15 ± 3 nm peak to valley | 13.7–17.0 nm | 600 dpi crop; marker-band centres scaled to the ±20 nm frame: crests 7.1, 8.8, 6.7; troughs −8.2, −7.0, −7.4 | yes |
| B-05, C-08, I-2 table | step, periodic, isolated η | same to 0.001 | `step.py`, `eta.py` rerun | yes |
| B-05 summary | step − periodic 0.00–0.06 | −0.017 to +0.059 | the six cases of `step.py` with δ ≤ 30 nm | no, corrected |
| B-05 step values | vertical nucleation direction | lower by ≤ 0.007 | step η minimized over direction, −60° to 60° | yes |
| C-02 | 0.363, 0.78 | 0.3626, 0.778 | `eta.py` | yes |
| C-05, C-09 | median 0.89; 0.9 % < 0.75; 4 % < 0.8 | 0.886; 0.93 %; 4.3 % | `pix.py` on Fig. 5 | yes |
| D-02 | β median 1.05, top 1.2 | 1.051; scale top 1.2 | `pix.py` on Fig. 8 | yes |
| F-01 | 1.395, 1.254, 1.169 | 1.395, 1.254, 1.169 | `run1.py` | yes |
| F-03 | β_min/β_clean 0.95, 0.97 | 0.947, 0.967 | `run2.py` | yes |
| F-03 excess β − 1 | (not stated before) | falls 36–46 % and 57–69 % | (β_clean − β_min)/(β_clean − 1), `run1.py`, `run2.py` | added |
| C-06 | 170, 137 mT | 168, 137 mT | 0.8 × 210; 0.65 × 210 | yes |
| F-04 | 35.5, 39.7, 42.7 MV/m | same | 50/β | yes |

## 3. Quotations

All 37 claim texts were matched against the text extraction: 33 exact, 1 as words only, 3 not found. The four (B-03, C-04, C-06, E-01) were checked by hand and are verbatim; page, column and figure-caption breaks defeat the match. The Kubo conditions are in Table 1 of arXiv:1412.4873v2 as quoted.

## 4. Consistency

`claims.json` was rebuilt with `build_claims.py`; no verdict, severity or confidence differs between blocks, synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | The maps use the topography, not the 30 nm figure | no | severity lowered (Major to Minor) | Secs. III.C, III.D (δ(r) from peak and trough planes); Sec. V: depths comparable to λ holds at 15 nm |
| B-02 | The conclusions ask for slope and geometry, which the review's counterexample uses | no | severity lowered (Major to Minor) | Sec. V, p. 11: names Ra and requires local slope angle and geometry; stands without the Sec. III.B sentence |
| B-04 | The claim is geometric and follows from Eqs. 1–7 | yes | none | — |
| B-05 | An isolated groove of the same internal angle is much worse than a step | no | answered with evidence; confidence Medium | — |
| C-01 | Same model as used before for clean Nb | yes, source conditions quoted | none | — |
| C-03 | London omits pair breaking, so understates suppression | yes | none | — |
| C-05 | "As low as", from a stated conservative limit | yes; later conclusions use the extreme as if typical | none | — |
| C-06 | Real films have lower Bsh than 210 mT | yes, no film value or measurement is given | answered with evidence (the paper's own 210 mT) | — |
| C-08 | Isolated limit is stated as conservative; "can produce" is hedged | no | answered with evidence; confidence Medium | — |
| C-09 | Corrugations plainly cover the scan | no | severity lowered (Major to Minor) | Fig. 1(a); abstract and Sec. V do not rest on the area comparison |
| D-03 | β = 1.2 is substantial in SRF terms | partly | answered: the β part is accepted; finding rests on the barrier size | — |
| F-03 | The enhancement is β − 1, which falls by a third or more | no | verdict changed to Supported | Sec. III.F, p. 9: β 1.41 to 1.26 and 1.17; p. 10 states that shallow defects are little affected |
| G-02, G-03 | Offered as an explanation from a model | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-03 judged the change in β, not in the enhancement β − 1 | Supported, severity none, confidence Medium | group_F, synthesis, claims.json | F-03, F-07 | yes |
| 2 | A-04 severity above the rubric test | Minor; moved to synthesis Sec. 4 | group_A, synthesis, claims.json | A-04 | no |
| 3 | B-02 severity above the rubric test | Minor | group_B, synthesis, claims.json | B-02 | no |
| 4 | C-09 severity above the rubric test | Minor, confidence Medium | group_C, synthesis, claims.json | C-09 | no |
| 5 | B-05 summary range wrong; authors' case not answered | range corrected, reply added, confidence Medium | group_B, synthesis, claims.json | B-05 | no |
| 6 | C-08 did not say the paper states its conservative choice | reply added, confidence Medium | group_C, claims.json, synthesis | C-08 | no |
| 7 | arXiv year missing from four references; one title incomplete | both years given; title completed | citations.json | — | no |
| 8 | Synthesis main problems | regrouped as I-1 to I-3 | synthesis | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Three sources (C-006, C-007, C-010) were read as abstracts only, and the 3–9 % and 13 at.% nm figures that the paper takes from them remain unchecked.
