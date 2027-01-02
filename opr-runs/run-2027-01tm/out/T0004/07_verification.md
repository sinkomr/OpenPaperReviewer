# Verification log

Done in a fresh context: yes
Web access: yes (record lookup run again; source texts read from the copies downloaded for this review)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Gong et al., PRB 109, 024434 (2024) | metadata | could not open | none | stays unverified; C-08 remains Cannot Evaluate |
| C-011 | Swami et al., JMMM 624, 173022 (2025) | metadata | could not open | none | stays unverified; C-08 remains Cannot Evaluate |

Valid: C-001 to C-009 (9 sources). All 11 records match the registry lookup. The nine recorded quotations were found by text match in the downloaded preprints. C-001 was read further (energy table, moment direction, Hall data). The paper references listed in the Phase 1 triage were record-checked there only; no statement of the review rests on their content.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 RH | -6.2e-8 m³/C | -6.19e-8 | (7.66e25·1.90e-4² − 7.64e25·13.85e-4²) / [1.602e-19·(1.2037e23)²] | yes |
| C-03 ρxy(9 T) | -56 µΩ cm, ~28 × data | -55.7; data about +2 | RH·9 T; 55.7/2.0 | yes |
| C-03 ρxx(0), MR(9 T) | 5.2 mΩ cm; 0.002 % | 5.19; 0.0021 % | 1/(e·1.2037e23); σeσh(µe+µh)²B²/σ² | yes |
| B-02 RRR along c | about 1.3 | 1.28 | Fig. 3b right axis, 1/0.78 | yes |
| F-03 pairs | 40 | 40 | 80 coordinates parsed from Tables S2-S3 | yes |
| F-02 symmetry test | list not closed | no non-identity operation maps all 80 points, in either reading | script rerun | yes |
| E-05 DOS near EF | 1.1 against 0.7 | 1.15 against 0.78 | Fig. 8a pixels; lower half mirrored on upper, curves differ | yes |
| E-05 velocities | 25-30 % | 29 %, 31 % (third, fourth pockets); 5-9 % (first, second) | 4.62/3.59; 2.80/2.14 | yes, for two pockets |
| E-04 Fig. 2c,d | not rotated copies | confirmed | panel d rotated 90° and overlaid on c: outer arc and inner pockets differ | yes |
| D-02 ratios | Fig. 3 against Fig. 6 | earlier argument not valid | see section 6, item 1 | no, rewritten |

## 3. Quotations

All 51 claim texts were matched against the paper: 49 exactly, 2 (A-02, A-04) apart from symbols and subscripts, checked by hand and correct. No claim text was missing. Source quotations: 9 of 9 found.

## 4. Consistency

claims.json was rebuilt from the registry and blocks. The synthesis appendix was updated for the five changed claims. Group summaries of groups A, C and E were recounted. Totals: 23 Supported, 12 Partially Supported, 9 Contradicted, 5 Unsupported, 2 Cannot Evaluate; 13 Major, 14 Minor, 1 Cosmetic.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-08 | The claim says "among the considered configurations" and the earlier study tabulates them | no | verdict raised to Supported, severity none | p. 2, the claim's opening words, with [24] Table I (C-001); whether the order is real is carried by G-01 |
| C-03, C-04, C-05 | The red curve fits the data | yes | none: the quoted values cannot produce it | — |
| C-06 | "The later observation" is only the high-temperature negative slope, which agrees | no | verdict and severity lowered (Partially Supported, Minor) | p. 7, the sentence before the claim; the Hall conclusions rest on this paper's own curves, so stating the difference is enough |
| D-02 | Fig. 3d is H ∥ I, not the H ⊥ I direction reached at θ = 90° | no | argument redone with Fig. 6e; severity lowered to Minor, confidence Medium | Conclusions, p. 12: they use Fig. 3 field labels and AMR fold symmetry, neither of which depends on the angle zero |
| D-05, D-08 | Body text states the geometry limits | yes | none: the conclusions drop them | — |
| E-01 | The splitting argument uses the spin-space group, independent of moment axis | in part | severity lowered to Minor; the spin-orbit consequence added to E-06 | pp. 2-3, spin-space symmetry analysis; the sign-reversal conclusion is unchanged |
| E-04, E-05 | Plot settings could differ between panels | yes | none | — |
| E-06 | Band dispersions barely change with spin-orbit coupling | yes | none; moment-direction point added | — |
| F-02, F-04, F-06 | Nodes are listed, surface features and curvature peaks are shown | yes | none | — |
| G-01 | Introduction and conclusions call it a promising or candidate material | yes | none: the abstract says "establish" | — |
| G-02 | Spin-up surfaces have extra pockets and SI velocities differ | in part | block text corrected; severity kept | — |
| E-08 (Contradicted) | Sheet order may differ between main figure and SI | yes | verdict lowered to Unsupported (Minor) | Fig. 4e and p. 8 against Fig. S8: the butterfly sheet is third in one and second in the other, so the claim is not shown rather than contradicted |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 compared Fig. 3d (H ∥ I) with the θ = 90° point (H ⊥ I) | Argument now uses Figs. 3c,d, 6b and 6e | group_D, synthesis, 05_methods | D-02 | no; Major to Minor, High to Medium |
| 2 | C-06 judged the sentence as claiming full agreement | Judged as the high-temperature statement; mobility mismatch moved to C-05 | group_C, ref_24, synthesis | C-05, C-06 | C-06 yes |
| 3 | E-01 rated Major though the splitting argument does not use the group | Minor | group_E, synthesis | E-01, E-06 | no |
| 4 | E-08 rated Contradicted on inconsistent sheet labels | Unsupported | group_E, synthesis | E-08 | yes |
| 5 | A-08 held to a stronger claim than written | Supported | group_A, synthesis | A-08 | yes |
| 6 | Paramagnetic surfaces said to resemble spin-up | They resemble spin-down | group_D, group_G | D-08, G-02 | no |

Final sweep: no source is marked as an error, so none remains in use in that state.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 and C-011 (the CeGaSi and PrGaSi part of C-08). Published versions of the other sources were not opened.
Not verified: the coordinate convention of the Weyl points; the calculations themselves; what field history separates the field sweeps from the rotation scans (D-02).
