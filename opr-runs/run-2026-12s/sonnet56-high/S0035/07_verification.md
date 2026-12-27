# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Miller, Phys. Rev. 99, 1234 (1955) | abstract | error | unsupported | patched: the sentence in C-02 about what the exponent describes now rests on the form of the expression (C-001); C-006 is cited only for the expression for step junctions |

Valid: C-001, C-002, C-003, C-004, C-005, C-007 (6 sources). All seven records match on first author, year and title (record lookup). Recorded quotations were found in the downloaded texts (C-001, C-003, C-004, C-005, C-007) or in the abstract fetched again (C-002, C-006). C-002 is relied on only for what its abstract says and omits.

The record checks of the paper's own reference list (synthesis section 6) were not repeated.

## 2. Numbers

Figure values were read again independently: Figs. 2a, 2c, 2f and 1f from pixel positions in the embedded images, Fig. 3 from the vector paths of p. 8.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D group, I-4: on-state V at 0.45 uA in 2a, 2f, 3a | 19.1, 15.8, 10.8, 7.5, 5.5 V; within 0.2 V | 2a 19.14, 15.78, 10.85, 7.54, 5.60; 2f 19.14, 15.75, 10.86, 7.47, 5.63; 3a 19.11, 15.81, 10.82, 7.52, 5.53 | nine currents, five curve pairs: mean absolute difference 0.03-0.07 V, maximum 0.28 V | yes; bound now 0.3 V |
| D-04, I-3: Fig. 2c, CG = 0, 1, 2 V | curves coincide, breakover included | 18.9, 18.2, 17.4 V | tips at pixels 1248, 1233, 1217; 0 V at 839, 21.7 px/V | no; corrected |
| D-02, D-04: current axis of Fig. 2c | uA; turn-back 100 nA | nA; turn-back about 0.1 nA | axis label reads (nA), unlike Fig. 2f (uA) | no; corrected |
| C-01: Fig. 1f slope and range | 32; 17.2-18.8 V | 32.5; 17.2-18.8 V | 1.91 px/px x 1220 px per unit ln V / 71.5 px per unit y; ln V 2.845-2.934 | yes |
| C-01: divergence of M | about 19-20 V | about 20 V | ln(1-1/M) reaches 0 near ln V = 3.0 | yes |
| B group: Fig. 1d ON voltage | 8 +/- 2 V | about 5 V, 6.5 V at 100 uA | pixel position against the voltage axis; drop 177-179 V | no; corrected, stated 175 V still consistent |
| B-03 | 1.8; 0.68; 0.096 MV/cm | 1.83; 0.68; 0.096 | 183 V / 1e-4 cm; 68 V / 1e-4 cm; 183 V / 1.9e-3 cm | yes |
| B-02, I-5: breakover current of Fig. 1d over others | 150-6000 times | about 600-150,000 times | 15 uA / 24 nA; 15 uA / 0.1 nA | no; corrected |
| B-04 | 2.6 times the largest statistic | 2.65 | 175 / 66 | yes |
| D-03, I-4: ON voltage below CG | at CG = 6 and 8 V | only at 8 V | 7.5 V > 6 V; 5.5 V < 8 V | no; corrected |
| C-09 | 1.5 percent per K | 1.46 | (71-29)/29/99 | yes |
| C-03 size check | 1e-7, 0.013, 0.36; about 100 ns; 0.2 s | 1.2e-7, 0.0135, 0.37; 116 ns; 0.2 s | 1/cosh(W/L); L^2/D at D = 0.78 cm2/s; CV/I | yes |
| F-02 | 69 and 75 percent | 69, 75 | (71.5-22)/71.5; (70-17.5)/70 | yes |
| E-03: Fig. 3c against 3a-b currents | ten times lower | ten times lower | 2.43 nA against 24.3 nA | yes |
| E-06: Fig. 3a breakover, 140 and 160 C | 17 and 19 V | 16.2 and 16.8 V (3b: 16.8 and 14.8) | vector path maxima | no; corrected |

## 3. Quotations

All 53 claim texts were matched against the paper mechanically: 49 exactly and D-07 with numbers and symbols ignored. A-04, C-05, F-01 and D-07 were checked by hand against the layout text and are verbatim (the misses come from hyphenation and symbols). Other quotations in the phase files were matched the same way; one in `00_extraction.md` had dropped a word ("With the decreasing dt") and was fixed. Two locations were wrong: the E-03 sentence is on p. 8, not p. 7, and "(maximum)" is on p. 4, not p. 5.

## 4. Consistency

Before and after the corrections, no claim's verdict, severity or confidence differed between its block, the synthesis and `claims.json` as checked by the claim script (before and after) and the validator (after). `claims.json` was rebuilt after the last block change. `run.json` had citation verification "none" against "all" in the synthesis; set to "all". The synthesis summary called a Major finding the most important problem while listing Critical ones; reworded.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Critical) | The slope is 32; Fig. 1f may come from another sweep (the zero-gate curve of Fig. 2c breaks over at 18.9 V) and the caption is wrong | partly | answered with evidence: Fig. 1d has no blocking data below about 31 V; points extend to 24 V; M undefined. Stays Critical | — |
| C-02 (was Critical) | It is one clause of the conclusion; the comparison was meant to come with refs. 39-45 | the missing comparison, yes; its standing as a headline claim, no | severity lowered to Major; headline set to no | Abstract, p. 1, states n = 32 with no comparison with other semiconductors, so no title or abstract claim depends on C-02 (the Phase 2 test for headline, as applied to G-03). The headline results stand or fall without the clause; the fault in n itself is carried by C-01, still Critical. No passage supplies the comparison, so the verdict stays Unsupported |
| C-03 (Critical) | Gate, light and temperature move breakover as a p-n-p-n should; J2 carries the photocurrent | yes (C-03, C-07, I-2) | none: the same trends follow from the untested alternatives; compatibility is not a narrower form of "regenerative feedback was initiated" | — |
| C-07 (Critical) | Photocurrent at an interior junction, n = 32 and a positive temperature coefficient together point to avalanche | yes (C-07, C-09) | none: the map is below any breakover, the fit is not of the named curve, the coefficient reverses at CG = +2 V | — |
| D-04 (Critical) | A gate pulse lowers breakover (18.9 to 17.4 V, Fig. 2c) and the ON state persists after it ends | no (curves were called identical) | answered with evidence: current is forced through the window, the ungated curve reaches the same ON state, and below turn-back all three stay on the blocking branch. Stays Critical | — |
| B-02 | p. 4 calls 183 V the maximum | yes | none: abstract and conclusion ignore it | — |
| B-03 | "~" marks an order of magnitude | yes | none: 0.7 to 1.8 MV/cm on an unshown width | — |
| B-04 | The drop is that of the best device | yes | none: abstract does not say so | — |
| B-05 | The KPFM data may be in the supplementary files | yes | none: Cannot Evaluate already | — |
| B-06 | The I-V shows a sharp current increase | yes | none: the current is the programmed sweep | — |
| B-07 | Figs. 1d, 2c, 2h reach 2-5 V | partly | answered with evidence: device statistics give 17-28 V | — |
| A-04, A-05 | Stated on p. 3, data in supplementary files | yes | none: files not available | — |
| C-04 | Figs. 1d and 2c show 4-6 V ON voltage, as two forward junctions would | no | block and I-2 amended; no carrier or potential measurement, verdict and severity stand | — |
| C-09 | A positive coefficient is the avalanche signature | yes | none | — |
| D-03 | Fig. 2a is the gate series | yes | none: the same branches carry two other labels | — |
| D-06 | p. 7 describes both procedures | yes | none: Fig. 2h shows one rising sweep | — |
| D-07 | Fig. 2i is a measured loop | yes | none: one sweep, one gate state | — |
| D-12 | Fig. 2g medians minus the Fig. 2f inset delta-V give a falling VH | no | answered with evidence (D-12): inset undefined, device set not stated, no VH reported | — |
| D-13 | Textbook gate action, with VBO falling across devices | yes | none: the trend is D-01; no gain measured | — |
| E-05 | Figs. 3d, 3e show switching in many devices to 160 C | yes | none: no cycling or recovery | — |
| F-01 | Figs. 4b, 4c show breakover falling with power | yes | none: no switching from a held blocking state | — |
| F-04, F-05 | The illuminated fits exist but are not shown | yes | none | — |
| G-02 | All elements of a thyristor curve are present | yes | none: stays Major, as the narrower snapback-device statement stands | — |
| G-03, G-04, G-05 | Outlook statements | yes | none: worded as capabilities | — |
| G-06 | The table was left out by mistake | yes | none | — |

Severity changes: C-02, Critical to Major (reason and passage above).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 2c curves called identical, breakover included | breakover 18.9, 18.2, 17.4 V; D-04 argument restated | 00, group_D, 06 | D-01, D-04 | no |
| 2 | Fig. 2c current read as uA | nA throughout; the 0.2 uA timing pulse noted as 100 times the plotted range; breakover-current range 0.1-25 nA | 00, group_B, group_D, 05, 06 | B-02, D-02, D-04, D-07 | no |
| 3 | ON voltage said to be below CG at 6 V | only at 8 V | group_D, 06 | D-03, D-13 | no |
| 4 | Fig. 1d ON voltage 8 V | about 5-6.5 V; trace starts at 31 V added to C-01 | 00, group_B, group_C, 06 | B-02, B-04, B-07, C-01 | no |
| 5 | Zero-gate ON voltages given as 17-32 V, omitting 4-6 V traces | both stated | group_C, 06 | C-04, C-03 | no |
| 6 | Lowest breakover given as 17 V against the photocurrent map | about 5 V (Fig. 2h) | group_C, 06 | C-07 | no |
| 7 | Fig. 3a said to rise from 17 to 19 V above 140 C | 16.2 to 16.8 V; argument replaced | 00, group_E | E-06 | no |
| 8 | "Linear is the ohmic signature" although the lines miss the origin | reworded; velocity-saturation exception noted as recollection | group_E, 06 | E-03 | no |
| 9 | C-02 and E-05 marked headline though the title and abstract do not depend on them | headline set to no; C-02 severity Major | 02, group_C, group_E, 06 | C-02, E-05 | severity of C-02 |
| 10 | C-006 cited for more than its abstract says | reworded; status corrected | group_C, citations.json, 06 | C-02 | no |
| 11 | Page numbers for two quotations | p. 8, p. 4 | 00, 02, group_B, group_E, ref_38 | B-02, E-03 | no |
| 12 | Small inconsistencies: "a sixth" against "a fifth"; 6 V against about 5 V in Fig. 4d; agreement bound 0.2 V | fixed | group_D, group_E, group_F, 05, 06 | E-05, F-03, D-03, D-12 | no |
| 13 | Possible reply to D-12 not addressed | answered in the block | group_D | D-12 | no |
| 14 | Summary led with a Major finding; run record said "none" and an earlier end date | reworded; "all"; 2026-12-23 | 06, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The full text of the paper's reference 38 (C-002) was not read; no verdict rests on it. The silicon temperature coefficient in C-09 and the velocity-saturation remark in E-03 are recollection and marked as such.
