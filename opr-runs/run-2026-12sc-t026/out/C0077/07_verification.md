# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records were looked up with `verify_citations.py`: 9 matched; C-005 (year missing from the reference) and C-009 (published year against an arXiv identifier) were fixed by adding the year and the DOI. The records of C-012 to C-016 were looked up by DOI. For C-001 to C-011 the recorded quotation was matched against the copy saved in Phase 4 (all found).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Behnia and Aubin 2016 | full text | error | unsupported | reword D-04, D-05: the source does not say vortex entropy decreases on cooling |
| C-005 | Ao, mixed-state Nernst and Seebeck | full text | error | unsupported | redo E-04: the source supports the paper's attribution |
| C-008 | Ussishkin et al. 2002 | full text | error | unsupported | reword D-09 and finding I-4: the source treats only T above Tc |
| C-012 | Ri et al. 1994 | metadata | could not open | - | kept as unverified; nothing rests on it |
| C-013 | Ienaga et al. 2020 | metadata | could not open | - | same |
| C-014 | Lin et al. 2012 | metadata | could not open | - | same |
| C-015 | Bøttcher et al. 2024 | metadata | not opened (arXiv copy listed) | - | same |
| C-016 | Sochnikov et al. 2010 | metadata | could not open | - | same |

Valid: C-001, C-002, C-003, C-006, C-007, C-009, C-010, C-011 (8 sources). C-009 access corrected from full text to abstract. C-012 to C-016 were cited in the review without table entries and have been added.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 | 0.2248 T; 9188 nm^2 | same | 2.0678e-15/9.2e-15; (sqrt(3)/2) x 103^2 | yes |
| I-2, D-05, D-06 factor | 6.68 nV/(K Ohm) | 6.68 | 1.3806e-23/2.0678e-15 | yes |
| I-2, D-05 | dR about 1 kOhm at 20 K, 9 T | 0.97 kOhm | Fig. 2b traces, 2.17 to 3.14 kOhm | yes |
| I-2, D-05 | S_v < 0.0015 k_B | 0.0015 | 10/(6.68 x 1000) | yes |
| D-05 | 45 times below 70 K | 46 | 0.069/0.0015 | yes |
| I-2, D-06 | rho 150 Ohm at 55 K | 190 Ohm | Fig. 1d at 600 dpi, log axis | no, corrected |
| I-2, D-06 | predicted 33, 5, 0.1 nV/K | 110, 41, 14, 5, 0.1 at 60, 55, 50, 45, 30 K | 0.042, 0.0325, 0.025, 0.0205, 0.0063 x 6.68 x 390, 190, 85, 36, 1.9 | no at 55 K, corrected |
| I-4, D-10 | about 0.2 nV/K | 0.2 | 2 uV/K x 1e-4 | yes; tan(theta_H) below 40 K is an extrapolation, now stated |
| A-08 | 9 nV/K (S4a) against 55 (2c, 2f) at 30 K | 9 against 55-60 | Fig. 2f: 0.0063 x 6.68 x 1310; Fig. 2c trace about 0.06 uV/K | yes; 35 K added (47 against about 105) |
| I-1 | S/T 0.08 to 0.33 between 25 and 75 K | 0.07-0.33 | Fig. 2f | yes; but that range is not the claimed Bose metal, text changed |
| D-02 | about 100 times below | about 125 | 0.69/(0.07/12.8) | yes |
| C-03 | 30 K | 30 K | Fig. 1d markers 45 and 15 K | yes |
| C-08 | window 32 K to 56 K | same | Fig. 3b boundaries 55-87 and 21-77 K | yes |

Other figure readings rechecked: Fig. S4a values (9, 47, 124, 346 nV/K) agree; Fig. 1e, 1f marker temperatures agree; Fig. 3e points agree; Fig. S2c has eleven patterned curves. Fig. 2c was misread for C-05: the traces near 75-80 K turn over.

## 3. Quotations

All 47 claim texts were matched by `build_claims.py`: 45 exact, E-02 matching in words only (math symbols) and A-03 unmatched (a line-break hyphen, "zerotemperature"). Both were checked by hand and are verbatim.

## 4. Consistency

No differences between blocks and the synthesis table were found before the changes below. `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (Critical) | Excluding carriers narrows the channel; the paper says it uses the data to "constrain" (p.2) | partly: a constraint is not an isolation, and the exclusions are incomplete | none | - |
| F-02 (Critical) | The wording is "support"; a theory gives the same pattern; a complete theory is acknowledged as open (p.9) | yes, F-02 and F-04; the conclusions still name instantons | none; S/T argument restated | - |
| F-03 (Major) | Premise taken from theory | yes: cited sources give no entropy loss to a bath | none | - |
| F-07 (Major) | Dissipation controls warps in the cited model | yes: the identification with these films rests on a correlation with R_N | none | - |
| D-04 (Major) | The ratio falls about 50-fold to zero while dR stays near 1 kOhm, faster below 30 K | yes: the 25 K point is at the floor | wording of the 25 K step | - |
| D-05 (Major) | The floor bounds S_v 45 times below the 70 K value | yes | reply strengthened with C-005 | - |
| D-06 (Major) | The sentence covers AM and INS too, which stay resistive to 2 K, unlike the pristine film | no: only SC had been treated | verdict lowered, Unsupported to Partially Supported; severity kept, the SC window still needs narrowing | p.4, "For samples tuned to anomalous metallic ... and insulating ... ground states", Figs. 1e,f |
| D-07, D-08 (Major) | Evidence is in the Supplementary Information (p.6) | yes: it is not in the file | none | - |
| D-09 (Major) | h/2e oscillations exclude complete pair breaking | yes, in the strongest reading | C-008 wording | - |
| D-10 (Major) | "These observations" include h/2e oscillations, which a conventional metal lacks | only in the strongest reading | verdict lowered, Unsupported to Partially Supported; severity kept | p.4-5, "a substantial charge-2e transport": it distinguishes the state but does not exclude a parallel quasiparticle channel |
| A-06 (Major) | Zero Hall is offered as further evidence (p.14) | yes: a zero Hall signal does not bound a low-mobility channel | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-04 held that vortex motion adds to the Seebeck signal only through the Hall angle; the cited source has a counterflow term that moves vortices | E-04 rewritten; Minor point removed | group_E, synthesis, 01, 05 | E-04 | Contradicted (Minor) to Supported |
| 2 | C-05: "no tilted hill visible in Fig. 2c" was a misreading | rewritten | group_C, synthesis | C-05 | Unsupported (Minor) to Supported |
| 3 | D-06 ignored the AM and INS samples; resistance at 55 K misread | narrowed finding, numbers redone | group_D, synthesis, 00 | D-06 | Unsupported to Partially Supported |
| 4 | D-10 ignored that the oscillations are among the observations | narrowed finding | group_D, synthesis | D-10 | Unsupported to Partially Supported |
| 5 | B-05 Contradicted although the figure shows at least nine samples | which nine cannot be told | group_B, synthesis | B-05 | Contradicted to Cannot Evaluate |
| 6 | S/T compared with the theory over a range the paper assigns to vortices | restated for 10-25 K | group_F, synthesis | F-02 | no |
| 7 | C-004 and C-008 credited with statements they do not make | reworded | group_D, synthesis, ref_37 | D-04, D-05, D-09 | no |
| 8 | A-08 gave only the 30 K disagreement | 35 K added | group_A | A-08 | no |
| 9 | Vortex flow with little entropy also gives finite R and S, a point the review had not made | added from C-005 | group_D, synthesis | D-05 | no |
| 10 | Five cited sources missing from the citations table | added as unverified | citations.json, synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source for a statement marked above as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 to C-016 (paper refs. 21, 25, 34, 35, 36). They are only mentioned as cited by the paper; no verdict or severity rests on them. The published versions of the opened sources were not read. Figure values were read from rendered pages; no raw data were available.
