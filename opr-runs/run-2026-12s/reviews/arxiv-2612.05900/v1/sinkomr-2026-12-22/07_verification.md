# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-026 | Pan et al. 2018 | full_text | error | other (quotation not verbatim: "indicating" for "which indicates") | quotation replaced; argument unchanged |
| C-034 | Heremans et al. 2001 | abstract | error | other (parenthesis omitted from quotation) | quotation restored; argument unchanged |
| C-005 | Wirths et al. 2015 | metadata | could not open | — | stays unverified; only A-02 (Cannot Evaluate) and the A-04 note |
| C-030 | Beenakker and van Houten 1988 | metadata | could not open | — | unverified; marked in F-02 |
| C-037 | Altshuler et al. 1982 | metadata | could not open | — | unverified; marked in G-02 |
| C-040 | Chuang et al. 2014 | metadata | could not open | — | unverified; marked in G-10 |

Valid: C-001, C-002, C-006, C-014, C-018, C-019, C-025, C-027, C-028, C-029, C-031, C-033, C-035, C-036, C-038, C-039, C-042 (17 sources). Added in this phase: C-006, C-038, C-039 (refs the paper cites for A-04 and G-04 that had not been checked). Records: `verify_citations.py` matched 22 of 23; one lookup failed on a registry request and was not a mismatch. Abstract quotations were matched against OpenAlex and full-text quotations against the downloaded texts (C-031 by eye: two-column layout).

The reference triage table in Phase 1 lists all 43 references by number as a record check; only those cited for a statement of the review have table entries.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | 7.0e17 cm^-3, 2.3 times | 6.99e17, 2.33 | k_F^2 = 2eF/hbar; n = k_F^3/3pi^2 | yes |
| D-03 | 3.7e17, 4.6 times | 3.69e17; 4.6 against 8e16 | as above, F = 16.2 T | yes |
| D-04 | tau and mu match only at 0.157 m0 | 2969 (0.157); 7640 (0.061) | e tau/m, tau = 0.265 ps | yes |
| D-04 (new) | none | 7600-9300 cm^2/Vs | slope of ln(A/R_T) on 1/B, Fig. 3d points; mu = pi/slope | added |
| D-05 | 0.61 against 0.027 | 0.608 | SI Eq. 4, l = 325 nm, B = 0.5 T, units 2e^2/h | yes |
| D-07 | extrema inverted | Fig. 3c max 0.089, min 0.116; SI-2c min 0.095, max 0.120, min 0.175 | images re-read | yes |
| D-02 | R 3.0/2.95, 3.4/4.3 kohm | same | Figs. 3a, SI-2b,d | yes |
| E-03 | ln amplitude fall against R^2 | earlier comparison set ln(dR/T) over 1.6-15 K against R^2 over 1.6-4 K | redone over 1.6-4 K: ln R^2 0.40, ln dR 0.9 | corrected |
| E-04 | (1-f)^2 = 0.25-0.64 | same | f = 0.5, 0.2 | yes |
| E-05 | dR 30-200 ohm | 31-224 ohm | R^2 dG, dG = 0.07-0.5 e^2/h | yes; extra shunt factor removed (double count) |
| G-07 | device 2 WL 300-420 nm at 1.6 K | about 310 nm at 1.6 K; 420 at 7 K | Fig. SI-4f | corrected |
| G-08, G-09 | 112-28 nm; 110-345; ratios 2.1, 3.5 | same | Fig. 4e | yes |
| B-05 | 0.11 ps | 3170 cm^2/Vs | Fig. 2c; e tau/m | yes |
| E-02 | 88 nm at 1 T | 88 nm | hbar k_F/eB, n = 8e16 | yes |
| G-03 | 115 nm; 65 nm | 115; 65 | SI Eq. 7; series-parallel form | yes |
| C-03 | k_F t/pi 1.8 | 1.75 | t = 20 nm | yes |

## 3. Quotations

All 46 claim texts were matched against the paper text: 43 exact, 3 (A-06, D-05, D-07) as words only because of symbols and line breaks, 0 not found. Other quoted strings in the phase files were matched mechanically; the remaining non-matches are quotations from outside sources or apostrophe artefacts. One paraphrase presented as a quotation in G-06 was replaced with the paper's words.

## 4. Consistency

`build_claims.py` rebuilt `claims.json` from the registry and blocks: 0 problems. Synthesis Appendix A was updated for every changed claim.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-05 | Buffers were measured; a shunt hides UCF | partly | answered with evidence (dR = R^2 dG; SdH scales alike) | — |
| F-05 | Lowest-conducting buffer, UCF appear | yes | none | — |
| A-04 | Refs 5, 6 support the vacancy link; buffer difference is measured anyway | no | severity lowered (Major to Minor) | Sec. 3.5, p. 14 and Fig. SI-2a: F-05 rests on the measured buffer conductance, so no conclusion needs the vacancy cause |
| B-03 | Γ identification does not use the density | no | severity lowered (Major to Minor) | Sec. 3.1, pp. 7-8: the light carrier is identified from thermal damping; corrected density is still far below L |
| D-03 | Channel is low-density either way | no | severity lowered (Major to Minor) | Sec. 3.3, p. 11 and Sec. 3.1, p. 8: 3.7e17 remains far below 4e19, and SdH in wires does not depend on the value |
| C-03 | 2D is excluded, frequency does not rise | yes | none | — |
| D-01, D-02 | ±B symmetry, damping, two widths | yes | none | — |
| D-07 | Sign flip in processing; 200 nm agrees; noise at long spacing | partly | answered with evidence | — |
| D-04 | Dingle slope fixes mobility independent of mass | no | answered with evidence (plotted slope gives about 8000) | — |
| D-05 | A free HLN amplitude still fixes l_phi; SI notes 1D regime | partly | wording corrected; verdict and severity kept (main text still quotes 325 nm) | — |
| E-03 | Paper says channels cannot be separated | partly | numbers redone; kept, since the effect is still used as support | — |
| E-04 | The sentence is true for relative fluctuations | no | verdict raised to Partially Supported, severity Minor | Sec. 3.4, p. 13: "fractional contribution ... to the total conductance" holds for dR/R; the remaining quantitative gap is carried by E-05 |
| F-04 | Disorder is also listed and is right | no | verdict changed from Contradicted to Partially Supported (Minor) | Sec. 3.5, p. 15 with Fig. SI-4d: l_mfp 2-3 nm supports the disorder part |
| G-04 | Conclusions claim only similar scales | no | severity lowered (Major to Minor); refs 38, 39 checked | Sec. 4, p. 18 and Fig. 4e: no conclusion rests on the sample-specificity mechanism |
| G-08 | The range is the UCF values at base temperature in two devices | no | verdict Supported, severity removed (was Partially Supported, Major) | Fig. 4e (112 nm) and Fig. SI-4f (about 200 nm) at 1.6 K; Sec. 3.6, p. 16; the WL overstatement stays under G-09 |
| G-09 | Same order of magnitude; second device closer | partly | second device added; kept | — |
| H-02 | Stated as "depends significantly", a lesson | yes | none | — |

B-05 (Contradicted, Minor) was checked against Fig. 2c and stands.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Two source quotations not verbatim | replaced | citations.json, ref_26.md | C-03, E-02 | no |
| 2 | Refs 6, 38, 39 bearing on A-04 and G-04 unchecked | checked and added | group_A, group_G, citations, synthesis | A-04, G-04 | no |
| 3 | E-05 applied a shunt factor on top of the measured R | removed; SdH scaling and 2 K buffer point added | group_E, methods, synthesis | E-05, E-04 | E-04 yes |
| 4 | E-03 compared different temperature ranges | redone | group_E | E-03 | no |
| 5 | D-04 missed the slope of the plotted points | added | group_D, methods, synthesis | D-04 | no |
| 6 | D-05 said the length is not fixed by a free-amplitude fit | reworded | group_D | D-05 | no |
| 7 | G-07 and synthesis misread device 2 WL lengths | corrected | group_G, synthesis | G-07 | no |
| 8 | Severity and verdict changes of section 5 | applied; synthesis reorganised (densities moved to minor points) | groups B, D, F, G; synthesis | A-04, B-03, D-03, F-04, G-04, G-08 | F-04, G-08 |
| 9 | Unverified sources not marked | marked | groups F, G; synthesis | F-02, G-02, G-10 | no |
| 10 | B-08 summary wording; G-06 paraphrase in quotes | fixed | group_B, group_G | B-08, G-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (80-100 meV separation, A-02), C-030 (part of the F-02 literature note), C-037 (dephasing theory, G-02), C-040 (graphene comparison, G-10). No Critical, Major or Contradicted finding rests on them. Refs 5 and 18 were not readable in full (blocked hosts).
