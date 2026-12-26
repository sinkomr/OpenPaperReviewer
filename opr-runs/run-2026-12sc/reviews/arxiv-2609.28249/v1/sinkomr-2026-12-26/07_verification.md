# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the paper, not the reasoning behind the review)
Web access: yes

## 1. Sources

No source has the result error or could not open. C-005 had been logged as unverified (metadata only). Its abstract was reached in this phase through Europe PMC, and the statements citing it were narrowed to what the abstract shows (correction 4).

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources).

- Records: `verify_citations.py` reports 9 matches. It lists the erratum on C-008, already noted in the review; the erratum was not read.
- Sources behind Critical or Major findings, or behind findings lowered in this phase, were checked again: C-001 (copy of the manuscript read in Phase 4; x = 0.375 AlB2 only, 850 °C anneal without change), C-002 (criterion sentence), C-004 and C-009 (abstracts re-fetched from OpenAlex).
- C-003, C-006 and C-008: recorded quotation or statement compared with the manuscript or abstract.
- C-007 (abstract) supports only the subject of the cited paper. The review attaches no more than that to it; Eq. S2 was not checked in the source.
- C-005 (abstract) does not show what is normal practice. The review now cites it only as an example that column-position precision can be measured.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, Eq. S2 at 7.3 nm | 5.0 T; 1.26–1.94 times listed for the others; 1.3–2.7 times overall | 5.04 T; 1.26–1.94; 1.26–2.65 | √12 Φ0/(2π ξ d), ξ and d from Table S3 | yes (2.65 rounds to the stated upper value) |
| D-05, thickness giving listed values | 19–37 nm | 19.4–36.5 nm | d × predicted / listed | yes |
| D-10, ratio at 7.3 and 10.2 nm | 6.4; 2.9 | 6.38; 2.88 | H/(1.86 Tc) | yes |
| D-10, other criteria | about 5.5, 3.7, 6.8 | 5.55, 3.73, 6.83 | 1.6/(1.86×0.155); 2.0/(1.86×0.288); 1.5/(1.86×0.118); Fig. S9 re-viewed | yes |
| D-12, perpendicular ratios | 0.46, 0.59, 0.81, 1.14; factor 2.5 | 0.46, 0.59, 0.81, 1.14; 2.48 | H⊥/(1.86 Tc) | yes |
| A-09, x from Ag/La | 0.10–0.215; 0.17–0.30; 28–40 % vacant | 0.10–0.215; 0.167–0.30; 28.5–40 % | (Ag/La)/2; Ag/(Ag+1); (2−1−Ag)/2 | yes |
| B-03, Ag share of honeycomb sites at 0.20 | 10 % to 17 % | 10 %, 16.7 % | 0.2/2; 0.2/1.2 | yes |
| D-07, ξ at 29 nm from 0.66 T | 22.3 nm | 22.3 nm | √(Φ0/(2π×0.66)) | yes |
| A-02, c values from Fig. S1 | 4.02 to 3.96; 4.045 with LaGex; annealed 4.02, 3.98, 3.96 Å | same | Fig. S1b, c re-rendered at 300 dpi | yes |
| D-06, in-plane ξ of one film | about 235 and 46 nm | same | Figs. 4g, 5g re-rendered | yes |
| D-08, duplicated points | point for point after an axis shift | 15 points at matching positions with a near-constant horizontal offset | Fig. 5e, f re-rendered at 600 dpi and compared by eye | yes |

## 3. Quotations

The 39 claim texts were matched against `paper.txt` by `build_claims.py`: 38 exact, B-01 not found. B-01 was compared by hand with the Abstract: it is verbatim, and the match fails on a line break in "inversion-symmetry-breaking". The quoted phrase in the heading of synthesis finding I-4 (formerly I-7) was not the paper's wording and was corrected. Source quotations in `citations.json` were compared as described in section 1.

## 4. Consistency

No claim differed between its scrutiny block, the synthesis table and `claims.json` before the changes below. After them, `claims.json` was rebuilt from the registry and blocks and the three changed severities were updated in the synthesis.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Critical) | The wording is only "consistent with"; the spread is stated to characterize one field (Sec. I.B); 20 frames were registered and averaged (Methods C), and a width of about 16 pm is large for HAADF | yes: the paper gives no precision or reference, so the width cannot be assigned to the sample | none | — |
| B-02 (Major) | Local FFTs show doubled-c regions independently of the column fits | yes, in the block: origin and symmetry of those regions are untested | none | — |
| B-03 (Major) | Methods C claims only "relatively Ag-rich and Ge-rich" from Z contrast | yes: no intensity test, and the sign of every offset depends on the label | none | — |
| A-02 (Major) | As-grown films with longer c than the annealed LaAgGe points stay polar (Sec. I.A, Fig. S1) | yes: the longest single-phase value only equals the LaAgGe component of the 0.47 film | none | — |
| D-10 (Major) | Supplement S2.B gives the ratio with its midpoint values and says it depends on the criterion | yes: the Abstract states it without that and says "films"; a headline claim holding in narrower form is Major | none | — |
| E-01 (Major) | Direct growth, as tried, did not give the phase | yes: that does not test metastability | none | — |
| E-02 (Major) | Annealing changes the atomic-scale average structure | yes: control of local configurations is not shown | none | — |
| D-05 (rated Major) | The in-plane expression is stated to be phenomenological only | no | severity lowered to Minor | Supplement S2.B, after Eq. S2. The in-plane data are measured points (Figs. 4f, 5f, S9); the 2D argument uses ξ from the perpendicular fit and the Pauli ratios use listed fields, so correcting the fit description leaves every conclusion standing |
| D-08 (rated Major) | The trend and headline ratio do not need the 29 nm in-plane data | partly | severity lowered to Minor | Table S3 and Fig. 5f: ratios 6.4, 2.9, 1.75 at 7.3, 10.2, 14.5 nm keep the trend, and the Abstract's ratio is the 7.3 nm film. Replotting or dropping the 29 nm point leaves the conclusions standing |
| A-09 (rated Major) | The bounded range rests on the films' own two-phase boundaries, not on the bulk comparison | no | severity lowered to Minor | Sec. I.A and Figs. 1e, S2. The comparison is one clause of the Discussion; removing it changes no conclusion |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 rated Major although no conclusion depends on the fit formula | Severity Minor; reason added; finding moved to section 4 | group_D.md, 06_synthesis.md, claims.json | D-05 | no |
| 2 | D-08 rated Major although the trend and headline ratio stand without the 29 nm point | Severity Minor; reason added; finding and figure moved to section 4 | group_D.md, 06_synthesis.md, claims.json | D-08 | no |
| 3 | A-09 rated Major for a side comparison | Severity Minor; reason added; finding moved to section 4 | group_A.md, 06_synthesis.md, claims.json, ref_33.md | A-09 | no |
| 4 | C-005 unverified and used for a statement about normal practice | Abstract opened; statement narrowed to an example of measured precision, with the need for it marked as the reviewer's judgement | citations.json, group_B.md, 01_checklist_and_references.md, 05_methods.md, 06_synthesis.md, run.json | B-01 | no |
| 5 | D-04 and D-06 listed D-05 as blocking them, but each fails on its own evidence (D-04's ξ comes from the perpendicular fit) | "Blocked by" removed | group_D.md, claims.json | D-04, D-06 | no |
| 6 | Synthesis heading put non-verbatim words in quotation marks; D-10 summary likewise | Changed to the Abstract's "a factor of approximately 6" / "approximately 6" | 06_synthesis.md, group_D.md | D-10 | no |
| 7 | Major findings renumbered after moves | I-7 to I-9 became I-4 to I-6; cross-references updated | 06_synthesis.md | none | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining statement that C-005 is unopened.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004, C-005, C-006, C-007, C-008 and C-009 were read as abstracts only, and C-001, C-002 and C-003 as manuscripts.
