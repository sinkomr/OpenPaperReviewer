# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Handa et al., Sci. Adv. 2024 (preprint) | full_text | error | unsupported | patch B-04, redo E-06 (Contradicted to Unsupported) |
| C-004 | Jeong et al., 2020 | metadata | could not open | | B-02 wording fixed; stays unverified |
| C-005 | Genco et al., 2025 | metadata | could not open | | stays unverified |
| C-010 | Austin et al., 2024 | metadata | could not open | | statements attributed to it softened (D-02, methods Topic 3) |
| C-011 | Genco et al., 2023 | metadata | could not open | | stays unverified |
| C-013 | Trovatello et al., 2022 | metadata | could not open | | checklist benchmark only; stays unverified |

Valid: C-001, C-002, C-006, C-007, C-008, C-012 (6 sources). C-008's quotation was corrected to the source's own spelling. Records: `verify_citations.py` matched all 12 entries with a DOI (first author, year, title; C-008's title compared by hand).

The record errors reported for the paper's reference list were rechecked against Crossref: refs. 18 (article 190901), 40 (volume 17), 42 (volume 303), 53 (pages 7673-7681) and 59 (pages 861-868) agree.

## 2. Numbers

The reviewer's scripts were rerun on the extracted points; Fig. 2g-i, Fig. 3c, Fig. S3 and the 2 ps spectra were also looked at as images. The extraction from the vector graphics was not redone independently.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, B-06, B-07 | 10-90 % rise 160, 340, 170 fs | 161, 340, 172 fs | t90 - t10 of Fig. 2g-i points: 51+110, 349-9, 100+72 | yes |
| B-06 | 90 % by about 350 fs at 1 V | 349 fs | threshold 0.9 x 3.8 % | yes |
| C-03 | 90 % at 0.71, 0.60 ps; 50 % at 0.21, 0.16 ps (10, 15 V) | 706, 597; 213, 161 fs | 5-point smoothing | yes |
| E-01, E-02 | 10-90 % widths 0.93 to 0.18 ps | 929, 819, 593, 535, 244, 177, 186 fs | t90 - t10 | yes |
| E-02 | time to 90 %: 1.3 to 0.12 ps | 1303 / 124 = 10.5; 1303 / 131 = 9.9 | about ten | yes |
| E-02 (added) | time to 50 % | 660 / 35 = 19; 660 / 32 = 21 | 0 V against 30, 25 V | added |
| C-04 | difference peaks 0.16 to 1.44 %, rise about 0.2 ps | same; 186-237 fs | gated minus 0 V | yes |
| C-06 | fraction left at 1.45 ps 0.77, 0.56, 0.38 | 0.23/0.30, 0.29/0.52, 0.55/1.44 | 10, 20, 30 V | yes |
| C-05 | refit residuals | identical | rerun of `run2.py` | yes, but see corrections |
| C-07 | refit residuals | identical | rerun of `run.py`, `run2.py` | yes, one case added |
| B-03 | pump 10 meV below gap; binding about 170 meV | 1.890 - 1.88 = 0.010; 1.890 - 1.723 = 0.167 eV | values in C-007 | yes |
| B-01, A-03 | 29 and 38 meV below the exciton | 1.715 - 1.686; 1.715 - 1.677 | | yes |
| E-05, I-2 | ref. 30 formation "1.6-2 ps" | 1.6 to 2.3 ps | source text | no, fixed |

## 3. Quotations

All 28 claim texts match the paper's text exactly (`build_claims.py`). The source quotations of the seven opened sources were matched mechanically; one (C-008) differed by a corrected typo and now follows the source. E-05 gives two locations; the wording quoted is the Conclusion's, and the Introduction's is more hedged, which the block now says.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; the synthesis table and counts were updated to match. No other differences were found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | The statement is literally true (the maximum is near 0.8 ps) and 1 V is much slower than 0 or 2 V | partly | answered; confidence High to Medium; Major kept, since the conclusion (p. 15) states a rise time of order 1 ps | — |
| C-03 | "Order of picoseconds" is order-of-magnitude wording; the signal still creeps at 1.5 ps | no | answered with Fig. 3c and S3b; confidence High to Medium; Major kept | — |
| E-01 | The WS2 traces themselves run from about 1 ps to about 0.1 ps | partly | Partially Supported (Major) to Supported: a headline claim cannot be Partially Supported and Minor, and the sentence holds as written | Fig. 3c (p. 12): the 0-5 V traces take about 1 ps to rise and the 25-30 V traces about 0.1-0.2 ps, by both measures, so "picosecond to femtosecond" stands |
| E-02 | With times from time zero the range is a factor of ten or more | partly | answered; Partially Supported, Major kept, since 10-90 % widths span only about five and the paper states no metric | — |
| E-04 | 2.4 ps is within "a few picoseconds" | no | answered; severity lowered, Major to Minor | p. 13: the quoted range, "from hundreds of femtoseconds to a few picoseconds", stands with ref. 32 moved to the slow group; its bearing on the doping account is carried by E-05 |
| E-05 | The paper only suggests the account (p. 4, p. 13); ref. 32's gate range was small and its pump far above the gap | partly | answered with evidence; the statement that doping should give a prompt rise in ref. 32 removed as too strong; Major kept, since the Conclusion drops the hedge | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 58: 10 % yield given as including resonant excitation; suppression in low-defect flux-grown monolayers omitted | rewritten | group_B, group_E, ref_58, synthesis, citations.json | B-04, E-06 | E-06 Contradicted to Unsupported (Minor) |
| 2 | E-01 verdict and E-04 severity (defence pass) | E-01 to Supported; E-04 to Minor; issue I-1 narrowed to B-06, C-03, E-02 and I-2 to E-05 | group_E, synthesis, ref_32, 05_methods | E-01, E-04 | E-01 Partially Supported (Major) to Supported; E-04 severity only |
| 3 | E-05 / I-2 overstated what ref. 32 implies | caveats of that source added | group_E, synthesis, ref_32 | E-05 | no |
| 4 | Ref. 30 range "1.6-2 ps" | 1.6 to 2.3 ps | group_E, ref_30, synthesis | E-05 | no |
| 5 | C-05 said the refit amplitudes were non-negative; the fixed-PA fits did not force this, and the 30 V residual is 12-15 % worse | stated | group_C | C-05 | no |
| 6 | C-07 omitted that with PA fixed, 4 ps fits worse at 30 V | added | group_C | C-07 | no |
| 7 | B-02 said refs. 31 and 53 were seen as search summaries (not so for ref. 31); garbled sentence | rewritten | group_B | B-02 | no |
| 8 | "Established usage" and a standard-practice requirement attributed to an unopened source | softened | group_D, 05_methods | D-02 | no |
| 9 | Limits list named the DOI of ref. 18 as a separate work; C-008 quotation altered | fixed | synthesis, citations.json | — | no |
| 10 | B-06, C-03, E-01 confidence | Medium | group_B, group_C, group_E, synthesis | B-06, C-03, E-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the statement about ref. 58 that was marked as an error; C-009 is used only as corrected.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 and C-005 (refs. 31, 53: similar induced absorption, B-02; fast formation, E-04); C-010 (ref. 18, background to D-02 and checklist item P-11); C-011 (ref. 15, slow formation, E-04); C-013 (ref. 16, checklist item P-10). No verdict of Contradicted and no Major finding rests on them.
