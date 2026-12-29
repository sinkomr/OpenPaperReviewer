# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014 (14 sources). All records match the identifier lookup (`verify_citations.py`). C-009 (Sondhi et al.) was named in the checklist without having been opened or entered in the table; it was opened in this phase and added. Recorded quotations were matched against the downloaded texts, or against the abstract from OpenAlex for C-002, C-003, C-006 and C-012. The quotation for C-004 did not show the values the review takes from it and was replaced by the sentences that do.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, Fig. S1(c) | 500 mV is 35–45% above 100 mV at ρ ≈ 0.4–0.75 | 14–52% above 100 mV, 0–35% above 50 mV, at plotted points | vector paths: −0.898 V: 0.90/0.59 = 1.52, 0.90/0.67 = 1.35; −0.895 V: 0.52/0.40 = 1.30, 0.52/0.51 = 1.03; −0.901 V: 1.45/1.20 = 1.21; −0.892 V: 0.32/0.28 = 1.14 | no, corrected |
| A-03, Fig. S1(c) | two lowest excitations agree within scatter | 100 mV is 8–28% below 50 mV at all eight plotted points, −0.928 to −0.907 V | 100/50 ratios from −0.928 V: 0.76, 0.90, 0.78, 0.78, 0.72, 0.87, 0.92, 0.77 | no, corrected |
| I-1, Fig. 3(c,d) | ρ_C 2.25 to 0.38; α 0.63 to 0.09; 1.07 and 0.50 at −0.71 V; 0.68, 0.56 where α = 0.43 | 2.25, 0.375; 0.626, 0.087; 1.07, 0.500 ± 0.036; 0.68, 0.565 | marker positions against axis ticks | yes |
| I-1, Fig. 3(a,b) | ρ_C 5.6, α 0.51 ± 0.07 at −1.5 V | 5.61, 0.505 ± 0.071 | same | yes |
| F-01, Fig. S4 | α 0.66 ± 0.04, 0.74 ± 0.05; ρ_C 4.4; top-gate 0.75 and 0.46 | 0.66, 0.74; 4.43; 0.77 and 0.48 | same | yes, two minor values corrected |
| C-02, Figs. S2(c), S3(c) | power law about 60–250 mK | about 60–250 mK; Fig. 3(c) inset 35 mK to 0.5 K | read by eye | yes |
| B-02, Figs. S2(a), S3(a) | superconducting-side traces flatten in both | flattening in S3(a); S2(a) traces mostly still falling | 450 dpi crops | no, corrected |
| C-08 | 1.75 error bars | 1.75 | (0.50 − 0.43)/0.04 | yes |
| C-07 | 1.1 error bars | 1.14 | (0.51 − 0.43)/0.07 | yes |
| C-10 | ρ_C falls by a factor of 6 | 6.0 | 2.25/0.375 | yes |
| D-03 | α ≈ 0.42 and 0.39 | 0.417, 0.386 | 1/2.4, 1/2.593 | yes |
| A-02 | 7.3 squares | 7.32 | (498 × 0.65)/(68 × 0.65) | yes |
| E-02 | 4.9 mT | 4.9 | 2.07e-15/(0.65e-6)² | yes |
| E-03 | l_e ≈ 8 nm | 8.2 nm | 1.05e-34 × 2.5e8 × 0.05/1.6e-19 | yes |

## 3. Quotations

All 40 claim texts were matched by `build_claims.py`: 34 exact, 2 as words only (D-02, D-09: symbols), 4 not found (C-09, D-05, E-03, E-04). The four were checked by hand and are verbatim; a figure or a line-break hyphen splits them in the text extraction. Claim quotations in the blocks behind Major findings were checked against the same text.

## 4. Consistency

The Headline lines of the blocks for A-01, B-05, C-05, F-01 and F-04 said yes while the registry said no; the blocks now follow the registry. The synthesis said citation verification was partial because background references were checked as records only; no statement of the review rests on their content, so it is all. Group A's verdict count was updated. After corrections, verdicts, severities and confidences agree between blocks, Appendix A and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-07 | The wording is "approaches" and "suggesting", and the top-gate family reaches 0.43–0.50 near the meeting point | yes, I-1 | none | — |
| C-08 | On the trajectory through the meeting point, Fig. 2(b), ρ_C = 1.07 and α = 0.50 | yes, I-1: both pass monotonically through the references | none | — |
| D-02 | Frame-gate data stop short of the meeting point, where ρ_C has started to fall | no | answered with evidence (I-1: the approach from that side is unmeasured) | — |
| D-03 | α falls toward 0.4–0.5 from both gate directions | yes, I-1: it continues to 0.09 without a feature | none | — |
| F-03 | "Connect" refers to exponents covered continuously in one array, and ρ_C may differ between material systems | yes, I-2: exponent alone does not identify a regime, and D-02, D-03 are narrowed | none | — |
| F-04 | "We associate" is a hedged reading, supported by Figs. 4 and S1(d) | yes, I-2: neither is measured at the crossing settings | none | — |
| A-04 | SMT traces have low resistivity, where 500 and 50 mV mostly agree, and the trends do not rest on SMT data | partly | severity lowered, Major to Minor | Fig. S1(c); Fig. 3(c,d): ρ_C and α already fall from V_FG = −0.80 to −0.71 V, and the overall changes are far larger than the excitation shift |
| B-02 | Fig. S2(a) traces keep falling over two decades; the crossings are far above the saturation values | no | severity lowered, Major to Minor | Figs. S2(a), S3(a): levelling is at 0.002–0.05 h/4e², while crossings are at 0.4 and above |
| C-02 | The paper says "finite range"; the headline example spans more than a decade | partly | severity lowered, Major to Minor | Fig. 3(c) inset (35 mK to 0.5 K); SM p. 8. The α trend (0.74 to 0.09) and the verdicts on D-01 and C-10 stand |
| C-06 | Device 1 shows the decrease as written; device 2 shows it for ρ_C and its α pair is inconclusive | no | severity lowered, Major to Minor | Figs. 3(a,b), S4(a,b): the sentence holds for device 1 |
| D-04 | "Toward stronger insulating behavior" is toward negative V_FG, where both devices show the rise | no | verdict changed: Partially Supported (Major) to Supported | Fig. 1(c) and Figs. 3(c,d), S4(c,d): ρ_C and α rise toward negative V_FG in both devices |
| F-01 | The top-gate families agree closely; two frame-gate points cannot show disagreement in α | no | severity lowered, Major to Minor | Fig. S4: top-gate values match Fig. 3; frame-gate α differs by about 1.3 combined errors |
| F-02 | The named trend, a decrease toward the metal, is reproduced | partly | severity lowered, Major to Minor | Fig. S4(b–d) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Excitation comparison read by colour sampling between points | Values from vector paths | 00, group_A, 05, 06 | A-04 | no; Major to Minor |
| 2 | SIT excitation test said to agree within scatter | Systematic 8–28% offset on the insulating side | group_A, 06 | A-03 | Supported to Partially Supported (Minor) |
| 3 | Saturation attributed to Fig. S2(a) as well as S3(a); the earlier paper's argument against heating omitted | Restated | 00, group_B, 05, 06 | B-02 | no; Major to Minor |
| 4 | Device 2 frame-gate α treated as opposite in trend; difference is about 1.3 combined errors | Restated as not confirmed | group_C, group_D, group_F, 06 | C-06, D-04, F-01, F-02 | D-04 to Supported; others Major to Minor |
| 5 | Short fit window rated Major | Rated Minor, with field context | group_C, 06 | C-02 | no |
| 6 | Sondhi et al. named but not opened or tabled | Opened, added as C-009 | 01, group_C, citations, 06 | C-02 | no |
| 7 | C-004 quotation lacked the values | Replaced | citations | D-02 | no |
| 8 | Device 2 top-gate ρ_C read as 0.75, 0.46 | 0.77, 0.48 | 00 | none | no |
| 9 | Block headline flags differed from the registry | Blocks follow the registry | group_A, B, C, F | A-01, B-05, C-05, F-01, F-04 | no |
| 10 | Main problems I-2, I-3, I-4 no longer Major | Moved to minor points; I-5 renumbered I-2; summary, sections 7–9 and appendices updated | 06 | as above | — |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several were read as abstracts or preprints (Appendix C of the synthesis).
