# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Amoretti et al. 2022 (paper ref. [8]) | metadata | could not open (not attempted) | none | added to the table; the C-03 remark that rests on its title is marked unverified |
| C-007 | Mercaldo et al. 2020 (paper ref. [12]) | metadata | could not open (not attempted) | none | as C-006 |
| C-008 | Mercaldo et al. 2021 (paper ref. [17]) | metadata | could not open (not attempted) | none | as C-006 |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). The quotations of C-001 to C-004 were matched mechanically against the downloaded arXiv texts. DOI records of C-001 to C-004 and C-006 to C-008 match. C-005 has no Crossref record; its title, creator, DOI and file list were confirmed against the Zenodo record.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-08, COPY bound | 1.17 V at 200 uA | 1.17 V (sweep: about 1.08 V) | 200 uA × 5.86 kOhm | yes |
| D-08, current for 1.72 V | about 295 uA | 295 uA | NW1 sweeps | yes |
| D-08, Isw at 33.5 V | 235-240 uA | 240-245 uA | NW1 sweep at +33.4, +33.6 V | yes |
| D-09, OR bound | 0.77 V; 0.57 V in sweep | 0.775 V; 0.57 V | 210 × 3.69; NW2 sweeps, gate 2A at 13 V and 2B at 63 V | yes |
| D-09, current for 0.86 V | 235-240 uA | 237.5-242.5 uA | NW2 sweeps | yes |
| D-09, Isw with input B high | about 215 uA, above the bias | 165 uA at 62.8-63.0 V, 215 uA at 62.6 V (raw trace reaches 62.7 V) | NW2 gate 2B sweeps | **no; statement removed** |
| D-10, AND bound | 0.40 V | 0.396 V | 175 × (5.86 × 3.69 / 9.55) | yes |
| D-10, current for 0.47 V | about 270 uA | 270 uA | 97.5 + 172.5 uA on the retrapping branches | yes |
| D-11 | 0.53 V allowed; 0.71 V shown | 0.526 V; 0.707 V | 232.5 × 2.264; raw file | yes |
| D-06, NW1 current | about 101 uA | 101 uA | 260 − 159 mV / 1 kOhm | yes |
| D-06, Isw at pulse | about 170 uA | 170 uA at 34.8 V, 152 uA at 35.0 V | NW1 sweeps | yes, range added |
| D-06, resistor arm needed | 1.8 kOhm | 1.77 kOhm (1.45 for 150 uA) | 159 mV / (260 − 170) uA | yes, range added |
| D-07, raw output levels | 0 or 1.716 V, full output at part-way inputs | two single samples at 0.19 and 0.30 V; full output also at one low-input sample, so inputs and output are not read simultaneously | COPY file | **no; corrected** |
| D-02 to D-05, zero samples at input changes | every raw trace | diagnostic of a reset only in the OR files and the NOT bias column | logic files | **no; corrected** |
| D-04, NOT bias column | zero at each high-to-low step | zero at all five such steps | NOT file, column 13 | yes |
| E-05, NOT gain | about 0.03 | 0.032 | 0.16 / 5 | yes |
| E-09 | 0.18 mW | 0.181 mW | 210 uA × 0.86 V | yes |
| I-3, input step for COPY | 1.69 V | 1.69 V | 33.53 − 31.84 | yes |

`figures/iv_vs_tabulated_bias.png` was checked against the sweeps. The curves and reference lines agree; the legend gave the direction of the negative branch backwards and the figure was redrawn with it corrected. The E-04 network calculation was not recomputed; no Major finding rests on it.

## 3. Quotations

All 37 claim texts were matched against the paper's text: 35 exact. D-07 and E-09 are split across a column or page break; both were checked by hand and are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the blocks; verdicts, severities and confidences in the synthesis table were updated to match. No difference remains.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 to D-05 (reset) | The text says a hysteretic device needs a brief bias reduction; latching nanowire logic is run that way. | only in part | severity lowered, Major to Minor | Sec. 3B pp. 3-4 and SI p. 4 state the reset; the truth tables stand as clocked operation, and the missing waveform is a caveat the paper already flags. |
| D-06 (NOT switching) | The output is observed; swept Isw scatters and a gate step may switch NW1 early. | no | answered with evidence; unchanged | — |
| D-07 (analogue copy) | "By choosing an appropriate set point" means one preset amplitude is matched. | no | verdict Contradicted to Partially Supported; severity Major to Minor | Fig. 3 caption, p. 5, gives the narrower sense, which the trace shows. Abstract and Sec. 4 claim only truth tables, which do not depend on analogue copying. |
| D-08 (COPY values) | Wires or calibration changed; switching can occur below swept Isw. | in part | answered; "would not switch" weakened; unchanged | — |
| D-09 (OR values) | Same; input B might not switch the wire in any case. | in part | wrong Isw statement removed; unchanged | — |
| D-10 (AND values) | Table typing slip. | yes: the file name carries the same setting | unchanged | — |
| E-02 (complete set) | AND, OR and NOT are complete and each was realised. | in part | answered; unchanged (headline claim holds only in a narrower form) | — |
| E-01, E-03, E-08, C-04 | The paper says "can be", "candidate", and presents other gates as schemes; but the abstract states "enables the realization of all classical logic gates" and "scalability" without measurement. | yes | unchanged | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | OR input B said to face Isw of 215 uA, above the bias | removed | group_D, synthesis | D-09 | no |
| 2 | COPY output "already 1.716 V at part-way inputs" used as evidence; output levels overstated as two only | replaced by the observed levels | group_D, synthesis | D-07 | yes (with defence pass) |
| 3 | "Each raw trace" said to show reset dips | stated per gate | group_D, synthesis | D-02 to D-05 | no |
| 4 | Reset finding rated Major against the rubric's stated-limitation rule | moved to minor points | group_D, synthesis | D-02 to D-05 | severity only |
| 5 | NOT Isw given for the trace pulse only | 150-170 uA; Table 8 and trace pulse differ (35.0 against 34.8 V) | group_D, synthesis | D-06, D-12 | no |
| 6 | Figure legend direction | redrawn | figures | D-08, D-09 | no |
| 7 | Sources [8], [12], [17] relied on by title but not listed | added as unverified | citations.json, synthesis | C-03 | no |

Final sweep: no source was found to be in error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006, C-007, C-008 (paper refs. [8], [12], [17]): the remark in C-03 that, like [13], they appear from their titles to be theory and report no device voltage. The C-03 verdict also rests on [13] (C-004, opened) and does not depend on them.
