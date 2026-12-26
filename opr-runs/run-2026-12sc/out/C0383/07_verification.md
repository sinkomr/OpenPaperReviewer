# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Reyes et al., AMKID, arXiv:2512.14905 | full_text | error | misattributed | year corrected from 2026 to 2025; no finding changes |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009 (8 sources).

The record lookup reported year differences for C-003 and C-004 (published year against preprint year); both published records were confirmed by Crossref. The recorded quotations of all nine sources were found in the text or abstract. C-001 to C-004 and C-009, which Major findings lean on, were opened again for the statements attached to them. C-001 is dated after the paper and shares authors with it, so it is not an independent check. C-003 is cited for a negative finding (no loading in pW), which a text search of the preprint confirmed; its quotation only identifies the passage read. Ref. 27 of the paper, mentioned in D-02, was not opened and no finding rests on it; the sentence now says so.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | 99.7% | 99.72% | 11,576 / 11,608 | yes |
| B-01, B-02, I-4 | 91.2% overall | 91.18% (91.4%) | 11,576 / 12,696 (11,576 / 12,664) | yes; second figure added |
| B-01 | cap 91.7% | 91.67% | 11 / 12 | yes |
| D-03, I-1 | η 0.34 to 1.3 | 0.35 to 1.27 at 150 GHz; 0.34 at 200 GHz | η = 2Phν / (NEP² − 2P²/Δν), ν = 850 GHz | yes |
| D-03 | per resonator 0.5, 0.6, 0.7, 0.9 | medians about 0.48, 0.60, 0.72, 0.87 | same, all plotted points | yes |
| D-03 | curves 9% apart; bunching 40% | 8.9%; 37% | NEP at 66.9 pW, η = 1 and 0.75 | yes |
| D-03 | recombination about 7% | at most 7.3% | sqrt(1 + 2Δ/(η_pb hν)) − 1, Δ = 1.76 k × 1 K, η_pb = 0.57; less where bunching matters | yes |
| D-02, I-2 | factor about 6 in power | 6.25 | (1e-15 / 4e-16)² | yes |
| C-02 | dips removed 21, 33, 14, 9% | 20.6, 33.2, 13.9, 8.8% | 1 − 10^(−d/20), d = 2.0, 3.5, 1.3, 0.8 | yes |
| C-04 | factor of 2 | 2.0 | 1.48e4 / 7.4e3 | yes |
| B-04 | 1.4 octaves | 1.38 | log2(0.7527 / 0.2897) | yes |

The NEP points were re-digitised from the embedded image with the same pixel method and agree with the Phase 0 table. Dip depths were read again from the page image, and Qi values from the figure.

## 3. Quotations

All 31 claim texts were matched by program against the paper text: 29 exact, 2 as words only (C-07, D-02: symbol and superscript breaks), both checked by hand and verbatim. None missing. Locations of the Major claims were checked and are right.

## 4. Consistency

No difference between blocks, synthesis table and claims.json was found before or after the changes; claims.json was built by program from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | 99% counts fabricated resonators; network 9 was lost to a scratch | yes, B-01 and I-4 | none (the body itself gives ">90%" for the whole array, and the abstract drops the condition) | — |
| C-02 | "comparable" is qualitative; depths differ as much within an inductor type as between types | partly | confidence High to Medium; verdict and severity kept (Fig. 6 depths differ up to fourfold at one load) | — |
| C-04 | all four curves fall with load | yes, in the strongest reading | none: the claim is about the size of the differences, and no variation is measured | — |
| C-05 | the spread shrinks in absolute terms as load rises | yes | none | — |
| D-02 | loaded noise is far above dark noise down to 1 Hz | partly, strongest reading | confidence High to Medium | — |
| D-03 | "under loading" the points follow the 0.75 curve closely | no | answered with evidence; confidence High to Medium | — |
| D-04 | it is only a projection, and a design simulation in Ref. 11 gives 93% | partly | severity Major to Minor | Sec. 4.2 words it as "projected"; Sec. 6 and the abstract do not use it, so their conclusions are unchanged |
| D-05 | optical response with photon-like noise shows the chain works | yes | none | — |
| D-06 | the paper calls its results preliminary (Secs. 4, 5) | yes | none: the Conclusions say "confirms" without that limit | — |
| E-01 | frequency shift and two NEP spectra agree | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 rated Major although no conclusion uses the figure | severity Minor; moved from I-1 to the minor points | group_D.md, 06_synthesis.md | D-04 | no (severity) |
| 2 | D-04 listed as blocked by D-03 although it fails on its own | blocked-by removed | group_D.md | D-04 | no |
| 3 | Confidence High for judgements experts could weigh differently | Medium | group_C.md, group_D.md, 06_synthesis.md | C-02, D-02, D-03 | no |
| 4 | D-03 did not state the authors' best reply | added | group_D.md, 06_synthesis.md | D-03 | no |
| 5 | Synthesis said the paper does not discuss collisions; it mentions trimming against them | reworded | 06_synthesis.md | D-06 | no |
| 6 | Shorted pair said to have the lower NEP at all loads; Res 3 is higher than Res 1 at 47.5 pW | "mostly" lower | group_A.md, group_E.md, 06_synthesis.md | A-03, E-01 | no |
| 7 | Plain-language summary gave 91% as the chip's success rate without condition | stated as found working in these tests, with the later location of network 9 | 06_synthesis.md | B-01 | no |
| 8 | AMKID preprint year | 2025 | citations.json, 06_synthesis.md | A-01, B-01, B-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its wrong form.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-005 and C-006 were read as abstracts only. Refs. 14, 15, 18, 20 and 27 of the paper were not opened; no statement of this review rests on their content.
