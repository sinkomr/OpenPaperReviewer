# Verification log

Done in a fresh context: yes
Web access: yes (record lookups through `verify_citations.py`; source texts read from the copies fetched in Phase 4)

## 1. Sources

`verify_citations.py` on `citations.json`: 9 of 9 records match. No source was found to be in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-009 (9 sources). For C-001 to C-004 the supporting quotations were found in the Phase 4 copies (C-001 and C-003 by eye, because of the two-column layout), and the D-continuity and short-circuit treatment of C-004 and the fixed-E and fixed-D values of C-003 were checked in the text. C-005 to C-009 are abstract-only; their Phase 4 quotations were accepted and their records matched. No Critical finding or Contradicted verdict rests on an abstract-only source.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, E-07, I-3: exponents of 2f against G | 3.1, 3.0, 2.9, 3.3 | 3.0, 2.7, 2.8, 3.0 | log-log fit to dot centres read from the image embedded on p.36 | partly; corrected to about 2.7-3.0 |
| D-04: amplitude/G² ranges | 7-26, 13-47, 42-86, 64-93 µC | 9-26, 18-47, 46-86, 73-96 | same points | partly; corrected, figure redrawn |
| D-04: worst residual of a pure G² fit | 19 µC/m² | 18 (0.7 mm) | least squares | corrected |
| D-04: form of the paper's dashed curves | not examined | about G^2.7 (0.5-1 mm); aG² + bG with a = 41, 68, 135 (0.5-1 mm), b < 0 | traced dashed pixels, least squares | added |
| B-02, B-03: h² term with D continuity | cancels exactly | multiplied by about -2ε0εb/χ: -0.1%, -1.1%, -5%, -10% for εb = 1, 10, 50, 100 | second-order expansion, then Newton solve of M1.4 with E = (⟨P⟩ - P)/ε0εb, ε_r = 1800, P0 = 0.10, h = 1 mm | no; corrected |
| B-01: Methods I factor | prints (1 + 2κP0/χ²) | prints (1 + κP0/χ²), which is correct | page images pp.14-15; the "2" was the exponent of χ in text extraction | no; finding removed |
| B-04: h_t | 5-47 nm | 4.7-47 nm | 3f/(6.4e9 × 0.10), f = 1-10 V | yes |
| D-03: Fig. 3D dashed slope | 52 µC/m | 52 | 155 µC/m² at 3.0 m⁻¹ | yes; 1.5 mm series 64-75, range now 38-75 |
| A-04, I-4: stretch estimate | 130-170 µC/m² | 128-171 | ε = 0.6(δ/L)² = 2.85e-5 (δ = 100 µm, L = 14.5 mm); E d31 ε = 257-343 at the peak; sin² gives a 2f amplitude of half | yes; assumes axial restraint and d31 |
| D-07: Fig. 1C coefficients | 24, 43, 80, 160 µC | 24, 43, 80, 162 | ordinates at G = +2 with µ = 35 | yes |
| E-05 note: S16 phases | c-d fundamental changes phase between low and high drive | c-d minus a-b: 0° at low drive, 180° at high drive; 2f reversed | Fourier fit to traces digitized from p.42 | yes, and larger: S16F conflicts with Fig. 4C, E |
| B-06: µ = χf; G' | 0.016-0.16 µC/m; 0.282 | same | 8.854e-12 × 1800 × (1-10); 35/(2 × 62) | yes |
| A-06: expected harmonic at 0.01 m⁻¹ | 0.007 µC/m² | 0.007 | 140e-6 × 1e-4 / 2 | yes |
| Methods close-out P-16 | w within 4% of 60h² | within 7% | 16 against 15 | no; corrected |

## 3. Quotations

All 38 claim texts were matched with `build_claims.py`: 35 exact, 2 as words only (A-04, D-07), 1 not found (D-03). The last three were compared by eye with p.2, p.5 and pp.9-10; each differs only by symbols or line breaks. The quoted passages behind B-02, B-04, B-05, B-06 and the DFT gradient were checked on the page images.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks after all changes. The synthesis table and headline table were updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Critical) | Depolarization was acknowledged and only reduces the term; A agrees with experiment; the harmonic does grow with thickness | partly | kept Critical; calculation corrected; confidence High to Medium (internal screening is not excluded) | — (p.6 caveat allows only a quantitative reduction) |
| B-02 | Depolarization only rescales | partly | kept, restated: reduced one to two orders and sign reversed | — |
| D-04 | The dashed curves in S11 are quadratic fits through the points; at fixed G the harmonic rises about as h² | no | answered on the curves; verdict Contradicted to Partially Supported, severity Critical to Major | Fig. S11 (p.36): at a given G the harmonic rises steeply with thickness, so that narrower form stands |
| D-05 | A matches theory | yes | none | — |
| D-03 | "~35" is approximate and all series share one trend | no | severity Major to Minor | Fig. 3D, p.9: common order of magnitude and no clear thickness trend; no conclusion depends on the value |
| B-04 | The mm samples are thick either way | no | severity Major to Minor | p.9, "Being much thicker than h_t", holds more strongly; the film comparison is judged under C-06 |
| B-06 | Measured µ includes piezoelectric parts, as the paper says | yes, now cites p.8 | none (the parameter-based prediction still has to be narrowed) | — |
| A-06 | The sentence reports an observation | yes | severity Major to Minor | Abstract claims 1 m⁻¹ or less; Fig. S11 covers 0.3-1 m⁻¹; no conclusion uses 0.01 m⁻¹ |
| A-04, A-05, A-07 | Frequency doubling and loss above T_c show an intrinsic poled-state effect | yes | none | — |
| C-03, C-06, C-07 | The DFT and film values lie in the predicted range; the curve has a clear maximum | yes | none | — |
| E-07 | Fig. 4E is a pure 2f wave | yes: purity is not a square law | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Methods I was said to print a factor 2 | It does not | group_B, synthesis | B-01 | Partially Supported/Minor to Supported |
| 2 | The h² term was said to cancel exactly | Suppressed to about 1-10% with reversed sign, absent screening | group_B, group_D, methods, synthesis | B-02, B-03, D-05 | no; B-03 confidence Medium |
| 3 | S11 exponents and ratios; dashed fit curves not considered | Re-digitized; curves traced; figure redrawn | 00_extraction, group_A, group_D, group_E, methods, synthesis, figure | A-04, A-05, D-04, E-07 | D-04 Contradicted/Critical to Partially Supported/Major |
| 4 | S16F noted only as a phase oddity | It conflicts with Eq. M8 and Fig. 4C, E | group_E, synthesis | E-04, E-05 | Supported to Partially Supported/Minor |
| 5 | Severities above what the rubric's tests give | See defence pass | group_A, group_B, group_D, synthesis | A-06, B-04, D-03 | severity Major to Minor |
| 6 | Fig. 2C: "the printed fit" read as the drawn curve | The drawn curve fits; the printed formula does not | group_C, synthesis | C-01 | no |
| 7 | Smaller wording: B-05 summary; Ref. 14 boundary condition; P-16 percentage | Fixed | group_B, ref_14, methods | B-05 | no |
| 8 | Synthesis issues renumbered; electrostatics is now the only Critical issue | Restructured | synthesis | all Critical and Major | — |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-005 to C-009 were read as abstracts only, and C-001 to C-004 as preprints.
