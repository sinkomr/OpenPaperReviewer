# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Lifshitz and Bykov 1995 | none | could not open | none | stays unverified; no verdict rests on it |
| C-011 | Kaifu 1988 | none | could not open | none | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010 (9 sources). Quotations of C-001 to C-006 were matched in the saved source copies; those of C-007, C-008 and C-010 against the OpenAlex abstracts. Record check: 10 of 11 match; C-007 differs only in how the registry writes the first author's family name. The C-001 text was rechecked for the dark states at Gamma (E1 at q = L; E4, E5) and the 140 and 180 meV binding energies.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 | E_Q at least 60 and 55 meV | 60.0, 54.7 | ln(3.57/2.14)/(1/80 - 1/85) k_B; ln(3.57/0.73)/(1/80 - 1/100) k_B | yes |
| C-09 | X 21, C 20.5 meV (80-150 K) | 22, 20.5 | 2.0535 - 2.0316; 1.9015 - 1.881 | yes |
| C-02 | curve misses the data | about 118 meV above 100 K | slope of ln(0.68/I - 1) against 1/(k_B T), 100-150 K | narrower statement holds |
| F-02 | e-folding 0.43-0.48 ns | 0.36-0.43 ns (0.8-1.4), 0.49 ns (1.2-2.0) | t / ln(I1/I2) from Fig. 6b | restated as 0.4-0.5 ns |
| B-05 | 58, 87, 148 meV | same | 2.050 minus 1.992, 1.963, 1.902 | yes |
| C-07 | 1.99 eV at 300 K | 1.992 | Eq. 3 with the stated values | yes |
| D-01 | log-log exponent 1.10 | 1.10 | least squares on Fig. 4c values | yes |
| D-02, D-03 | local exponents; B 1.0, 0.89 | 1.33-0.39; 1.02, 0.89 | Fig. 4d values | yes |
| E-05 | B 45 meV from A | 29 meV | 1.992 - 1.963 | no, corrected |

Figures read again at higher resolution: 3a, 3c, 3d, 4b, 4d, 6b.

## 3. Quotations

All 37 claim texts were matched against plain text extracted from the PDF: 35 exact. B-04 and C-10 are broken by page breaks and figure captions; both were read by hand and are verbatim.

## 4. Consistency

`claims.json` was built from the blocks. The synthesis table was updated for the five claims changed here; no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-08 (was Critical) | Saturation of C shows that defect states take up and hold carriers; the conclusions claim no lifetime | no | verdict and severity lowered (Unsupported/Critical to Partially Supported/Major) | Fig. 4d and Sec. II p. 6: defect states fill, so a narrower form (competing carrier traps) stands; Sec. III states no lifetime. "Long-lived" remains unshown |
| F-02 | The floor after 2.4 ns is the few-ns component | yes | none | — |
| F-07 | Emission outlasts the response; dark states are long-lived elsewhere | yes | none | — |
| C-01 | p. 7 gives the right binding energy | no | severity lowered (Major to Minor) | Sec. II p. 7: 140 meV in agreement with [34]; no assignment or conclusion uses 60 meV |
| C-02 | The fit is for the region above the change of slope | partly | verdict and severity lowered (Unsupported/Major to Partially Supported/Minor) | Sec. II p. 5 notes the change of slope near 100 K; Fig. 3a curve follows 100-150 K; no conclusion uses the value |
| C-04 | It is a limit, given the weaker fall at high temperature | yes | answered with evidence (the slope bounds E_Q from below in every range) | — |
| C-09 | The fitted S of the PL peaks is larger than that of X | yes | none | — |
| E-03 | The calculation matches in energy and the claim says only "support" | yes | none: the match is credited; the coupling argument and missing tests remain | — |
| E-04 | Four independent indications agree | yes | none | — |
| E-05 | B emits 61 meV above C, so it is the shallower state | no | answered with evidence; summary and block revised; severity kept | — |
| F-04 | "Only" refers to the state identified; p. 7 says "lowest-energy" | partly | severity lowered (Major to Minor) | Sec. II p. 7 "lowest-energy momentum-dark exciton"; abstract and Sec. III do not use "only" |
| F-05 | Spot, temperature, power and theory all agree | yes | none | — |
| F-06 | The claim says only "suggest" | yes | none: the criteria applied include ones that fail | — |
| D-02 (was Major) | The claim says only "consistent with"; C does not shift with power, so it is not heating | no | verdict raised from Partially Supported to Supported; severity removed | Fig. 4b: C centre constant to under 0.5 meV (under 0.2 meV from 1 to 3 mW); Fig. 3c slope gives about 1 meV for the heating needed |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Heating was offered as able to produce C's flattening without checking the peak position in Fig. 4b | Heating alternative withdrawn; former synthesis item on power dependence removed | group_D, group_E, 05_methods, 06_synthesis | D-02, D-03, E-04 | D-02 yes |
| 2 | F-08 rated as having no narrower form | Re-judged | group_F, 06_synthesis | F-08 | yes |
| 3 | C-02 judged as if no range was described | Re-judged | group_C, 05_methods, 06_synthesis | C-02 | yes |
| 4 | Severity of C-01 and F-04 above what the rubric test gives | Lowered | group_C, group_F, 06_synthesis | C-01, F-04 | no |
| 5 | "B lies 45 meV from the A energy" | 29 meV; emission-depth ordering added | group_E | E-05 | no |
| 6 | "About two half-widths" for 58 meV against FWHM 34 meV | About 1.7 linewidths | group_B | B-06 | no |
| 7 | F-02 e-folding range quoted more tightly than the reading allows | About 0.4-0.5 ns | group_F, 06_synthesis | F-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Lifshitz and Bykov 1995) and C-011 (Kaifu 1988). No verdict rests on either; they are named only as unreached support for B-03 and B-04. C-003, C-007, C-008 and C-010 were confirmed from abstracts only.
