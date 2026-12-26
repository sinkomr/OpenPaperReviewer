# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Renninger, Z. Physik (1937) | metadata | error | misattributed (the DOI belonged to another paper) | dropped from B-03, P-14 and Topic 2; no argument depended on it |

Valid: C-001 to C-009, C-011, C-012 (11 sources). Records of the entries in use matched on lookup (the title of C-008 compared by hand). C-011 and C-012 had no quotation and were opened in this phase. The C-012 record carries an addendum, noted in the table. The medium recorded for C-008 diffraction (helium) was wrong in `04_references/ref_2.md`: the source used silicone oil.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, synthesis 4 | volume 2.3 % below ambient refinement | 2.34 % | 5.346 × 5.407 × 20.43 = 590.5; 1 − 590.5/604.67 | yes |
| A-04 | 50 K volume 0.54 % below 300 K | 0.54 % | 1 − 601.43/604.67 | yes |
| A-04 | 0.2 GPa gives about 0.15 % | 0.14 % | 0.2/140 | yes |
| A-04 | a, b 0.75-0.90 % below Crystal 2 | 0.74-0.90 % | Crystal 2 interpolated linearly to each pressure | yes |
| A-03 | printed formula gives 5.38 Å, cell is 3.8 Å | 5.38; 3.80 | √(5.35² + 5.41²)/√2; same /2 | yes |
| C-05, C-06 | zeros at 10.2 and 8.9 GPa; residuals to 0.017 | 10.17; 8.87; 0.017 | linear fits to the four orthorhombic points | yes |
| C-02 | residual at 10 GPa | 2.9 % of the 0.2 GPa value | 0.025/0.87 | yes |
| B-03 | (1 1 1) + (2 −1 −1) = (3 0 0); unreachable in I4/mmm | same | reflections allowed in I4/mmm have h, k, l of one parity in the orthorhombic cell, and so do their sums | yes |

The 10 GPa point of Fig. 4d,e was looked at again in the crop. The onset and zero-resistance pressures were checked against Fig. 2 of C-001.

## 3. Quotations

All 30 claim texts were matched against the paper text by `build_claims.py`: 28 exact, D-03 matching as words only, C-06 not found because of a line-break hyphen ("Am2mto-I4/mmm"). Both were read against the text by hand and are correct.

## 4. Consistency

`claims.json` was built from the blocks. The synthesis table was brought into line with the changed verdicts. Before the changes, D-01 was a headline claim judged Contradicted with severity Major, against the rubric's headline rule (`build_claims.py`).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | a/b and the 3 0 0 intensity fall smoothly together; a linear fit leaves little room for Amam | yes | none; the claim is unrestricted in temperature and resolved only to the step | — |
| C-02 | the 10 GPa residual is 3 %; both may vanish just above 10 GPa | no | verdict lowered in strength from Contradicted to Partially Supported; severity Major to Minor | Fig. 4d,e and Fig. S2 caption ("disappear above 10 GPa"): the data do not contradict the statement, and the conclusion about a direct transition is narrowed under C-01 whatever this point means |
| D-01 | "onset" is where superconductivity first appears, and it does so at 10 GPa | partly | verdict Contradicted to Partially Supported; severity stays Major | Fig. 1d (p. 9): the onset at 10 GPa supports the narrower statement; "bulk" is still not shown |
| D-03 | superconductivity is seen only at pressures where the structure is tetragonal | yes | none: no structure below 250 K at 10-12 GPa | — |
| D-05 | zero resistance starts at 16 GPa inside a wider tetragonal range; the claim is hedged | no | verdict raised to Supported; severity Major to none; confidence Medium | Fig. 1d (p. 9), zero-resistance points at 16-20 GPa against tetragonal points from 13.7 GPa at 9 K; cited Ref. [44] on p. 8. The conclusion survives as written; only the temperature part of its reason carries no weight |
| E-01 | charge order seen at ambient pressure down to low temperature makes Amam unlikely on cooling | yes (B-01, E-02) | none: not measured under pressure, and the conclusion says "not observed" | — |
| E-02 | the legend says A-ortho., p. 6 states the limitation, the 300 K diamonds are determined | partly | verdict Unsupported to Partially Supported; severity Major to Minor | Fig. 1d legend (p. 9) and p. 6: the labelling needs a correction; the consequence for the conclusions is carried by E-01 and E-03 (both Major) |
| E-03 | the map has points on both sides at several temperatures | yes | none: 9 K bracket is 7.0-13.7 GPa | — |
| E-04 | the claim is for stoichiometric crystals in helium; other results reflect sample and conditions | no | answered in E-04 and synthesis I-4; unchanged | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 judged Contradicted though a narrower form stands | Partially Supported, Major | group_D, synthesis | D-01 | yes |
| 2 | D-05 lowered although the paper's Fig. 1d and cited work carry it | Supported; former I-4 removed, note added to synthesis section 2 | group_D, synthesis | D-05 | yes |
| 3 | C-02 judged Contradicted on a residual within the pressure step | Partially Supported, Minor; I-2 rewritten around C-01 | group_C, synthesis | C-02 | yes |
| 4 | E-02 judged Unsupported although the diamonds are determined and the legend states the limit | Partially Supported, Minor | group_E, synthesis | E-02 | yes |
| 5 | E-05 judged Contradicted although the statement holds through other references | Partially Supported, Minor | group_E, ref_5, synthesis | E-05 | yes |
| 6 | Wrong DOI for Renninger (1937) | citation removed | group_B, checklist, methods, synthesis, citations | B-03 | no |
| 7 | E-06 relied on unopened Refs. [36-38] | cites C-006 for polymorphs | group_E | E-06 | no |
| 8 | Wrong pressure medium for C-008; incomplete one for C-003 | corrected | ref_2, ref_5 | none | no |
| 9 | Synthesis did not say that the paper answers E-04 with sample and conditions | added | group_E, synthesis | E-04 | no |
| 10 | Figure crop cut the pressure axis label | re-cropped from the paper | figures/fig4de.png | C-01, C-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (C-010 appears only as a removed entry).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Preprint versions were read for several published works, and for long sources only the passages used.
