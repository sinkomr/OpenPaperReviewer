# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Marconi et al. 2011 | full_text | error | unsupported | Record and formulas are right. F-04, F-08 and the methods topic used it to suggest that finite wall width lowers the elastic asymmetry; the source says it does not significantly. Statements corrected, F-08 re-judged |
| C-007 | Herrero-Albillos et al. 2018 | metadata | could not open | — | Removed from the basis of E-03; A-06 stays Cannot Evaluate |
| C-008 | Gomez et al. 2011 | metadata | could not open | — | No verdict rests on it |
| C-009 | Pérez-Junquera et al. 2006 | metadata | could not open | — | No verdict rests on it |

Valid: C-002, C-003, C-004, C-006 (4 sources). The record lookup matched all 8 entries. The C-004 abstract was re-read through OpenAlex (Crossref returned HTTP 429). C-003 was not reopened; its recorded abstract quotation is used only for Cannot Evaluate findings.

The Phase 1 triage table also lists references of the paper (e.g. refs. 12, 17, 21, 22) with a record status. No finding rests on them, they have no citations-table entry, and their records were not rechecked here.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-02, F-09, synthesis I-2 | 74 points; R² 0.764 (p·bx), 0.763 (bx), 0.817 (b-dependent intercept) | same | rerun of the refit; the transcribed points were overlaid on the Fig. 11 image and fall on the markers | yes |
| F-09 | with E-array points 0.73 / 0.72 | 0.726 / 0.717 | same script; p = 10 µm for E arrays agrees with their positions in the lower panel | yes |
| F-09 (added) | residuals in log H·bx: 0.745 / 0.727 | — | least squares on log(C + E·x) | new |
| F-09 | law turns upward near 19 µm | 19.0–19.7 µm | √(C/E); largest fitted bx is 16.9 µm; H = 0.444 mT at 19.7 and 0.456 at 25 µm | yes, but negligible and outside the fitted data |
| F-08 (added) | C/(bx + w): R² 0.925, 0.929; linear 0.934, 0.935 | — | least squares per triangle size; w = 0.44 and 3.2 µm | new |
| E-03 | row 4 at 0.61 and 0.83 mT; 0.49, 0.61, 0.81 mT; 0.45–0.78 mT | same | read from Figs. 7 and 11 | yes |
| E-02, I-1 | pairs within 0.08 mT; periodic 0.39–1.04 mT; SD about 0.25 and 0.06 mT | same | Fig. 9 values; seven periodic points, five without the two lowest | yes |
| E-01 | 0.13–0.29 mT, 19–60% | same | Fig. 9 pairs at bx 9.1–16.8 µm | yes |
| F-03 | 3.49 ± 0.13, 3.71 ± 0.21 mT·µm | same | refit | yes |
| F-07 | span ratio 1.7 | 1.74 | (1.56 − 0.48)/(1.02 − 0.40) | yes |

## 3. Quotations

All 39 claim texts were matched against the text extraction: 34 exact, 2 as words only (B-04, F-11), 3 not found (A-02, D-01, F-05). The last three were checked by hand against the layout text and are verbatim; the misses come from line breaks and symbols.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table agrees with it for every claim (tier, verdict, severity, confidence).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 (Major) | Further loops gave equivalent results; edge rows are excluded for a stated reason | no | answered: those loops are not shown, and row 4 of Fig. 7 is not an excluded row. Kept | — |
| E-04 (Major) | The stated cause is the systematic variation of density, which periodic arrays lack; the conclusions do not repeat the length-fixing mechanism | in part | severity lowered to Minor; wording corrected | III.C.3, p.7 ("originates from the systematic variation of hole density"); IV states only that varying landscapes "can improve the reproducibility", which is judged in E-03. No conclusion depends on the mechanism |
| E-05 (Major) | Mirrored designs show control of which wall moves and in what order | yes | kept: headline claim holds only in that narrower form (the final reversal in Fig. 8 falls at different positions on the two branches) | — |
| F-08 (Major) | The abstract says only "described"; the elastic form cannot give a ratio of 1.3 even with finite width, and δ = 3.8 µm matches PEEM widths | no; the review's finite-width objection was contradicted by its own source | verdict raised to Supported, severity none | III.D.1–2, eqs. 4–6 and p.8 ("consistent with the DW widths (including the tails) determined by PEEM"); Suppl. Fig. C. The description stands; that δ and σ′ are fitted is carried by F-05 (Minor) and as a minor point |
| F-09 (Major) | It is offered as an empirical guide, not a unique form | no | answered: the claim names periodicity as an ingredient and the data do not require it. Kept. The upturn argument was demoted (outside the fitted data) | — |
| F-10 (Major) | Fields at matched bx differ between b = 2.5 and 5 µm, so p = bx + b matters; III.D.2 says only "suggesting" | no | answered: size and period cannot be separated, and IV drops the hedge. Kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-001 used to suggest finite width lowers the elastic asymmetry | Statements corrected; F-08 rewritten | group F, methods, ref. 16 record, citations, synthesis | F-04, F-08 | F-08 Partially Supported/Major → Supported/none |
| 2 | Proposed tests varied p at fixed bx and b, which is impossible since p = bx + b | Replaced by matched bx with three or more b | group F, synthesis | F-09, F-10 | no |
| 3 | Upturn of the law near 19 µm presented as a main objection | Stated as beyond the fitted data and about 0.01 mT; removed from the synthesis | group F, synthesis | F-09 | no |
| 4 | "fits no better" / "adds nothing measurable" | "barely better", with the log-residual values | group F, synthesis | F-09, F-10 | no |
| 5 | E-04 rated Major | Minor | group E, synthesis | E-04 | severity only |
| 6 | E-03 did not mention the paper's additional loops; its basis listed an unopened source | Added; C-007 removed from basis | group E, synthesis | E-03 | no |
| 7 | D-01 cited C-001 for a coercivity-gradient expectation it does not address | Citation limited to the geometric ratchet | group D | D-01 | no |
| 8 | "x in Table I is never defined" (x is named as setting bx) | "the relation between x and bx is not written out" | synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the corrected source in its wrong sense.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref. 14: the 50% dispersion figure, A-06; possible earlier backward measurements, A-04); C-008 (ref. 20: fewer vortex pairs under transverse fields, C-02); C-009 (ref. 18: wall-tail widths, F-05).
