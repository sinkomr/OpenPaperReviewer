# Verification log

Done in a fresh context: yes
Web access: yes (partly restricted by the session's network policy; IUCr and Elsevier refuse automated downloads and no way round was attempted)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Hamilton 1965 | metadata | could not open | | kept as unverified; B-10 rests on the F-distribution computation and the paper's numbers |
| C-007 | Pomjakushin 2025 | full_text | error | unsupported | reworded in A-03 and I-5 ('monoclinic magnetic symmetry', allowed distortion very small); argument survives |
| C-015 | Shirane 1959 | metadata | could not open | | kept as unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-005, C-006, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-016, C-017, C-018 (15 sources). Records: `verify_citations.py` matched all 18 entries. Sources re-opened in this phase: C-001 (OSTI abstract), C-002, C-010, C-012, C-013 (OpenAlex abstracts), C-005, C-006, C-007 (downloaded arXiv full texts). For the others the recorded quotation was compared with the statement it supports.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-10 critical values | 1.053, 1.074, 1.044 | 1.0528, 1.0744, 1.0437 | sqrt(1 + b/(n−m) F); (9, 161) at 0.05 and 0.005, (7, 162) at 0.05 | yes |
| B-10, B-11 ratios | 1.041, 1.25 | 1.0411, 1.252 | 2.28/2.19; 1.34/1.07 | yes |
| B-10 counts | 8 and 15 | 8 and 15 | 2+2+4; 4+7+(9−5) | yes |
| B-02 | 2.28/1.74 = 1.31 | 1.310 | division | yes |
| B-07 | 0.0288 Å, 40 σ | 0.028 Å, 40.1 | site differences 0.0017, 0.0076, 0.0127 Å over 4 Fe, 2 O1, 4 O2 | yes |
| B-08 back-transformed cell | a = b = 5.0355 Å | 5.0357, 5.0357, 5.0363 Å | inverse of the paper's transformation matrix | no, corrected (B-08, B-12) |
| B-08 splitting | ≤ 0.002°, spread 0.5–1.5e-4 | ≤ 0.0043°, ≤ 1.9e-4 (strong low-angle peaks 0.0006–0.0021°) | all −3m orbits with Q ≤ 7 Å⁻¹ | no, corrected |
| B-14 correlation | 0.95; 0.10, β' = 95.9° | 0.953; 0.102, 95.85° | inverse metric | yes |
| E-04 zero moment | (2.27, 4.54, 0) maps to −m | yes | (mx−my, −my, −mz) | yes |
| A-03 coupling | E_g squared contains E_g | yes | symmetric square of E_g = A1g + E_g | yes |
| C-05 Fig. 5 | 0.133 to 0.099 | as read | figure | yes |

The statement that C2/c contains R-3c was checked: cell, coordinates and displacement parameters of R-3c are all expressible in C2/c, so the PDF and no-broadening fits are nested given the same peak-shape and damping terms. The Stephens fits with five monoclinic terms fixed at zero are not nested, as B-11 says.

## 3. Quotations

All 43 claim texts were matched mechanically: 28 exact, 12 as words only, 3 not found (B-11, C-02, F-03). The three were checked by hand against §4–5, §3.2 and §4 p. 15 and differ only by line breaks, hyphenation, a page number or symbols.

## 4. Consistency

`claims.json` was rebuilt from the blocks. No disagreement remains between blocks, the synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-11 | Bragg R was chosen for a stated reason, and on it the ratio is below threshold | partly | answered with evidence: Rf rests on integrated intensities too; models not nested | — |
| D-07 | The trigonal run without broadening has lower R than the C2/c fit | partly | answered with evidence | — |
| A-03 | The two symmetries need not coincide in any measurable way | yes | none: exact lattice symmetry is still lowered; size left open | — |
| B-02 | Fig. 1 and low Bragg R show a good fit | yes | none | — |
| B-06 | Non-convergence reflects over-parametrisation | yes | none | — |
| B-07 | The text already says 'very small' and 'minimal, if present' | no | severity lowered Major to Minor | §3.1 pp. 6–7: hedged wording and call for critical assessment; the claim stands with an uncertainty caveat, and 'no evidence' is judged in D-06 |
| B-08 | The observation is true, and the paper says the forbidden peak would not be identified | no | severity lowered Major to Minor | §4 p. 8: states the 1̄11 reflection could not be identified and that a refinement is needed to demonstrate lowering; the conclusions are judged in D-06 and D-07 |
| B-10 | With the right value the result is the same | no | severity lowered Major to Minor | §4 p. 9: observed 1.041 is below 1.053 and 1.044, so the stated outcome survives this correction alone; other faults are in B-11 |
| B-14 | A 100 % correlation means x and z are not independently determined | yes | none: it follows from the cell | — |
| C-03 | Fixed values may have been sensible ones | yes | none: trigonal-equivalent values would give about 8 % | — |
| C-05 | Rw falls and then levels off | yes | none | — |
| C-06 | Trigonal fit is good and the monoclinic one correlated | yes | none | — |
| D-05 | The trigonal Stephens fit is acceptable by eye | yes | none | — |
| D-06 | No splitting or forbidden peak is seen | yes | none | — |
| D-08 | Two methods agree on the trigonal cell | yes | none | — |
| E-04 | C2/c is one valid description | yes | none; added that a canted component is symmetry-allowed | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 Contradicted on an abstract that does not exclude the described inference | Partially Supported | group_A, ref_3, synthesis, claims.json | A-02 | yes |
| 2 | Severity of B-07, B-08, B-10 overstated (defence pass) | Major to Minor; removed from I-1 heading; added to section 4 | group_B, synthesis, claims.json | B-07, B-08, B-10 | severity only |
| 3 | Splitting estimate and back-transformed cell wrong | ≤ 0.004° and ≤ 1.9e-4; 5.0357/5.0363 Å; detection-limit wording softened | group_B, 05_methods, synthesis | B-08, B-12 | no |
| 4 | Summary and D-07 omitted that the no-broadening trigonal run has lower R factors, and did not say that correcting threshold and counts leaves the test result unchanged | both stated | synthesis, group_D, group_B | B-10, B-11, D-07 | no |
| 5 | Wrong DOI for Shirane in checklist item P-24 (it resolves to another paper) | 10.1107/S0365110X59000871 | 01_checklist | E-04 | no |
| 6 | MnO/NiO source overstated | reworded; C-007 status corrected | group_A, synthesis, citations.json | A-03 | no |
| 7 | E-04 did not note that C2/c allows a net moment along the twofold axis | added | group_E, synthesis | E-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (Hamilton 1965), the description of what the ratio test requires (B-11, methods topic 2), recalled; C-015 (Shirane 1959), the classical statement on powder averaging, also supported by C-007.
