# Verification log

Done in a fresh context: yes
Web access: yes (some publisher and repository hosts blocked by network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Corrigendum to reference [61] | metadata | could not open | — | added to the table; kept as unverified and marked so in the synthesis; no finding rests on it |

Valid: C-001 to C-013, C-016 (14 sources). C-014 stays removed. The record lookup on the DOI entries reported 13 matches (C-001 to C-013). The quotation of C-001 was rechecked in the saved full text, the abstracts behind C-004, C-005 and C-006 (bases of Major findings) were re-read, and C-016 was added for the Zenodo record that E-05 relies on. For the other sources the recorded quotation was compared with the statement attached to it. The checklist cited C-014 and C-015 for indentation and scratch items; the sources meant were C-012 and C-013.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06 | 10.8 µm, 6.2 µm | 10.84, 6.20 µm | (6V/π)^(1/3), V = 8.735³ or 5³ µm³ | yes |
| B-03 | 130 and 690 voxels | 130, 691 | 0.0024 × 3.6e7 µm³ / 666 or 125 µm³ | yes |
| C-10, SAA1150 vs AA-350 | +17, -43, -15 % | +16.6, -43.5, -15.4 % | 0.204/0.175; 0.036/0.0637; 0.193/0.228 | yes; "close to", not identical to, the quoted 16.9, 40.5, 14.5 |
| C-10, vs SAA1100 | +6, -8, -1 % | +5.7, -7.7, -1.0 % | 0.204/0.193; 0.036/0.039; 0.193/0.195 | yes |
| C-10, vs as-sintered mean | +25, -36, -24 % | +25, -36, -24 % | means 0.163, 0.056, 0.253 | yes |
| C-13, cycle 1 | 92, 91, 92, 92 % | 91.7, 91.0, 92.3, 91.7 % | RD/(RD+UD): S900, SA900, SA1050, A | yes |
| C-13, cycle 2 SA900 | about 95 % | 95 % | 0.203/(0.203+0.032-0.022) | yes |
| D-02 | 0.253, 0.255 | 0.253, 0.255 | means of Fig. 20 | yes |
| C-01 | contact radius 1.1 µm | 1.12 µm | sqrt(2×2.5×0.25) | yes |
| B-04 | 1.2-2.8 % and 6.4-14 % | 0.9-2.3 % and 6.3-13.5 % on the saved crop | pixels below 0.55-0.8 of panel median | restated as about 1-2 % and 6-14 % |
| A-03 (added) | total depth S, SA | 0.229/0.244, 0.228/0.235, 0.234/0.227, 0.239/0.228 µm | Fig. 15 + Fig. 16, cycle 1 | new |

## 3. Quotations

All 47 claim texts were matched by script against the paper's raw text: 45 exact, 2 matching as words only (A-06, A-07, chemical formulae with subscripts), none missing.

## 4. Consistency

No differences after `claims.json` was rebuilt from the registry and blocks; synthesis tables updated to the same values.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | indentation depth at fixed load measures hardness | no | answered with evidence (no consistent change); kept Critical | — |
| A-04 | SA900 has no particles and SAA900 does | partly | answered with evidence; kept Major | — |
| A-05 | two size populations seen | yes, block | none | — |
| A-08 | EDX shows Ni-rich particles directly | no | severity lowered to Minor | Sec. 3.3, Figs. 12f, 13f; Sec. 4 states no overall composition, so its conclusions stand |
| B-01 | two methods give the same ordering | yes, block | none | — |
| B-03 | SA1100 images are nearly pore-free | yes, block | none | — |
| B-04 | CT lower at all four temperatures; images agree at 900 and 1150 °C | partly | answered with evidence; kept Critical: no passage says one coupon was measured twice | — |
| B-05 | mechanism is only an explanation | no | severity lowered to Minor | Sec. 4 states the porosity observation without the mechanism |
| B-06 | larger pores are rarer in SA1100 | yes, block | none | — |
| B-08 | smaller median size at 1100 °C, higher sphericity at 1150 °C | partly | severity lowered to Major; headline flag removed | Abstract (no statement on pore shape); Fig. 10 carries the compaction conclusion without Fig. 11 |
| C-05 | the AUD reduction is uniform | yes, block | none | — |
| C-09 | three of four aged samples beat AA-350 | yes, block | none | — |
| C-10 | the ranking holds | yes, block | none | — |
| C-11 | values are rounded | yes, block | none | — |
| C-12 | Sec. 4 names both samples; aging does not change pores | no | answered with evidence; kept Major, confidence Medium | — |
| C-13 | no conclusion uses the SA or A curves | no | severity lowered to Minor | Sec. 3.5 and Sec. 4 draw nothing from those curves; conclusions rest on Figs. 15, 16, 20 |
| C-14 | explanation only | no | severity lowered to Minor | Sec. 4 does not use internal stress |
| C-15 | three of four aged samples recover more | yes, block | none | — |
| D-02 | true at three of four temperatures; S traces are in Fig. A3 | partly | verdict Partially Supported, severity Minor | Sec. 4 says CoF "tends to increase"; Fig. 20 shows that at three of four temperatures |
| D-04 | side remark about bulk | no | severity lowered to Minor | abstract and Sec. 4 compare only aged samples with commercial NiTi |
| D-06 | explanation only | no | severity lowered to Minor | Sec. 4 states the CoF tendency without softening |
| D-07 | aged samples have lower CoF | yes, block | none (the mechanism restates a headline cause) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Severity of claims that no conclusion rests on | Major to Minor | group A-D, synthesis, claims.json | A-08, B-05, C-13, C-14, D-04, D-06 | no |
| 2 | B-08 rated as a Critical headline claim | Major, not headline | registry, extraction, group B, synthesis, claims.json | B-08 | no |
| 3 | D-02 called Contradicted although three of four temperatures agree | Partially Supported, Minor, confidence Medium | group D, synthesis, claims.json | D-02 | yes |
| 4 | A-10 judged on Af although the claim speaks of the peak | Partially Supported | group A, synthesis, claims.json | A-10 | yes |
| 5 | B-05 listed as blocked by B-04 although it lacks its own evidence too; D-06 blocked by D-02 | blocked-by removed or narrowed | group B, D | B-05, D-06 | no |
| 6 | B-04 and synthesis left out that the images agree with CT at 900 and 1150 °C | added | group B, synthesis | B-04 | no |
| 7 | C-08 missed that the order is monotonic up to cycle 100 | restated | group C, claims.json | C-08 | no |
| 8 | A-04 said both sources aged near 350 °C | temperatures and conditions stated | group A | A-04 | no |
| 9 | Checklist pointed to wrong citation ids; corrigendum and Zenodo record had no entries | fixed, C-015 and C-016 added | checklist, citations.json, synthesis | E-05 | no |
| 10 | AUD formula said to contradict the plots | stated as ambiguous | methods | C-11 | no |
| 11 | Pixel-fraction range did not reproduce on the saved crop | restated | extraction, group B, synthesis | B-04 | no |
| 12 | C-12 confidence High on a judgement about overlapping values | Medium | group C, synthesis, claims.json | C-12 | no |

Final sweep: no source is marked as an error; the two wrong citation ids in the checklist are replaced.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 (that reference [61] has a corrigendum; minor list only). References checked as bibliographic records only support no finding.
