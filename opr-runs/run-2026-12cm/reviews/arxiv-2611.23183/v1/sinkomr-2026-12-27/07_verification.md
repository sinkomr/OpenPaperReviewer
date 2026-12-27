# Verification log

Done in a fresh context: yes
Web access: yes (several publisher hosts refused by network policy; source copies saved in this run were reread)

## 1. Sources

No source was found in error. `citations.json` holds all four.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002 (full text reread; quotations present; records match). Not opened beyond the record: C-003 (record matches), C-004 (no identifier). No verdict rests on C-003 or C-004; both stay unverified.

The reference-list record check reported in Phase 1 ([27], [35], [36], [44], [46], [55]) was not rerun.

C-001 was found to bear on a claim it had not been used for: the preprint already reports tension tests at 450-900 °C, the microstructure after them and Zone I/II hardness (F-01).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | m 0.14, 0.20 | 0.14, 0.20 | 1/7.2, 1/5.1 | yes |
| B-02 | m ≈ 0.15 from Fig. B2a | 0.155 | log10(150/105) | yes |
| C-05 | 358-361 and 153-212 kJ/mol | same | Q(kTm) × 8.314 × 1810 | yes |
| C-03 | N = 3 refit over 600-800 °C, about 13 | 13.5 (R² 0.99); five-point fit 10.27 (R² 0.78) | least squares on values read from Fig. 28; confirms which line is which series | yes; now stated as 13.5 |
| C-06 | ratio 2.1 | 2.08 | 23.9 / 11.5 | yes |
| D-01, D-02 | -0.81 to +0.44 GPa | same | Table 4, Zone II − Zone I; table image checked, first column pair is CG | yes |
| E-05 | differences and ratios 7.7, 13 | same | Table 2 | yes |
| E-06 | 14 to 100 times | 14, 16, 97 | 3.3/0.23, 3.5/0.22, 9.0/0.093 | yes |
| E-06 (added) | UFG/CG in [35] 1.8-3.5 | 1.76-3.49 | preprint Table 3 | yes |
| E-07 | Fig. 24 room-temperature points | 0.069, 0.087, 0.047, 0.038 | 300 dpi crop; equals Fig. 22c #150-1 to -4 | yes |
| Summary | 200-250 % at 750-800 °C | 150 °C series only; 450 °C series 70-160 % | Fig. 13a | no; corrected |

## 3. Quotations

All claim texts were matched mechanically against the paper's text. Seven had lost Greek letters, µ or the multiplication dot in text extraction (A-02, A-03, B-10, B-14, C-02, C-07, E-11); these were restored from page images. Claim texts that the text match then cannot find for that reason are correct against the page.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis tables were updated for every change below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 (Critical) | A slip in the abstract; Conclusion 1 and Sec. 4.2e state the correct direction | partly | none: the headline sentence is reversed and no narrower form of it holds. Sign survives dividing by n | — |
| C-03 | Over 600-800 °C the heterostructured series is lowest | partly | evidence updated; Major kept: published values tie | — |
| C-04 | Over one window the 450 series rises with N | no | answered with refit; Major kept: 150 series flat | — |
| B-02 | Lower elongation thresholds for superplasticity are in use | yes | confidence High to Medium (definition is a judgement) | — |
| B-08 | Flow stress is lower at RT to 600 °C after 450 °C ECAP | yes | none: at RT ductility rises, at 750-800 °C flow stress rises | — |
| B-09 | Meant for hot tension; holds in Fig. 13a and Table 3 | yes | none | — |
| D-01, D-02 | Sec. 3.4: "close or slightly higher"; lower at 600-750 °C in most series | yes | none: both must be narrowed | — |
| E-01 | The claim says resistance decreases, not that the criterion is exceeded | no | verdict raised to Supported | Fig. 24, Sec. 4.3: Zone II K exceeds Zone I K at every plotted condition |
| E-02 | Abstract context and Sec. 4.3 (i) restrict it to the deformed area after RT tension | no | verdict raised to Supported | Sec. 4.3 (i); Sec. 3.5 states the opposite Zone I trend itself |
| E-06 | The next sentence shows the data of [35] are meant | no | Contradicted/Major to Partially Supported/Minor | Sec. 4.3 p. 43 and Sec. 3.5 quote [35]; preprint Table 3 gives ratios above two in seven of eight states. No conclusion rests on the baseline: comparisons use Zone I and II of one campaign |
| E-07 | The room-temperature labels do not change the trend | no | severity Major to Minor | Fig. 24 with Table 2 values: 0.092 to 0.075 and 0.035 to 0.034 |
| E-08 | Sec. 3.5 states the correct trend; Zone I does rise | partly | Major to Minor, confidence Medium | Sec. 3.5 p. 31: unchanged to 750 °C, slight decrease at 800 °C |
| E-09 | Sec. 3.6 and Fig. 25c: low hardness and high K at 900 °C | partly | none: #450-4 stays near 0.04 | — |
| E-10 | GOST 6032 shows high susceptibility | yes | none: results shown for 900 °C only | — |
| E-11 | Pores are seen corroding (Fig. 31b) | yes | none: that is another test, and a ratio does not grow with uniform area; σ release not observed | — |
| A-04 | Published [35] may hold the EDS | yes (limit stated) | none | — |
| A-06, B-06, B-10, B-11, C-01 | Qualitative images, discussion hedges and deformation maps | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Priority marked Cannot Evaluate although C-001 reports part of it | Split into F-01 (Contradicted, Major) and F-02 (Cannot Evaluate) | registry, group F, synthesis, ref_35, citations | F-01, F-02 | yes |
| 2 | E-01, E-02 judged narrower than the claim and its context require | Supported | group E, synthesis | E-01, E-02 | yes |
| 3 | E-06, E-07, E-08 rated above what they change | As in section 5 | group E, synthesis | E-06, E-07, E-08 | yes (E-06) |
| 4 | B-02 confidence; A-01 rests on recollection | Medium; Low | blocks, synthesis | B-02, A-01 | no |
| 5 | Summary gave 200-250 % for all refined steel | Limited to the 150 °C series | synthesis | — | no |
| 6 | Fig. 13a conflict not noted under B-05 | Noted; Figs. B2 and 30 relied on | group B | B-05 | no |
| 7 | Claim texts missing symbols | Restored | registry, blocks, synthesis, claims.json | 7 claims | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 and C-004, used only as method benchmarks in the checklist (P-10, P-11, P-15, P-16) and Phase 5. The published version of [35] was not opened; A-04 and F-01 rest on its preprint, at Medium confidence.
