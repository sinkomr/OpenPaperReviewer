# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Wang et al., J. Alloys Compd. 902, 163623 (2022) | metadata | could not open | none | kept as unverified; A-05 rests on the paper's own Sec. 3.1, not on this source |
| C-008 | Suzuki et al., Science 365, 377 (2019) | metadata | could not open | none | kept as unverified; F-03 stays Cannot Evaluate |
| C-009 | Published version of the reviewed paper | metadata | could not open | none | kept as unverified; used only for the notices line |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources).

The record lookup (`verify_citations.py`), rerun after a pause, matched all 9 records, including the two arXiv records that had failed earlier on a rate limit. For C-001 to C-003 the downloaded full texts contain the recorded statements (transition temperatures, velocity, 62 kOe transition, five transitions to 26 T, RRR of about 30 and 44). For C-004 and C-005 the abstracts were reopened because A-02 uses them for the structure type as well as for the recorded temperature quotations; both give Cmcm. The C-006 abstract supports its uses in C-06 and C-08. A search of the arXiv API for the title of C-008 returned other works only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-02 largest MR | about 125 % | 125 % (Dy, 90 kOe) | Figs. 5f–10f re-read at 300 dpi: Gd 120, Tb 68, Dy 125, Ho 92, Er 63, Tm 62 % | yes |
| A-06 Gd RRR | about 27 | 27.5 | Fig. 5b: 22.0 / 0.80 | yes |
| A-07 volume uncertainty | about 0.5 Å³ | 0.47 Å³ | 248.05 × 0.02/10.52 | yes |
| B-01 signs above 50 K | b +7.7, c −1, a −3.7 | same | Fig. 3a re-read | yes |
| B-04 areas | 3.4e-2, 2.6e-2 Å⁻² | 3.38e-2, 2.60e-2 | 2πeF/ħ with F = 354, 272 T | yes |
| B-04 fractions | 2.0 %, 1.4 % | 2.0 %, 1.4 % | 0.0338/1.70; 0.026/1.88 | yes |
| C-14 Er H∥c at 55 kOe | 6.0 µB | 6.0 µB | Fig. 9e re-read | yes |
| D-02 Tm ratio | 2.06 | 2.07 | 5.3 / (34.7 × 1.16/15.75) | corrected |
| D-03 Tb factor from 37.4 K | 1.62 | 1.62 | 37.4 / 23.13; 37.4 K is the label in Fig. 6c | yes |
| D-04 ratios | 0.79, 0.47, 0.71, 0.41 | same | θavg / (−66 × dG/15.75) | yes |
| D-06 θb(Er) from Fig. 13d | +4 to +5 K | about +4 K | slope through (200 K, 16.7) and (300 K, 25.2) | corrected |
| D-06/D-08 B20, B22 table | five compounds | same | B22 = 5kB(θa−θc)/K; B20 = −5kB(θb−θp)/K | yes |
| D-09 inverse of mean vs mean of inverses, Dy | 5.6 vs 9 | 5.6 vs 9.4 | χ = 0.37, 0.08, 0.08 | yes |
| E-04 | 11 % | 11.0 % | 39.1/354 | yes |

## 3. Quotations

All 53 claim texts were matched against the extracted paper text with `build_claims.py`: 52 exact. C-05 did not match because the extraction interleaves a page break and Table 1; it is verbatim in the running text (Sec. 4.1) and belongs to no Major finding.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-02 | Sec. 1 words the range as "on the order of 60–150% depending on the R atom"; an unplotted orientation could reach 150 % | partly: no plotted data reach 150 %, and the abstract and Sec. 5 state it as a range | none; headline claim survives only in a narrower form, so Major | — |
| A-05 | The paper says only HoAlGe was refined from single-crystal data and offers the other evidence as indirect | no | severity lowered (Major to Minor) | Sec. 3.1, "Whereas we only measured single crystal diffraction on HoAlGe": the limitation is stated, the ordered HoAlGe refinement stands, and neither abstract nor Sec. 5 carries the family-wide statement |
| D-04 | The claim is comparative: θavg follows dG far better than TN does, and RKKY is only "supported" | partly | severity lowered (Major to Minor); verdict unchanged | Sec. 4.1, Table 1, Fig. 11b: θavg monotonic in dG, TN not; rms departure 8 % against 27 % of the Gd value; not repeated in abstract or Sec. 5 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 rated Major although the paper states the limitation | Minor; moved to Section 4 of the synthesis | group_A, synthesis, claims.json | A-05 | no |
| 2 | D-04 rated Major although no headline or concluding statement depends on it | Minor; moved to Section 4 | group_D, synthesis, claims.json | D-04 | no |
| 3 | A-08 judged Contradicted, but a numerical and a multi-scan correction are not exclusive | Cannot Evaluate, Medium confidence | group_A, synthesis, claims.json | A-08 | yes |
| 4 | Tm ratio rounded wrongly | 2.07 | group_D | D-02 | no |
| 5 | θb(Er) range read slightly high | about +4 K | group_D | D-06 | no |

Final sweep: no source was marked as an error, so none needed removing.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 ([22]'s report of disorder in DyAlGe and HoAlGe, known here through the reviewed paper's description and the record title; A-05); C-008 (whether [9] reports the "exceeding 1000%" figure, and the search-summary remark that it is per radian; F-03); C-009 (content of the published version). No Critical finding, Major finding or Contradicted verdict rests on any of them.
