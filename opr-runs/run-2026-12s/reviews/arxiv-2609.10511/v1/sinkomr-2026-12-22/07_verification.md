# Verification log

Done in a fresh context: yes
Web access: yes (arXiv record lookup, Crossref, OpenAlex; zenodo.org blocked)

## 1. Sources

No source had an error and none could not be opened among those the review cites.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-002, C-003, C-005, C-006, C-007 (full text; quotations matched against the downloaded text), C-004 (abstract from OpenAlex, quotation matched) (7 sources). `verify_citations.py`: 7 matches. The numerical ranges attributed to C-005 and C-006 were checked against their Table I. The paper's data set [43] was not reachable; the review rests no statement on its contents.

## 2. Numbers

All recomputed with new code (scripts outside the review folder). Data were taken from the vector paths of Figs. 2, 3 and 4a-b, not read by eye.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, E-05 Phi at 10 K, ls = 0 / 4 um | 0.22, 0.28, 0.53 / 0.60, 0.63, 0.76 | same | Eqs. S8, S10, Table I | yes |
| E-01, E-03 data/Ohmic at 10 K | 0.59, 0.63, 0.74 | 0.59, 0.63, 0.74 | alpha/(ln a/2 pi rho0 (ns e)^2) | yes |
| E-01 data/Ohmic at 30 K, 11 and 12 um | 0.85-0.93 | 0.85-0.88 | same | no, corrected |
| I-4 signal/Ohmic | 60-100 %, above 30 K at least 85 % | 59-107 %, at least 83 % | same | no, corrected |
| D-03, I-1 18 um excess | 1-6 % at 30-55 K | 1-7 % | same | corrected |
| D-03 Fig. 4a curves | equal the Table I formula | exact T^2 formula (within 0.005 um) but Aee about 0.84, not Table I; up to 0.2-0.3 um from Table I values | fit of 1/lG^2 to the vector points | no, corrected |
| D-03 Fig. 4a at 60 K | about 0.55 um | 0.54-0.55 | tick positions | yes |
| D-05 lG, 11 um, 10-60 K | 2.60, 1.77, 1.30, 0.97, 1.01, 1.29 | 2.60, 1.77, 1.30, 1.00, 1.00, 1.37 | inversion of Phi | small differences, corrected |
| D-05 lG, 12 um | 2.64, 1.74, 1.21, 0.87, 0.92, 1.37 | 2.64, 1.75, 1.22, 0.88, 0.92, 1.27 | same | corrected |
| D-06 1/tau2 and Aee | 11 um Aee 0.65-0.75; 12 um 0.9; 18 um 2.5 | 0.6-0.75; 0.9; 2.5 | increments in T^2 | 11 um corrected |
| D-02 rho0 +/-5 % at 40 K | 6.8e11 to 4.5e11 or 1.4e12 | 6.5e11 to 4.2e11 or 1.3e12 | inversion | corrected |
| C-05 2 omega_c tau2 at 0.2 T | 4.1, 3.1, 2.2, 1.6 | 4.06, 3.10, 2.22, 1.59 | eB/m* and Table I | yes |
| C-05 lee at 10-40 K (11 um) | 12, 3, 1.4, 0.8 um | 13.7, 3.4, 1.5, 0.85 | vF hbar EF/(Aee (kT)^2) | corrected |
| C-05 Phi(0.2 T) with eta(B) | 0.96 | 0.958 | lG/sqrt(1+(2 wc tau2)^2) | yes |
| E-02 (lee/d)^2 at 10 K; 20 K | 6, 4, 1; 0.4, 0.3, 0.07 | 7.5, 5.2, 1.1; 0.47, 0.32, 0.07 | Table I per radius | corrected |
| E-03 momentum mean free path at 10 K | about 19 um | 18.8 um | vF tau_mr | yes |
| D-09 model minus data | +13 %, -10 %; RMS about 6 % | +15/+10 %, -11 %; 5.4 % | Table I model, 159 points | corrected |
| C-01 slip-curvature term; Gcorb check | about 2 %; 1e-5 at b = 0.01 | at most 2.2 %; 9e-6 | recomputed | yes |
| B-08 slopes at 10 K | 1.4, 1.2 kohm/T^2 per um | 1.44, 1.17 | Fig. 3 | yes |

New in this phase: local slopes dR/d(B^2) of the Fig. 2 traces (lowest T: 11 um 5.4 to 7.0, 12 um 7.0 to 9.0, 18 um 14.9 to 16.6 kohm/T^2; straight at 60 K). The full-range slopes reproduce Fig. 3, which checks the axis mapping. Inversion of the low-field slopes (B^2 <= 0.005 T^2) gives lG = 3.3, 3.2, 3.1 um at 10 K. Viscous contact drop for B-06: eta (1/Ra^2 - 1/Rb^2)/(pi ns^2 e^2), about 0.4 ohm (18 um, 10 K).

## 3. Quotations

All 35 claim texts were matched with `build_claims.py --paper`: 27 exact and 1 on words only. The other 7 (C-02, C-04, C-05, D-06, D-08, D-09, E-03) fail the plain match because of ligatures, symbols, page breaks or figure text; they were compared by hand with the extracted text and are verbatim (ellipses in C-04 mark omitted equations).

## 4. Consistency

Verdicts, severities and confidences of the blocks, the synthesis appendix and `claims.json` agree after the changes below; `claims.json` was rebuilt from the registry and blocks. Verdicts: 12 Supported, 16 Partially Supported, 5 Unsupported, 1 Contradicted, 1 Cannot Evaluate.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 (new) | the departure is at most 2 % of R | yes, block states the narrower form | none | — |
| C-05 | the SM speaks only of the B -> 0 coefficient | yes: the fit runs to 0.2 T and traces curve | answered with evidence | — |
| D-02 | rho0 comes from Hall bars (SM II.C) | yes: the data are not shown and Bph is scanned on Corbino data | none | — |
| D-03 | Fig. 4 is a constrained fit (Sec. IV, p. 6) | now yes: points where no alpha or no solution exists, caption says extracted | answered with evidence | — |
| D-04 | low-field alpha might collapse | yes: true at 10 K, not at 20 K | answered with evidence | — |
| D-05, D-06 | "within this constrained range"; high T is near the Ohmic limit | yes, narrower range stated | none | — |
| D-09 | priors are stated openly and ls is said to be fixed from Hall bars, not fitted | no | severity lowered Major to Minor | Sec. IV, p. 6 and SM Sec. IV: the conditions are listed and ls is not claimed as fitted; D-05 and D-10 already carry the effect on conclusions, so every conclusion stands with this caveat |
| D-10 | Aee constraint is stated; residual rates are free | yes: the Abstract states agreement without that caveat | none | — |
| E-01 | "bulk hydrodynamic" means bulk solution as against boundary terms | yes: the signal is mostly the Ohmic term | none | — |
| E-02 | the paper says the full boundary term is unavailable and keeps it as a systematic correction | yes: "correction" asserts a small size that is never estimated; a headline claim in narrower form is Major by the rubric | none | — |
| E-03, E-04 | the deficit orders with size as predicted | yes, stated in the block | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 2 traces were judged straight by eye; the vector data curve at low T | B-02 narrowed; C-05 and I-2 rewritten ("unlike Fig. 2" removed); headline table and summary updated | group_B, group_C, synthesis, methods | B-02, C-05, D-05, D-06 | B-02 Supported to Partially Supported, Major, High |
| 2 | "almost two orders" judged Contradicted although it holds against the sheet resistivity and the high-T annulus | narrowed | group_A, synthesis | A-03 | Contradicted to Partially Supported (Cosmetic), Medium |
| 3 | B-06 is a qualitative claim whose sign matches; Contradicted too strong | Unsupported, with a viscous-drop estimate | group_B, synthesis | B-06 | Contradicted to Unsupported (Minor), Medium |
| 4 | D-09 limitation is stated by the paper | severity lowered | group_D, synthesis | D-09 | Major to Minor |
| 5 | Fig. 4a said to equal the Table I formula | exact formula with different coefficients; missing-data points added | group_D, synthesis | D-03, D-06 | no |
| 6 | Numbers in section 2 marked corrected | corrected in blocks and synthesis | groups B, C, D, E, synthesis, methods | B-02, B-04, B-05, D-02, D-04, D-05, D-06, D-09, D-10, E-01, E-02, E-06 | no |
| 7 | Citation verification marked partial although all seven sources were opened and confirmed | set to all | synthesis, run.json | — | no |

The registry's claim texts needed no change. Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004 was read as an abstract only, and nothing rests on its formulae.
