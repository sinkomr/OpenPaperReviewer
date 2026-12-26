# Verification log

Done in a fresh context: yes
Web access: yes (record lookup; sources read from the copies Phase 4 downloaded)

## 1. Sources

No source has the result error or could not open. The record lookup gave 9 matches of 9.

Valid: C-001 to C-009 (9 sources). Re-opened in this phase: C-001 (text and Fig. 2(e,f) of the preprint), C-002 (text), C-004 (term search for Jahn-Teller and octupole). The abstract-only sources (C-003, C-006, C-007, C-008) and C-009 were checked against the recorded quotation and reference notes, not fetched again. Some uses of [30] and [38] in the paper remain unjudged (their reference notes say Could not access); no finding of the review rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1: conductivity estimate | 12, 10; 8.6, 9.1 S/cm | 12.4, 10.2; 8.5, 9.2 | theta^2/rho_A from Fig. 4(g,h): 0.0055^2/2.43e-6; 0.0087^2/7.45e-6; 0.00437^2/2.25e-6; 0.005^2/2.72e-6 | yes; assumes unchanged anisotropy |
| D-01: angles from [41] | 1.0%; 0.01 to 0.03%; 9% | 0.97%; 0.009 to 0.028%; 9% | 2.25/233; 2.72/30000 and 7.45/27000; 2.72/30 | yes |
| C-05: Rs | 55 and 57 cm^3/C; 100 times | Co 41 to 55; parent 28 to 57 | V = 63.1 A^3 per f.u.; Rs = rho/(mu0 M), M from Fig. 4 right axis or the Sec. III B remanence | partly: factor is 75 to 100; corrected |
| C-10: ratio of maxima | 3.0 | 3.07 | 7.45/2.43 | yes |
| C-03: Fig. 3 against Fig. 4 | 2.9/2.3; 3.7/2.05; 5.1/2.75 | 2.85/2.3 = 1.24; 3.6/2.05 = 1.76; 5.3/2.75 = 1.9 | pixel reading of Fig. 3 at 600 dpi | small differences; corrected |
| E-04: parent low-temperature susceptibility | ten times | about 40 times (40 to 270 K); 10 times below 40 K | 0.6/0.015 | corrected |
| A-02: a contraction | 0.26% | 0.26% | (5.676 - 5.661)/5.676 | yes |
| B-05 | 29% | 29% | 1.28/4.4 | yes |

Figure values behind Major findings were read again from crops of Figs. 3 and 4 and from Fig. 2(e,f) of [41]; Fig. 4(g,h) and the [41] values agree with 00_extraction.md.

## 3. Quotations

All 33 claim texts were compared mechanically: 10 exact, 10 as words only, 13 not found (symbols, superscripts, two columns). Compared by eye with the reading-order text: B-03, B-05, C-05, C-09, C-10, C-11, C-13, D-01, E-02, E-03, E-04, E-06, E-07; all are in the paper. The words-only matches were not all checked character by character.

## 4. Consistency

No difference between blocks, synthesis table and claims.json after claims.json was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | Sec. III C says only "likely associated" | partly | none: abstract and conclusions state it flatly | — |
| B-07 | Text says "likely arises from spin canting"; a c-axis moment appears | yes | none: abstract states it flatly | — |
| C-02 | The hump exceeds saturation in the raw loops; the claim does not name a cause | partly | verdict raised to Supported, severity removed | Fig. 4(a,c) overshoot and Eq. 3: the claim is a stated residual that is visible without the subtraction; cause is judged in E-02 |
| C-03 | Fig. 3 is a longitudinal-subtracted sweep; rely on Fig. 4 | no | answered with evidence: the 1.8-fold claim itself rests on Fig. 3 | — |
| C-04 | The sentence is about the isotherms; magnetization also gives TS = 278 K | no | severity lowered to Minor | Fig. 2(a), Fig. 4(g): loss of signal at the reorientation stands; the temperature needs reconciling |
| C-09 | Fig. 3(b) cooling and Table I give 9 | yes | confidence lowered to Medium (data sets disagree) | — |
| C-10 | 9/2.35 is about 4 | yes; neither data set gives 4 between maxima | none | — |
| D-01 | Angles come from rho_zz of the measured bars (Fig. S1) | partly | verdict changed to Cannot Evaluate | Sec. III C, p.4, Fig. S1(d,e): the needed data exist but were not supplied, and [41]'s Co value looks mis-scaled; severity stays Major |
| D-02 | An angle rose; rho_xx anisotropy may differ | no | verdict changed to Unsupported | rho_xx is not reported (Sec. III C, p.7; Fig. 4 caption), so a contradiction needs an assumption; severity stays Major |
| E-02 | Analogy with Mn-rich literature, hedged "may originate" on p.5 | yes | none: p.6 states "can be attributed" | — |
| E-04 | Offered as a proposal | partly | none: Fig. 4(h) labels the phases | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Table I's 1.41 (headed rho_Add_xy) was compared with the text's zx value 1.7 | comparison removed | group_C, synthesis, extraction | C-02, E-06 | no (see 2) |
| 2 | C-02 judged a mechanism the claim does not state | Supported | group_C, synthesis, claims.json | C-02 | yes |
| 3 | C-04 severity too high | Minor | group_C, synthesis, claims.json | C-04 | severity only |
| 4 | D-01 Contradicted on a source with a doubtful unit, without the supplement | Cannot Evaluate, Low | group_D, synthesis, ref_41, claims.json | D-01 | yes |
| 5 | D-02 Contradicted on an unstated-in-paper quantity (rho_xx); summary and synthesis not conditional | Unsupported; assumption stated | group_D, group_E, synthesis, methods, ref_nagaosa, claims.json | D-02, E-01 | D-02 yes |
| 6 | C-03 said the paper gave no difference between the two extractions | p.4 longitudinal subtraction added | group_C, synthesis, methods | C-03 | no |
| 7 | Fig. 3 readings (3.7, 5.1, 267 K) | 3.6, 5.3, 269 K | group_C, synthesis | C-03, C-04 | no |
| 8 | Rs factor | 75 to 100 times | group_C, synthesis | C-05 | no |
| 9 | Susceptibility ratio | about forty times | group_E, synthesis | E-04 | no |
| 10 | C-09 confidence | Medium | group_C, synthesis, claims.json | C-09 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-003 and C-006 to C-008 were read as abstracts only.
