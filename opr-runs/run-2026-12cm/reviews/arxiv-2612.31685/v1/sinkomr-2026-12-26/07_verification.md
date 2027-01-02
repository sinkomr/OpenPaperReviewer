# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Montero Rey, PhD thesis, USP, 2018 | none | could not open (host refused earlier; not retried) | — | stays unverified; no Contradicted or Critical finding rests on it |

Valid: C-001, C-002, C-003, C-005 to C-021 (20 sources).

Records: `verify_citations.py` matched 19 entries, found no identifier for C-004, and reported a year mismatch for C-020 because the reference text gave no year (year 2021 added; not a citation error). Quotations: the abstract-level ones were matched against OpenAlex abstracts, C-008 and C-002 against Europe PMC full-text XML, the others against the copies read in Phase 4.

C-002 had been read through a page-reading tool. Its full published text was opened here. It supports the 2πMsP form, reports agreement with fields measured from remanence curves, writes the field as αz(1 + m), and gives FWHM along Hu equal to αz. The E-02 literature check was extended to say so.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-07, I-2: tube widths in Fig. 1 | 522–574 nm | 530–590 nm | steepest-gradient edges on profiles across the same four shafts; 166 px = 2.00 µm | yes, within ±30 nm |
| A-02, I-2: porosity | 0.21; 0.35 at 520 nm | 0.206; 0.348 | nπR², n = 1.64×10¹² m⁻² | yes |
| E-01: M0 with 520 nm | 20–40% lower, f 0.23–0.34 | 51, 99, 120, 133 kA/m; f 0.23–0.34 | M0 = σ[1.20(1−P)+8.0f]/f | yes |
| E-02: Table 3 field | 47, 108, 159, 206 Oe | 47, 108, 162, 206 Oe | 2πM0f (unrounded f) | yes |
| E-02: field with 520 nm (added) | 75–285 Oe | 75, 162, 232, 285 Oe | same formulas | new |
| E-04: ratio at 70 nm | 0.9 | 0.95 (0.94 unrounded) | 108/114 | yes |
| D-01: corrected curling field | 12, 2, ~0, 1 Oe | 11.9, 1.6, −0.6, 1.3 Oe | M0(α(β)Lex²/R² − Nz), α from Brown's equation, Nz by quadrature, A = 2×10⁻¹² J/m | yes |
| D-01: Eq. (2) as printed | 18, 7.5, 4.2, 2.0 Oe | 18.4, 7.5, 4.2, 2.0 Oe | (M0/2)(1.08πLex²/R² − Nz) | yes |
| D-02: sensitivity to A | 28 and 67 Oe for NT-2.5 | 27.7 and 67.3 Oe | A = 4 and 9×10⁻¹² J/m | yes |
| D-05: ideal field at 90° | several hundred Oe | about 500–1000 Oe | M0(Nx − a), Nx = (1 − Nz)/2 | yes |
| B-04: common-Ms remanence | 0.320 and 0.337 | 0.320 and 0.337 | 0.355×0.90, 0.355×0.95; the direction of the moment difference is assumed from incomplete perpendicular saturation | yes |
| C-02: axial Δm minimum in Oe | 160–195 Oe | about 160–195 Oe | Fig. 4 minima times Hc(0°) | yes |
| C-04, C-05: contour heights at Hc = 150 Oe | 160, 275, 250, 127; 145, 247, 251, 387 Oe | 161, 273, 252, 127; 145, 249, 251, 386 Oe | dark contour pixels in the embedded Fig. 5 | yes |
| C-05: NT-20 at Hc = 60–90 Oe, 0° | 370–400 Oe | 372–424 Oe | same | no; corrected to 370–425 |
| E-06: growth of widths | about 1.8 times against 4.4 | 1.8; 4.4 | range midpoints over 112.5 Oe; 206/47 | yes |

## 3. Quotations

All 47 claim texts were matched against the paper's text by `build_claims.py`: 45 exactly, 2 (A-03, D-01) when numbers and symbols are ignored, none missing. A-03 and D-01 agree with the text on reading. Neither is Critical or Major.

## 4. Consistency

`claims.json` was built from the registry and the scrutiny blocks. The synthesis table was edited with the same changes; the validator compares them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-07 (Critical) | Ideal curling is far below Hc, XRD shows fcc Ni, and dilute grains pin walls in amorphous alloys | yes, D-07 and I-1 | none | — |
| A-01, A-02, A-04 | Sec. 2.4 already states that f relies on nominal pore density and wall thickness | yes: conclusions quote the values with no uncertainty | none | — |
| A-05 | The numbers are reported from the thesis | yes | none | — |
| A-07 | Fig. 1 is illustrative; SEM edges widen tubes | yes, A-07 | none | — |
| B-04 | Second pieces show the same ordering | yes: they share the normalization | none | — |
| C-02 | The text says "reduced fields", and the axial depth does increase | partly | severity lowered to Minor | Sec. 3.4: "reduced fields" and depths −0.34, −0.45, −0.51, −0.48; the axial strengthening stands with a caveat on absolute field |
| C-03 | FORC widening and the computed field grow; the perpendicular Δm trend is reported | yes: the abstract generalizes | none | — |
| D-05 | The paper says only "compatible" | yes: no mode is identified, and Sec. 5 repeats the shape argument | none | — |
| D-06 | The thinnest wall is the hardest along the axis (Table 2) | partly | verdict raised to Partially Supported; severity kept | Table 2: Hc(0°) = 129 Oe is the largest; the observation stands along the axis, the inference from it does not |
| D-08 | A 25 nm grain spans half a 50 nm wall | yes: no grain density | none | — |
| E-01, E-02 | The field follows a published mean-field form that agrees with experiment for wires | no | answered with evidence: C-002 stated in E-02 and I-3; verdict kept because geometry is nominal (75–285 Oe at the Fig. 1 diameter) | — |
| E-04 | 0.95 is "close to one", as Sec. 4.3 says | partly | severity lowered to Minor | Sec. 4.3: "It is close to one in NT-5"; the field still passes Hc within the series and is comparable with it at 70 nm |
| E-05 | Demagnetizing interaction must lower axial Hc | yes | none | — |
| E-06 | FORC widths do grow, and Sec. 4.3 offers this as agreement only | partly | severity lowered to Minor | Sec. 3.5 and Fig. 5 show the widening; Sec. 4.3 "Three observations agree with this growth" |
| E-08 | Antiparallel arrangements alone can reverse the ordering | no | severity lowered to Minor | Sec. 4.3 (antiparallel arrangements) and Table 2 (mr(90°) falls 0.40 to 0.18); abstract and Sec. 5 do not use flux closure |
| F-05 | Coercivity and computed field both change with t | yes | none | — |
| F-07 | Comparing with the isolated-tube model separates intrinsic from collective | yes: a model comparison is not a separating measurement | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 and I-3 omitted that C-002 finds 2πMsP consistent with measured fields | added, with the field at the Fig. 1 diameter | group_E.md, 06_synthesis.md, ref_31.md, citations.json | E-02 | no |
| 2 | C-02, E-04, E-06, E-08 rated Major though the conclusions survive with a caveat | Minor; moved from main problems to minor points; issues renumbered | group_C.md, group_E.md, 06_synthesis.md | C-02, E-04, E-06, E-08 | no |
| 3 | D-06 judged Unsupported although its statement holds along the axis (B-01) | Partially Supported, Major | group_D.md, ref_10.md, 06_synthesis.md | D-06 | yes |
| 4 | Figure caption said "enlarged three times"; the overlay is twice the embedded image | "enlarged twice" | 06_synthesis.md | A-07 | no |
| 5 | NT-20 0° contour height range slightly low | 370–425 Oe | 00_extraction.md, group_C.md | C-05 | no |
| 6 | C-020 reference had no year; C-002 access note outdated | updated | citations.json | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-004, the thesis [24]. It is the paper's source for the XRD (A-05), σ and hence M0 and the mean field (E-01, E-02), the Fig. 1 image (A-07), the composition (A-03) and the earlier fits (D-04). The review judges A-05 and D-04 Cannot Evaluate and takes σ as reported. A-07 rests on Fig. 1 as printed in the paper. Several other sources were read as abstracts only, as `citations.json` records.
