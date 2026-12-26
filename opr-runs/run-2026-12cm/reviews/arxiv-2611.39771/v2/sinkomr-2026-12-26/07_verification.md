# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes (partial: several publisher and repository hosts are blocked by network policy)

## 1. Sources

Record lookup (`verify_citations.py`): 13 matches and 1 mismatch on the first run. The mismatch was C-001, whose reference text lacked the year (added: 2024); the identifier, first author and title belong to the same record. The title of [33] was added to C-007 from the registered record. Records matched by first author and year, with the title not compared by the tool (C-003, C-007, C-010, C-012), show the expected titles in the tool output.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | [33] Clarisse et al. 1999 | metadata | could not open | - | stays unverified |
| C-008 | [32] Chokshi 1990 | metadata | could not open | - | stays unverified |
| C-009 | [34] Ruano et al. 2003 | metadata | could not open | - | stays unverified |
| C-010 | [15] Antou et al. 2015 | metadata | could not open | - | stays unverified |
| C-011 | [8] Harmer and Brook 1980 | metadata | could not open | - | stays unverified |
| C-012 | [13] Santanach et al. 2011 | metadata | could not open | - | stays unverified |
| C-013 | [12] Langer et al. 2009 | metadata | could not open | - | stays unverified |
| C-014 | [11] Bernard-Granger and Guizard 2009 | metadata | could not open | - | stays unverified |

Valid: C-001 (supporting passage re-read in the full text, arXiv v1, Sec. 4), C-002, C-003, C-004, C-005, C-006 (abstracts re-read through OpenAlex) (6 sources). The open-copy searches for the unopened sources are those logged in Phase 4; they were not repeated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-07 | plasticity cannot lower Q | same, now analytic | from (5.18), (5.20): d ln(rate)/d ln tau_c = n - n_app, n_app = n + ln(phi/theta)/D, D > 0; also numerical over 138 plastic states | yes |
| E-06 | isostatic onset 109, 129 MPa | 109.4, 128.6 | (4 n 60/3)(1 - 0.1^(1/n)) | yes |
| E-06 | uniaxial onset 133, 164 MPa | 132.6, 163.6 | (4 x 60/3) F(theta) from (5.20) at phi = theta | yes |
| E-06 | exponent = n between 47 and 80 MPa, n 1.5-3 | 1.5, 2.0, 3.0 at theta 0.05-0.2 | Eq. (5.20) solved at 47 and 80 MPa | yes, porosity range now stated |
| E-06 | about 3 only for tau_c 20 MPa, n 1-1.5 | 1.3-2.9 (n 1-1.5); 1.8-3.3 (n 1.5-2) | same, tau_c = 20 MPa | no; corrected |
| E-04, E-05 | 227 kJ/mol | 226.7, 227.1 | R T1 T2 ln(w2/w1)/50 K | yes |
| C-06 | 894, 931 kJ/mol | 893.9, 930.7 | same | yes |
| C-07 | +/-60, +/-64 kJ/mol | 60, 64 | 424.5 and 451.5 kJ/mol x 0.141 | yes |
| C-03 | rates per minute | theta_f from (2wt)^-1/2: 0.157, 0.071, 0.120, 0.055, 0.063, 0.028 against Table 3 0.164, 0.074, 0.129, 0.058, 0.066, 0.031 | t in minutes, runs a, d, b, e, c, f | yes |
| A-06 | slopes about 1.2-1.9 for n 2-3 | (5.13): 1.26, 1.54; (5.12): 1.50, 1.93 | log-log fit over theta 0.05-0.2 | yes |
| B-06 | 18 samples, none at 47 MPa/1350 C | 4+4+4+3+3 = 18; Table 3 has run b there | page layout of Table 1 | yes |
| C-09 | lines are cubic | labels w theta^3 | Fig. 6 image | yes |
| D-02 | 60 min intercepts about twice Table 5 (1.1-1.4 um) | about 0.6-0.7 um | five lines per panel on f, g, o, p, r; 3.38 um panel width from the 2 um bar; crossings give f 0.35, g 0.68, o 0.63, p 0.39, r 0.58 um | **no; finding withdrawn** |
| D-02 | 120 min entry plotted at 0.427 um | about 0.426 um, 4.7 um^-1 | Figs. 11b, 12a | yes |
| C-04 | 2.96, 2.96, 3.11 | same | ln(w80/w47)/ln(80/47) | yes |
| E-08 | p = 73 and 43 MPa | 73.2, 43.0 | |sigma|/(1 + 0.1 x 0.9^(2/3)) | yes |

## 3. Quotations

All 42 claim texts were matched against the paper with `build_claims.py`: 34 exact, 7 as words only (A-06, B-01, B-06, D-02, E-07, E-10, F-04: Greek symbols, subscripts or a page break lost in extraction) and 1 not found (F-02: the extraction joins "grain-boundary" across a line). The wording of the Critical and Major ones among these (E-07) was checked against the page images; no misquotation was found.

## 4. Consistency

`claims.json` was built from the registry and the blocks. No difference remains between blocks, synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-07 | The second term of Eq. (5.23) is negative, so Q falls | yes: phi also depends on tau_c and outweighs it | answered with evidence (analytic proof added) | - |
| E-05 | "Can be due to" is only a suggestion, and Sec. 5.3 also offers particle fracture, another non-thermal process | fracture was not addressed | answered with evidence: fracture is taken from 900-1100 C, porosity 0.25-0.4, and not observed here; block and synthesis corrected | - |
| E-04 | The next sentence says thermally activated processes act in parallel | partly | none: that does not make glide athermal, and Sec. 5.6 itself lets CRSS fall with temperature | - |
| E-06 | Non-spherical pores and superposed shear raise local stress above 60 MPa (Sec. 5.4) | partly | answered: the model of Sec. 5.6 is a spherical cell under pressure only | - |
| E-08 | The sentence is stated for isotropic compression at 80 MPa and an elastic medium | no | verdict raised to Supported, severity removed | Sec. 5.4, Eqs. (5.5)-(5.7) and the sentence itself: "At isotropic compression with the pressure of 80 MPa". The application to the die-pressed runs is carried by E-06 |
| A-01 | W is defined through stress invariants, so it holds for any load (Secs. 2, 5.5) | partly | none: porous bulk rate derived under pressure only; added to the block | - |
| D-01 | No persistent trend; only a weak one at 1400 C (Sec. 4.2) | yes | none: 1350 C, 80 MPa rises 71 % from 15 to 60 min | - |
| D-02 | The tables are measured on traced fields, not on the representative images | the objection itself was wrong | recount: finding withdrawn; severity lowered to Minor for the remaining one-entry inconsistency | Table 5 against Fig. 7 and Figs. 11b, 12a: the error affects one non-extreme value and no conclusion |
| D-03 | Porosity changes by far the most | yes | none (strongest reading reworded): growth of 1.5 times could still carry a large part of the cube | - |
| E-01 | Sec. 5.3 concedes climb-accommodated sliding cannot explain n = 3 and invokes further processes | yes | none | - |
| E-02 | "Can be related" is hedged | yes | none: it stands as a possibility only | - |
| E-03 | A mixture of accommodation processes is plausible | yes | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Intercept count on Fig. 7 overstated 60 min chord lengths about twofold | Recounted; claim of disagreement withdrawn; only the 120 min entry remains | group_D, 06, 05 | D-02, D-01, D-03 | D-02 severity Major to Minor |
| 2 | Uniaxial sign result rested on a numerical check only | Analytic proof | group_E, 06 | E-07 | no |
| 3 | "The only route offered is athermal glide" omitted particle fracture | Added and answered | group_E, 06, ref_15 | E-05 | no |
| 4 | tau_c = 20 MPa exponent range and n were misstated; porosity range missing; "no plastic zone" said too broadly (a thin zone forms at 80 MPa for n = 1) | Restated | group_E, 06, 05 | E-06, E-07 | no |
| 5 | A literally correct conditional estimate judged on its application | Verdict revised | group_E, 06 | E-08 | Partially Supported / Major to Supported |
| 6 | A-01 did not state the authors' invariant formulation | Added | group_A | A-01 | no |
| 7 | C-002 missing from the reference sentence of the synthesis; C-001 and C-007 reference texts incomplete | Completed | 06, citations.json | - | no |

Final sweep: no source was marked as an error, so none remains in use in that sense.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 and C-008 (about 70 % sliding, E-01; grain size, F-05); C-009 (literature Q ranges, E-09, used as the paper states them); C-010 (what Antou et al. report, E-01, E-05); C-011 (E-02); C-012, C-013 (F-03); C-014 (F-02, which rests on the reference titles). No Contradicted verdict or Critical severity rests on an unverified source: E-04 and E-05 rest on C-001 (full text) and the paper, E-07 and the other Contradicted verdicts on the paper alone.

## Correction after Phase 7 (made by the context that wrote the review)

Section 2 and section 6 above record the withdrawal of the D-02 disagreement. That recount used a panel width of 3.38 um. Measured on the embedded Fig. 7 image, the 2 um bar is 95 px and a panel is 321 px, so the width is 6.76 um. The Phase 7 counts therefore double (f 0.70, g 1.36, o 1.26, p 0.78, r 1.16 um) and agree with the original count. The withdrawal is reversed: D-02 is Partially Supported, Major; D-01 leaves growth of about twofold open. Files changed: group_D, 05, 06, claims.json. This step was not checked in a separate context. The other Phase 7 changes stand.
