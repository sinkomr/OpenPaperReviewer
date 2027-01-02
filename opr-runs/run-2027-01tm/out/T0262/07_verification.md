# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Pfeiffer and Schooley 1970 | metadata | could not open | - | kept as unverified; the statement on SrTiO3 rests on it |
| C-015 | Xie et al. 2014 | metadata | could not open | - | kept as unverified; the statement on structural transitions rests on it |

Valid: C-001 to C-013, C-016 (14 sources). Record lookup: 16 of 16 records match (titles containing markup compared by hand: C-003, C-007, C-008, C-013). All 14 quotations were found in the source text and are within the word limit. Two weak quotations were replaced (C-009, C-011). Read again for Critical, Major or Contradicted findings: C-001, C-003 (Figs. 3, 4), C-005 (Fig. 3(b)), C-006, C-002. The C-003 preprint title differs from the published one, as its note says. The notice check on the paper's published record (Crossref) was not repeated: the lookup returned no readable record in this phase.

## 2. Numbers

Curves were re-extracted independently from the vector paths of arXiv v2 (`pdftocairo -svg`); Fig. 3(a) points were read from the panel render.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, transform | window unknown, taper or not | untapered, 2-14 T | FFT of Fig. 2(a) against Fig. 2(b): rms 0.3-0.7 % of peak at 0 and 2.08 GPa; Hann, Hamming 8-22 % | no: window can be identified |
| B-04, mass | 0.15-0.22 me | 0.206, 0.217 me | forward model, untapered, fitted to Fig. 3(a) | partly: 0.15 needs a taper that Fig. 2(b) excludes |
| B-04, other windows | none stated | 0.18 (2-10 T), 0.13 (2-7 T), 0.09-0.11 (2-6 T) | same, cut in 1/B; amplitude falls to under 0.1 of the plotted value for 2-6 T | - |
| B-04, quoted mass | A(10 K)/A(2 K) 0.80 vs 0.29 | 0.80 vs 0.29 | forward model at 0.075; 0.451/1.574 | yes |
| B-06, B-07 | TD 8-12 K, 13-20 K | 8.3 ± 1.5 K, 13.0 ± 1.2 K | Dingle slope at m* = 0.21, 0.22 | yes at the upper mass; ranges replaced |
| Methods table, intermediate TD | 27, 32, 34, 33 K | 27.4, 32.1, 33.8, 32.8 K | same, m* = 0.075 | yes |
| A-01 | ratios 3.74 ... 3.93; 84 % | 3.75, 3.58, 3.64, 3.67, 3.73, 3.94; 84 % | Fig. 1(a) paths | yes |
| A-02 | 2.2 to 1.5; 2-150 K flat | same | refit of Eq. (1) | yes |
| B-02 | factor 32 | 32 | 2.2e19 / 6.8e17 | yes |
| C-04 | 12.1 and 15.4 nm swapped | 12.1, 15.4 | sqrt(2.068e-15 / (2π Hc2)) | yes |
| C-05 | 0.047 me; 0.12 from swap | 0.047; 0.121 | 0.075 × 1.39/2.24; 0.075 × (15.4/12.1)^2 | yes |
| C-02 | width 0.09 to 0.18 K | about 0.09, 0.17 K | read from Fig. 4(a) | yes |

## 3. Quotations

All 35 claim texts were matched mechanically against the paper text: 29 exact, 5 as words only (C-02, C-03, C-05, C-06, C-08), 1 not found (E-05). The six were checked by hand against the extracted text: differences are line-break hyphenation and split symbols; all are verbatim. Other quoted phrases attributed to the paper were found in it.

## 4. Consistency

No differences after `claims.json` was rebuilt from the blocks and the synthesis table was edited for C-05 and C-06.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 (Critical) | The wording is hedged ("potential", "enticing") and other explanations are listed on pp. 4-5 | yes | none: abstract and conclusion still state that the data point to or imply it | - |
| D-06 (Major) | It is an outlook sentence ("suggesting") | yes | none | - |
| B-04 (Major) | The mass depends on the window; ours was different | partly | answered with evidence: Fig. 2(b) fixes the transform, and no window gives 0.075 with the plotted amplitudes | - |
| B-04 (Major) | Only the ratio matters; conclusions stand | yes | severity kept: a reported result of the analysis and its comparisons with other work must change, by a factor near three | - |
| B-06, B-07 (Major) | The rise, not the size, carries the argument | yes (B-08 Supported) | severity kept, same reason | - |
| C-05 (was Major) | The conclusion drawn, that the measured mass does not explain the drop, holds after correction | partly | severity lowered to Minor | Discussion p. 5 ("not explained well by the small changes in effective mass"), with the masses of p. 2 (0.075 to 0.070 me): a 38 % decrease would be needed, so the conclusion stands as written |
| C-06 (was Major) | A hedged aside; the paper offers another cause and concludes only that Hc2 is suppressed | no | severity lowered to Minor | Discussion p. 5 ("It is also tempting to consider ... surface superconductivity") and Conclusion, which names no mechanism for the Hc2 drop, so every conclusion stands |
| D-01 (Major) | Same mounting, sharp Pb transition, good medium; damping already rises at lower pressures | yes, in D-01 and D-02 | none: no release point, and the conclusion that pressure causes a band change relies on it | - |
| A-01 (Major) | The abstract says only "a trend toward" more insulating | yes | none: the body and conclusion state it and use it for the surface-conduction reading | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Mass range 0.15-0.22 included a taper that Fig. 2(b) rules out; window described as unknown | 0.21-0.22 me; window identified; other windows reported | group_B, 05, 06, figure | B-04, B-05 | no |
| 2 | TD 8-12 K and 13-20 K; "factor of two to three" | about 8 K and 13 K; about three | group_B, 05, 06 | B-06, B-07, B-09 | no |
| 3 | C-05 rated Major | Minor; block also gives the required mass from 0.21 me | group_C, 06 | C-05 | severity |
| 4 | C-06 rated Major | Minor; finding I-5 moved to the minor points | group_C, 06 | C-06 | severity |
| 5 | A-04 summary silent on the resistivity half of its text | summary says it is judged in A-01 | group_A | A-04 | no |
| 6 | Weak source quotations | replaced; note added to C-016 | citations.json, ref_6, ref_23 | B-09, E-03, D-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (ref. [16], pressure suppression of superconductivity in SrTiO3) and C-015 (ref. [24], structural transitions only at higher pressures). No verdict rests on either.
