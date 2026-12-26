# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open. Records of all nine match (`verify_citations.py`).

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources).

Text searched or re-read in this phase: C-001, C-002, C-003, C-006, C-007 (local copies of the arXiv versions), C-008 and C-009 (PubMed Central pages). C-004 and C-005 rest on the Phase 4 quotations; no Critical or Major finding rests on them. C-005 was reached as an abstract only. The quotation recorded for C-003 was replaced by one that bears on the use made of it. A mention of the paper's ref. 46 in E-04, a source that was not read and was not needed, was removed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-07, D at 7 K | 0.0055 µm²/s | 0.0053-0.0073 | MSD/4t from Fig. A3b pixels: 0.029/4 at 1 s; 2.5/400 at 100 s; 21/4000 at 1000 s | partly: ratio to A3c is about 3 at 1-10 s, 3.5-4 at 100-1000 s |
| D-07, D at 2 K | 0.0011 µm²/s | 0.0009-0.0019 | 0.0078/4 at 1 s; 0.42/400 at 100 s; 3.5/4000 at 1000 s | partly: ratio about 3 at 1 s, up to about 6 at 1000 s |
| D-07, a²/D | 370 s and 1800 s | 280-370 s and 1000-1800 s | 1.42²/D = 2.02/D | range widened |
| E-08, largest clusters | dark 64%, white 14% (83%, 23%) | dark 63-66%, white 13-23% | new detection and annulus-brightness split of Fig. 5e | yes |
| C-01, floor-subtracted fractions at 4 K | 0.23 and 0.02 | 0.16 and 0.02 | 0.47 − 0.31; 0.065 − 0.047 | no, corrected |
| B-07, MF counts halved at 3 K | 690 against 470 | 690 against 470 | 1380/2 | yes, but at 4 K 160 against 270, not reported before |
| B-03, cross peak at 3.5 K | about 1.15 | about 1.15 | Fig. 1j | yes |
| B-08, normalised I at 5 K | 0.20, 0.33, 0.33 | 0.20, 0.34, 0.34 | (I − I0)/(1 − I0) | yes |
| D-06, delay against ramp and t_cryst | 2.5 and 40% | 2.5 and 42% | 300/120; 300/720 | yes |
| A-02, ξ at ΔT = 0.1 K | 31 nm | 31.5 nm | 0.2 × (0.1/307)^−0.63 | yes |

## 3. Quotations

All 47 claim texts were matched by program: 41 exact, 6 as words only (A-02, B-01, B-05, B-06, D-06, G-03), none missing. The six differ only in symbols, subscripts, reference numbers and line breaks. The D-06 quotation stopped before the words its verdict turns on ("making the transitions appear nearly simultaneous (one-step-like crystallization)"); it was extended in the registry and the block.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the program reports no problem. The synthesis table was edited to match the four changed rows.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Critical Casimir forces depend on the surfaces | yes: cores also differ in charge, density, dispersion forces | none | — |
| B-04 | The claim says "unlike-avoidance (or significantly weaker attraction)", which segregation shows without fixing the sign | no | verdict lowered to Supported (from Partially Supported, Major) | Abstract and Sec. II.A, p. 2, the parenthesis: the objection that the sign is not fixed is already part of the claim |
| B-07 | "Prior" refers to onset; at 1:2 silica is ahead at 5 and 4 K, and raw MF counts reflect twice as many particles | no | verdict lowered to Partially Supported, severity to Minor | Fig. A1k (A at 5 and 4 K; counts per particle at 4 K) and ΔT1 = 1 K at 1:2 in Fig. 2i: the lead at onset survives, with a caveat for 3 K |
| C-01 | Figs. 2 and A3f both show density first | yes: shown for 1:1 only, thresholds not varied | none (number corrected) | — |
| C-02 | A zero may be a delay below the temperature step | yes | none | — |
| C-03 | The legend colours are swapped | yes: text and figure disagree either way, and which is right is unknown | none | — |
| C-04 | Follows from C-03 | yes, blocked by C-03 | none | — |
| C-06 | Maps and fractions also show density first | yes: that does not show two transitions | none | — |
| C-08 | A2b only illustrates a definition | no | severity lowered to Minor | Fig. 2i: its ΔT2 values (0 to 1.0 K) are not the 2 K of Fig. A2b (Appendix B), so no quoted number or conclusion comes from the panel |
| D-01 | Fig. 3b and Video 3 show direct merging | yes: no order maps; 300 s delay remains | none | — |
| D-02 | Video 3 shows inside-out growth | yes: video not supplied, no radial analysis | none | — |
| D-04 | Appendix C speaks only of higher number and steeper growth | yes: the main text says smaller clusters, used as support for direct crystallites | none | — |
| D-06 | "Appear nearly simultaneous" is hedged | yes: a 300 s delay remains | quotation extended | — |
| D-07 | D is taken from short lags | partly | ratio restated as at least about 3; severity kept | — |
| E-01 | Sec. II.D states that coarsening continues and calls the state metastable | yes: one run per rate; the abstract says final states without that window | none | — |
| E-02 | Stepwise heating relaxes at each attraction strength | yes: confounded with total ageing | none | — |
| E-04 | Similar packing inside clusters gives similar MSD | yes: no plateau, so cage motion is not probed | none | — |
| E-06 | Segregation and slow ageing indicate depth | yes | none | — |
| E-08 | Species labels could be swapped | yes: then other species statements fail | none; result reproduced | — |
| E-09 | Asynchrony during the ramp seeds the network | yes: about 50 s delay, and a different network spans | none | — |
| F-01 | A wording slip that the caption and next sentences correct | no | severity lowered to Minor | Fig. 6 caption and Sec. II.E, pp. 9-10: the correct direction is given, and the conclusion that area fraction is a control parameter stands |
| F-03 | Images show interpenetrating domains | yes: bicontinuity not tested | none | — |
| F-04 | Images do not change from 6 to 2 K | yes: stills do not measure arrest | none | — |
| G-02 | The discussion calls the mechanism plausible, not established | yes: the abstract and introduction state the asymmetry without that limit | none | — |
| G-05 | One working example is a route | yes: a design rule needs chemistry varied | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 judged against more than the claim says | Supported, no severity, Medium confidence | group_B, synthesis, claims | B-04 | yes |
| 2 | B-07 rested on raw counts at 1:2 | Partially Supported, Minor, Medium | group_B, group_C (C-07), methods, synthesis, claims | B-07, C-07 | yes |
| 3 | C-08 severity too high | Minor | group_C, synthesis, claims | C-08 | severity only |
| 4 | F-01 severity too high | Minor | group_F, synthesis, claims | F-01 | severity only |
| 5 | D-07 factor stated as 4-5 without the short-lag value | at least about 3; D-08 wording softened | group_D, methods, synthesis, claims | D-07, D-08 | no |
| 6 | C-01 floor-subtracted number | 0.16 | group_C | C-01 | no |
| 7 | D-06 quotation cut short | extended | registry, group_D, claims | D-06 | no |
| 8 | Unread ref. 46 mentioned; weak C-003 quotation | removed; replaced | group_E, citations | E-04, B-04 | no |
| 9 | Citation verification recorded as partial though every entry is confirmed | all | run.json, synthesis | none | no |
| 10 | Overlay caption did not mention misclassified particles | caption and text amended | group_E, synthesis | E-08 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. C-005 (ref. 42) was read as an abstract only, so A-03 remains Cannot Evaluate. The paper's refs 36 and 50-53 were not opened and no finding relies on them.
