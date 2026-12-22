# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Wildes 2006 | abstract | error | misattributed | 04_references/ref_2.md quoted the 1999 abstract (C-005) under the 2006 paper; reattributed. No argument depended on it |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008 (7 sources). Records of all eight matched (verify_citations.py). Abstracts of C-001 to C-006 and C-008 were reread through OpenAlex and the full text of C-007 through arXiv (the 5333 ± 7 b value is in its text). C-006 is relied on only for spin dependence.

Heil et al. 2002 appears only in the reference triage as a record check of the paper's own bibliography (doi:10.1016/S0168-9002(01)00926-3, confirmed by Crossref); no statement rests on it, so it has no citation entry. Other references of the paper are marked there as not checked.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-1: Fig. 6(a) PpPa | 0.81 | 0.81 | 14 points: ++ 12.03e-3, +- 1.27e-3; 10.76/13.30 | yes |
| B-03, I-1: Fig. 4(c) PpPa | 0.98 (0.90 unsubtracted) | 0.98 (0.90) | X 34-39 less flat level: 4.64, 0.05; 4.59/4.69. X 35-38 raw: 4.82, 0.25; 4.57/5.07 | yes (B-03 summary and methods said 0.97; corrected) |
| I-1: Table 2 if Pp = 0.98 | about 12% lower; 0.26, -0.43 | 12%; 0.263, -0.430 | factor 0.86/0.98 = 0.878 | yes |
| C-08: exact solutions | (50,109), (70,181), (56,318), (40,201) | (49.8,109.1), (69.7,180.6), (55.5,317.7), (39.6,200.5) | own root search, hexagonal cell, q3 moment rotated -120 deg | yes |
| C-08: theta range | about 37-86 deg | 37.5-85.5 | chi^2 < 2.3 grid, 0.5 deg | yes |
| C-08, C-07: paper angles | 0.28, -0.48 | 0.281, -0.481 | same model, direct a 30 deg from a* | yes |
| A-02 | 4.75 deg; 27.2, 26.2 deg | 4.75; 27.21, 26.15 | atan(76/915); k = 2.663 A^-1 | yes |
| A-06 | 6997 b | 6996.5 | 5333 sqrt(25.3/14.7) | yes |
| B-09 | 0.265, 0.242 at t = 0 | 0.265, 0.242 | O = 3.54, PHe = 0.82 | yes |
| A-04 | 0.595 at 42 h | 0.595 | 0.82 exp(-42/131.1) | yes |

Figs. 4(c) and 6(a) were reread from the PDF's images.

## 3. Quotations

All 32 claim texts were matched mechanically: 18 exact, 13 as words only (symbols or superscripts; compared by eye with the layout text), 1 not found (D-01, the title, which the arXiv stamp splits in the extraction; checked by hand and correct). No claim text was wrong or mislocated in what was checked.

## 4. Consistency

build_claims.py found no difference between blocks and registry; claims.json was rebuilt from them. The synthesis table agrees after the C-08 change. PpPa for Fig. 4(c) was given as 0.97 in B-03 and the methods file and 0.98 in the synthesis.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Major) | Pp is an average and includes environmental background and guide-field depolarization (p. 14), so one dataset may differ | partly | answered with evidence: Sec. 3 treats Pp as constant, and Fig. 4 is presented as the t = 0 data (p. 13), where Pa is highest; severity kept | — |
| B-07 (Major, headline) | Pp is an average over several measurements and Fig. 6 is a separate omega scan, so time dependence is tested | partly | answered in the block: the same known-zero reflection still fixes and tests Pp; severity kept | — |
| C-08 (Major) | The angles are one fit; the full analysis is reported elsewhere, and no conclusion uses their values | partly | severity lowered to Minor; verdict unchanged | Sec. 4.2, p. 19, after the fit ("A more detailed structural analysis... will be reported elsewhere. These results demonstrate...polarization analysis..."); the Abstract and Sec. 5 state no angles. A caveat on uniqueness leaves every stated conclusion standing |
| C-10 (Major, headline) | The claim is about analysing, not solving, a structure; the c-axis model is rejected | partly | answered in the block; kept, because the wording is wider than rejection of one model | — |
| D-01 (Major, headline) | The title names the method's target, not a result | partly | answered in the block; kept, because nothing shows the order studied is noncollinear. This is a judgement about how to read a title | — |

The one Contradicted claim (C-07, Minor) was checked against the lattice geometry: the vertical polarization lies along direct b, so the plane normal to it holds a* and c and not a. It stands.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 1999 quotation given under Wildes 2006; 2006 summary overstated | reattributed; C-004 marked corrected | 04_references/ref_2.md, citations.json | B-06, B-07 | no |
| 2 | PpPa of Fig. 4(c) 0.97 in two places, 0.98 elsewhere | 0.98 | group_B.md, 05_methods.md | B-03 | no |
| 3 | B-03 did not use that Fig. 4 is the t = 0 data or mention the p. 14 statement on what Pp includes; the low-Pa sentence did not say it assumed Pp = 0.98 | added | group_B.md, 06_synthesis.md | B-03 | no |
| 4 | Author replies not stated | added | group_B.md, group_C.md, group_D.md | B-07, C-10, D-01 | no |
| 5 | C-08 severity | Major to Minor; issue I-2 moved to section 4, I-3 renumbered I-2 | group_C.md, 06_synthesis.md, claims.json | C-08 | severity only |
| 6 | Header said partial with every listed source confirmed | all | 06_synthesis.md, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Not settled by any opened source: the two ordered phases (D-03, Cannot Evaluate; abstract only of C-001), and the checklist's expectation on moment-fit degeneracy (P-14), which is the review's judgement and is backed by its own recalculation.
