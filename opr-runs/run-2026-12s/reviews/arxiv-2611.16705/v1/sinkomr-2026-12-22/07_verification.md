# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | ten Kate et al., Phys. Rev. Appl. 24, 064005 (2025) | full_text | error | misattributed (title shortened) | patched to the journal title; argument unchanged |
| C-013 | Ueda et al., Phys. Rev. Res. 2, 033435 (2020) | full_text | error | misattributed (preprint title with journal venue) | patched to the journal title; argument unchanged |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-012, C-014, C-015, C-016 (14 sources). Records: `verify_citations.py` gave 11 matches, 4 year differences (C-006, C-007, C-011, C-016: preprint year against journal year) and one failed lookup (C-001, HTTP 429). Journal records of the four, and of the other journal articles, agree with Crossref; C-001 agrees with OpenAlex. The C-002 and C-015 records are arXiv matches. Quotations were matched mechanically against the downloaded preprint texts (13 of 13) and the OpenAlex abstracts (C-001, C-003, C-004).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-09, section 4 | drop 7 to 200 mK: 10-16 % (76 µeV), 20-27 % (55 µeV) | 10.4, 11.6, 15.6 %; 20.2, 21.9, 26.7 % (τ = 0.75, 0.8, 0.9) | finite-temperature one-channel current, BCS Δ(T), Tc = 550 mK, half peak-to-dip | yes |
| C-09 | Fig. 3e about 40 % (15.6 to 9.0 nA); Fig. S9c 2.37 to 1.65 µA | 42 %; 30 % | read from the rendered panels | yes |
| D-01, I-1 | ħv/Δ 0.4-0.8 µm | 0.38-0.77 µm | v = sqrt(2E/m*), E = 0.5-2 meV, m* = 0.09 m0 (assumed), Δ = 76 µeV | yes |
| D-02, I-1 | τ1, τ2 within 0.6 % in 73 of 89 points above 40 % | 73 of 89 | marker positions from the vector page, Fig. 3d | yes |
| D-06 | S7d: τ2 = 0, τ1 up to about 75 %; S8d: τ2 up to about 70 % | same; τ1 of S7d is about 65 % just before the end | figure re-read | wording adjusted |
| D-07 | S7c no plateau, S3b plateau, S8c one plateau, S6c weak shoulders | same | figure re-read | yes |
| C-08 | tick marks 30.5 pt, labels about 36 pt; 15.2 against 13.0 nA; flat from 150 mK | 30.5 pt, 35.6 pt; 15.2 / 13.0; 9.65 nA throughout | render at 500 dpi and vector marker positions, Fig. 3f | yes |
| C-07 | 7.4 to 4.6 nA; drops 65, 40, 25 % | 7.6 to 3.9 nA; 65, 49, 27 % | label scale, from 25 mK | no; corrected (ordering unchanged) |
| E-04 | hf/e = 9.3 µV, 0.12 Δ/e; no quantized sidebands in Fig. 4d,e | 9.31 µV, 0.122; none resolved | h × 2.25 GHz / e; panel re-read at 500 dpi | yes |
| C-04, C-05 | 18.5 nA; 10.2 nA at τ = 0.8 | 18.50; 10.2 | eΔ/ħ; × (1 - sqrt 0.2) | yes |
| B-02, B-05 | 2Δ/kTc = 3.2; 30/55 = 0.55, 30/82 = 0.37 | 3.21; 0.545, 0.366 | direct | yes |

## 3. Quotations

All 41 claim texts were matched against the paper's unformatted text: 33 exact, 8 not found by the program (B-02, C-05, C-06, C-08, D-07, E-07, E-10, F-03). All 8 were read by hand in the text and agree; the failures come from symbols, hyphenation and page or caption breaks.

## 4. Consistency

No difference remains between the scrutiny blocks, the synthesis table and `claims.json`, which was rebuilt from the blocks after the changes (41 claims; 17 Supported, 17 Partially Supported, 5 Unsupported, 2 Contradicted; 7 Major, 17 Minor).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The paper says "within the adopted model", "effective", and calls the values lower bounds | yes, the short-junction condition is never checked | none | — |
| D-02 | Number, ordering and gate dependence were not constrained (p. 5); sorting only labels the values | partly; the block wrongly called sorting a constraint | answered with evidence; wording corrected | — |
| D-03 | Three values rise smoothly with gate voltage | yes: degeneracy and no uncertainties | none | — |
| D-04 | Skewness visibly changes with gate (Fig. 3b) and the rise in τ1 is large | yes: near onset amplitude dominates and the values are not resolved | none | — |
| D-06 | Only two modes are considered for B and C because of the gate range; main-text results rest on device A | no | severity lowered (Major to Minor); verdict stays | SI S3, p. 13, last sentence, with Figs. S7d and S8d (still rising at the range end) and Figs. 3d, S6d: the sentence needs correcting, the main-text transmission results stand |
| D-07 | Device C shows a plateau at the same height; headline claims are shown on device A | yes, but device B has a conductance plateau and no supercurrent plateau, and SI S3 offers these data as the reproducibility test | none | — |
| C-09 | Worded as "consistent with"; switching dynamics is stated to affect the measured current | no | verdict lowered to the narrower form (Unsupported to Partially Supported) and severity lowered (Major to Minor) | p. 4, the paragraph after the claim ("Additionally, the measurement of the switching current is an underestimate...") and SI S4: the direction of the effect agrees with theory, and no conclusion on pp. 6-7 rests on the mechanism |
| E-04 | Modulation of MAR features is linked to a modified Tien-Gordon equation [76] | yes: [76] identifies it by quantized sidebands, none shown | none | — |
| E-10 | p. 6 says "suggests"; reference junction only weakly driven and asymmetry preserved | yes: the conclusion drops the hedge and no control separates the reference | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-09 rated Major, Unsupported | Partially Supported, Minor; issue moved to section 4; issues renumbered | group_C, synthesis, ref_29, claims.json | C-09 | yes |
| 2 | D-06 rated Major | Minor; authors' reply added; τ1 reading adjusted | group_D, synthesis, claims.json | D-06 | severity only |
| 3 | D-02 said sorting imposes the order | replaced by the cap on mode number and the common scale | group_D, synthesis, claims.json | D-02 | no |
| 4 | C-07 mode-2 values mixed the two axis readings | 7.6 to 3.9 nA; drops 65, 50, 27 % | group_C | C-07 | no |
| 5 | Two source titles | journal titles; status corrected | citations.json, synthesis | D-01, E-03 | no |
| 6 | Citation verification recorded as partial although every listed source had been opened | all | run.json, synthesis | none | no |
| 7 | E-04 did not say which gap gives 0.12 Δ/e | device A's 76 µeV stated | group_E | E-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Every source in `citations.json` is confirmed or corrected. C-001, C-003 and C-004 were read as abstracts only; [26] (C-003) is reported in the review as not judgeable for the τ dependence, and no finding rests on that.
