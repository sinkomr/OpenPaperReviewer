# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Schneider et al., Sens. Actuators A 151, 95 (2009) | metadata | could not open | — | stays unverified; only A-03 (Cannot Evaluate, Minor) rests on it |

Valid: C-001 to C-007 (7 sources). Records of C-002 to C-008 match on lookup. The lookup script reports C-001 as not found because its DOI is not a Crossref DOI; the Zenodo API record confirms it. Re-opened in this phase: C-001 (files), C-002 (preprint text: per-realisation calibration, tensile comparison), C-003 (Bragg condition, pressure up to about 1 MPa; 0.2–1.5 MPa not found in the text), C-004 (abstract quotation, Europe PMC). C-005 to C-007 carry the Phase 4 quotations; no Critical or Major finding rests on them.

## 2. Numbers

Recomputed from the deposited files with new scripts.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03 | P = Fn/A0 | 231.9 to 1308.0 mN | P × π(7.5 mm)² equals Fig. 4a forces | yes |
| C-02 | free fit 16.9 kPa, 147 mN | 16.91, 147.2 | least squares on 24 points | yes (origin fit 19.98 against header 19.93) |
| C-01 | force ratio 2.46 to 0.98 | 2.46, 0.98 | Fn/(19.93 ∫ε dA) | yes |
| C-07 | model 5.17 N/mm; optical 2.9–4.8 | 5.17; 2.88–4.81 | slopes of Fig. 5b files | yes |
| C-06, C-07 | Eq. 9: 5.15 (h 1.2), 4.82 (h 1.3) | 5.15–5.22; 4.75–4.82 | πk(a+√2ℓ)² | yes |
| I-1 slopes | 0.073, 0.078, 0.075, 0.059, 0.213, 0.123 | same | header coefficients | yes |
| I-1, E-16 | Fig. 7a at the same hue | 8.16 and 3.43 kPa at plotted 8 and 0; Fig. 8 within 0.3 kPa | 0.07274 H − 2.318 | new, added |
| E-09 | means 579 and 274 mN; r 0.86/0.54; rms 47 | same; standard deviations 84 and 91 mN | Fig. 11k files | yes |
| E-11 | ratio of means 1.61; pointwise 1.86 ± 0.71; 2.7 | same | Ft/Fn | yes; the reading "not 1.5 ± 0.2" was wrong (see 6) |
| D-12 | 97 % at 8.100; unloaded 4.1 ± 0.2; area 261 | same; unloaded cycle means 3.89–4.19 | Fig. 8d | yes |
| E-02 | shift 1.97–2.56 mm | 2.16–2.64 mm (median 2.28–2.47) | nearest distance between contours | yes, within grid spacing |
| E-01 | areas 51, 112, 107, 77, 22, 13 mm² | same | shoelace formula | yes |
| E-01 overlays | cylinder about 8 mm | 8.1 mm; square 9.8; rectangle 8.1 × 15.4; triangle base 9.3, height 18.4 | 300 dpi crop, 1 cm bar | yes |
| D-08 | yellow contour 13 × 19 mm | 12.6 × 18.6 | bounding box | yes |
| B-01, B-02 | 400 points, R² 0.87, 19 nm, slope −1.41 | same | least squares | yes |
| D-01 | about 14 kPa at a = 2.5 mm | about 18 kPa | 4.6 (1 + √2·1.77/2.5)² | no, corrected |
| D-01 | gel range 0.8–4.6 kPa for "1–8" | 0.6–4.5 kPa | 0.56 × 1 to 8 | no, corrected |
| E-04 | minimum −0.20 mm, plate 0.115 mm | same | Fig. 10b files | yes |

## 3. Quotations

All 51 claim texts were matched by script: 47 exact. C-02, C-03, C-04 and C-07 (line breaks and symbols) were checked by hand against the text and are verbatim as far as the extraction allows. Quotations in the Critical and Major blocks were spot-checked against the text and deposit headers.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis tables and group summaries were updated for every change below; no other mismatch found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 | A linear calibration is shown, and it is said to depend on geometry | partly | verdict Unsupported to Partially Supported; severity Critical to Major | Sec. 4.3, Fig. 7a (R² 0.995, flat punch): a narrower form of the claim is evidenced, so the Critical test is not met; use in the applications is still not shown |
| B-01 | Bragg physics; R² and scatter are plotted; earlier work | yes | none | — |
| B-05 | Criteria are stated in Sec. 2.7; 0.9 kPa was measured | yes | none | — |
| C-01, C-02 | Fig. 4a is nearly linear at higher load | yes | none | — |
| C-05 | Shape agreement is what is claimed | yes | none | — |
| C-06 | Values used are within stated spread | no | severity Major to Minor | Sec. 2.2: h = 1.3 ± 0.1 mm, E approximately 5 kPa; model and FEM use matched values, so agreement survives |
| C-07 | Strain integral comparison does not depend on Eeff | no | answered with evidence; stays Major (rheometer force not compared) | — |
| C-08 | Measured profile follows the model | partly | severity Major to Minor | Fig. 5a: rescaling amplitude leaves radial lengths, so the length is supported; only "measured" is wrong |
| D-01 | Sec. 4.3 says calibration depends on geometry | yes | none (abstract gives the range without it) | — |
| D-03 | Body text defines P = Fn/A0 | no | severity Major to Minor | Sec. 4.3: caption slip; calibration and limits stand |
| D-05 | 7.8 kPa is stated to be the highest load | yes | severity Major to Minor | Sec. 4.3: the limitation is stated; the demonstrated range stands as a lower bound |
| D-07 | FEM covers many parameters | yes | none | — |
| D-08 | Sec. 5.1 states that close indenters are poorly resolved | yes | none (abstract still claims millimetric resolution) | — |
| D-09 | Sec. 4.4 describes the black-pixel method | yes | none (abstract claims bandwidth for the sensor) | — |
| D-12 | Area and unloaded reading repeat | partly | severity Major to Minor | Fig. 8d: both repeat over five cycles, so the elastic reading survives |
| E-01 | Contours follow the drawn overlays | no | answered with evidence; stays Major (headline; sizes unverifiable) | — |
| E-02 | The rule is model-based, not fitted to shapes | partly | severity Major to Minor | Sec. 3 (Eq. 7) gives the model; Fig. 9 stands once the rule is stated |
| E-04 | The text states the right direction | no | severity Major to Minor | Sec. 5.2: "apparent gap ... underestimates the actual gap"; plotting correction |
| E-05 | Pattern is the point; force rises and falls too | partly | answered with evidence; added time-axis stretch; stays Major | — |
| E-09 | Variation agrees without a gain change | no | verdict Unsupported to Partially Supported; stays Major | Fig. 11k: oscillation amplitude and period agree after offset and shift |
| E-11 | 1.61 is within 1.5 ± 0.2 | no | text corrected; stays Major (factor 0.6) | — |
| E-13 | Position can be joined to the torque signal | yes | none (no friction map shown) | — |
| E-16 | Maximum is near the Fig. 7a value | no | answered with evidence; stays Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-01 rated Critical although a narrower form is supported | lowered | group_F, synthesis, claims | F-01 | yes |
| 2 | Review did not say Fig. 8 relations are close to Fig. 7a | added comparison | group_E, group_F, methods, synthesis | E-16, F-01 | no |
| 3 | Said the forces do not give 1.5 ± 0.2; a standard deviation was compared with an uncertainty | removed | group_E, synthesis | E-11 | no |
| 4 | Time-axis stretch in the Fig. 10c header was missed | added | group_E, methods, synthesis | E-03, E-05 | no |
| 5 | Two arithmetic errors in D-01 | corrected | group_D, synthesis | D-01 | no |
| 6 | E-09 amplitude agreement not credited | verdict narrowed | group_E, synthesis | E-09 | yes |
| 7 | Severities not meeting the Major test | lowered | groups C, D, E, synthesis | C-06, C-08, D-03, D-05, D-12, E-02, E-04 | no |
| 8 | Guesses about how a processing choice or figure arose | reworded to what is seen | group_B, group_E | B-02, E-01, E-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (ref. 44), the PDMS membrane modulus of 1.3 ± 0.1 MPa (A-03).
