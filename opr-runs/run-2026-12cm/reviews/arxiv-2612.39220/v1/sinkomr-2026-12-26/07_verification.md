# Verification log

Done in a fresh context: yes
Web access: yes (record lookup only; source texts checked were the copies saved by Phase 4)

## 1. Sources

No source was found in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-010 (10 sources). Records: all 10 match by DOI (`verify_citations.py`). C-001 was checked against Table I of the saved preprint (c11 = 85.8 + 50.8 GPa; c33 = 165.3 GPa). For the others the quotation recorded in Phase 4 was compared with the statement it is used for; they were not reopened. C-001 carries a correction notice on its record, whose content was not read. The erratum noted for the paper's ref. 22 (01_checklist_and_references) is a record notice; no statement rests on it, and it was not checked here.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-08 | s about 4.2 km/s | 4.16 (7900), 4.30 (7400) | sqrt(136.6 GPa / rho) | yes |
| A-08 | 11% in s needs 23% in c11 | 4.7/4.2 needs 25% | (4.7/4.2)^2 = 1.25 | corrected |
| A-08 | tau_d 7.5 ps gives 4.0 km/s; 30 nm / 4.7 = 6.4 ps | 4.00; 6.38 | 30/7.5; 30/4.7 | yes |
| D-02 | 13.9 nm | 13.9 | 525/(4 pi 3.0) | yes |
| A-07 | D_y about 0.09 | 0.086 | Table S1 relative deviations, both thicknesses in quadrature (the same formula gives D_x = 0.11) | yes |
| D-06 | Tx/Ty 0.52, 0.64; measured 1.06, 1.05 | 0.52, 0.64; 1.06, 1.05 | own transfer matrix, film on n = 1.74; 0.072/0.068, 0.148/0.141 | yes |
| D-06, topic 4 | simulated -11, +6; -6, +1 µrad | -11.5, +5.5; -6.9, +1.0 | own code, `tm.py` outside the review folder | yes (-6 restated as -7) |
| D-06 | measured ellipticity about -30, +15 | lead about -20, trail -30, +15 | read from Fig. 2d | corrected |
| D-05 | sign result; 148-170, 136-150 deg | same; 148-172, 136-152 deg | 2 deg scan, both thicknesses and both signs | yes, ranges restated |
| D-05 | ellipticity/rotation 4-8 | 3.4-6.0 | peak to peak at 148-172 deg | corrected |
| D-03 | below 0.2 µrad with 0.3i | 0.28 rotation for Fig. 4c parameters | own code | corrected |
| B-10 | debonded film at 3s/4d = 105-117 GHz | free-standing film: s/2d = 70-80 GHz | 3s/4d is the case of a much stiffer backing, not of debonding | no, removed |

The sign statement behind D-05 was checked by hand: for E = (-theta + i psi, 1) exp(-i omega t) with theta = 0 and psi > 0, the field goes from +y towards +x, which is clockwise for an observer looking along -z; Methods (p. 14) calls positive psi counter-clockwise for that observer. The model with psi counter-clockwise positive reproduces the shapes and signs of Figs. 4c and 4d.

## 3. Quotations

All 34 claim texts were matched with `build_claims.py` against a plain text extraction: 23 exact, 3 ignoring numbers and symbols (C-01, D-01, D-02), 8 not found (A-03, A-07, A-08, B-04, B-07, D-05, D-06, D-07). A-03, A-07, A-08, B-04, B-07, D-05 and D-06 were then found by eye in the layout text. D-07 was not checked by hand. The location of E-01 was corrected to the abstract; the conclusion words it differently.

## 4. Consistency

No differences between scrutiny blocks and synthesis table before the changes below. `claims.json` was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | Soliton steepening in MgO is established and arrival times confirm it | yes: arrival accepted, edge duration not measured | none | — |
| A-05 | "Terahertz" describes the injected pulse, not the detected band | partly: the injected THz content is simulated only | none | — |
| D-06 | The paper calls the index out of range and the result semi-quantitative (p. 13) | yes, in I-2 | none: the abstract's "show ... originate" goes on without the caveat, and the ellipticity misfit is not stated | — |
| E-01 | p. 13 disclaims a unique fit | yes, in I-2 | none | — |
| E-03 | Picosecond dynamics under a THz-containing pulse is shown | yes, in I-1 | none | — |
| D-05 | The conclusion only needs anisotropy of dielectric and/or photoelastic properties | no | severity lowered Major to Minor | p. 13, "anisotropy of the dielectric and/or photoelastic properties is required" and "semi-quantitative description": the conclusion holds with or without an isotropic index, so a sign clarification leaves every conclusion standing |
| C-02 | Features persist from 5 to 150 K, so probe heating does not matter | no | severity lowered Major to Minor | S5, Fig. S6: persistence under a large temperature change; no conclusion rests on probe-fluence independence |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 rated Major; window and caveats understated | Minor; marginal window stated; I-3 moved to section 4 | group_D, 06 | D-05 | no (severity) |
| 2 | C-02 rated Major | Minor; I-4 moved to section 4 | group_C, 06 | C-02 | no (severity) |
| 3 | Measured ellipticity misquoted; Fig. 4e scaling not noted | values and note added | group_D, 05, 06 | D-06 | no |
| 4 | Debonding estimate wrong | replaced | group_B | B-10 | no |
| 5 | 23% figure; 0.2 µrad bound | restated | group_A, group_D | A-08, D-03 | no |
| 6 | E-01 location | "Abstract" | 02, group_E | E-01 | no |
| 7 | C-001 quotation did not show the numbers used | table row quoted, correction notice noted | citations.json | A-08 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several are confirmed from abstracts only (see the citations table). The experimental sign of ellipticity cannot be checked from the paper, and the Fig. 4e scaling remark is read from the plot.
