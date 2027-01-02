# Verification log

Done in a fresh context: yes
Web access: yes

The checker had the phase files, the paper and the downloaded sources, not the reasoning that produced the review.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-018 | Lüthi, Physical Acoustics in the Solid State (2005) | metadata | could not open | none | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-007, C-008, C-009, C-010, C-012, C-013, C-014, C-015, C-017 (11 sources).

Record lookup (`verify_citations.py`): all 12 identifiers match their records. Titles flagged "not found in the reference text" were compared by hand and are shortened or carry markup. The quotations of C-001, C-002, C-007, C-009, C-012 to C-015 and C-017 were found in the downloaded texts; those of C-008 and C-010 were read again from the OpenAlex abstracts. The C-010 quotation supported only part of the A-09 statement (softening, not its logarithmic form and field evolution); the same abstract supports all of it, and the quotation was replaced. Reference [5] was searched again for the statements used by A-03, A-06, A-07, A-08, E-01, E-04 and E-07.

## 2. Numbers

Values from the figures were extracted again from the vector graphics (`pdftocairo -svg`) with a separate script, and the axes calibrated from their frames and tick marks. Page images were also inspected.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1 | Fig. 4(b) equals the ΔCt term alone | yes | fit ΔCB = a·ΔC11 + b·ΔCt + const, 36 points per field: a = 0.000, b = −0.405 to −0.406; residual rms 0.02–0.03 ppm | yes (the stated 0.24 ppm rms at 5 T was not reproduced; corrected) |
| D-01 | coefficients 1.404, 0.404 | 1.4044, 0.4044 | 276.39/196.80; (4/3)(59.69/196.80) | yes |
| D-04 | Fig. 3 at 3 K: ΔC11 −7.7, −0.9, +0.1; ΔCt −31.0, −49.1, −65.8 ppm | −7.7, −1.0, +0.3; −31.0, −49.1, −65.8 | marker positions | yes |
| D-02, D-04 | 1.8, 18.5, 26.8 ppm | 1.7, 18.5, 27.0 | 1.404 ΔC11 − 0.404 ΔCt | yes |
| D-03 | sign reverses at 3 and 5 T; −19 ppm near 26 K (3 T), −14 near 29 K (5 T) | −19.5 at 25.7 K; −14.0 at 28.7 K; negative from about 17 K and 18–20 K | same | yes |
| E-03 | with C11: about 14, 6, 10 ppm | 14.6, 6.2, 9.7 | interpolation at 11.73, 16.52, 20.70 K | 3 T value rounds to 15; corrected |
| D-01 | Fig. 4(a) differs from C11 − (4/3)Ct of Fig. 2 by up to 20 ppm (3 T), 13 ppm (5 T) | 19.8, 13.3 ppm | marker positions of Figs. 2 and 4(a) | yes |
| A-01, I-3 | Fig. 1 and Fig. 2 differ at 3 K by 146 ppm (C11), 285 ppm (Ct) | 152, 285 ppm | 42 MPa/276.39 GPa; 17 MPa/59.69 GPa | yes, within reading error |
| 05_methods Topic 4 | Lorentz term 9 ppm (C11), 2 ppm (Ct) at 7 T; 6–14 ppm for ρ0 64–96 µΩ cm | 9.2, 2.3; 6.5–13.8 | (B²/µ0)/(1+β²), β = 3.8 and 16.8 | yes |
| E-01 | 11.7, 16.5, 20.7 K; 18.8–22.8 K | same | 5.62 H^0.67, exponent ±0.05 | yes |
| A-02 | densities 8.33, 8.36, 8.3 g/cm³ | 8.33, 8.36, 8.29 | C/v² | yes |

Physics checked on its merits. With H ∥ [110] the frame [110], [1-10], [001] has three inequivalent axes; the C11 mode is C33 and the Ct mode is C66 of that frame, and the isotropic response involves all the normal-stress constants. The argument of D-05 holds. It shows that the identification is not guaranteed, not that it is wrong, which matches the verdict Unsupported. The Lorentz-force expression follows from the linearised induction equation with diffusion; the geometry (field across k for the longitudinal mode, along k for the shear mode), units and sign are right. It neglects magnetization and magnetoresistance, as stated.

## 3. Quotations

All 38 claim texts were matched against the paper's text by `build_claims.py`: 35 exact, one as words only (A-02; its numbers were checked by hand), two not found (A-01, a hyphenation across lines; B-02, a sentence split across a page break). Both were read in the paper and are verbatim. Locations of the claims in groups D and E were checked against the page images.

## 4. Consistency

`claims.json` was built from the registry and the blocks, and the synthesis table was compared with it. The changes of Section 6 were applied to blocks, group summaries, synthesis and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The sentence is about the technique, and Figs. 2 and 3(b) show a few-ppm point-to-point scatter. | partly | verdict lowered; severity kept (the field differences rest on agreement between sweeps) | Sec. III, Figs. 2 and 3(b): resolution within a sweep is visible, so the narrower statement stands |
| D-01 | C11 differences are noise, so the fits at each field were effectively the same. | yes | none; the text says each field was fitted, and noise would have to be carried as an uncertainty | — |
| D-02 | Labelling moduli by cubic irreducible strains in an applied field is customary; anisotropy is a small perturbation. | yes, D-05 | none; the whole signal is field-induced, so the anisotropic part can be as large as the isotropic one | — |
| D-03 | "Positive" describes Fig. 4(b) as plotted; the reversal is C11 noise. | yes | none; if it is noise, the sign at 3 and 5 T is not determined, and the statement is made of all three fields | — |
| D-04 | Two of the three values agree with Fig. 3; the 3 T point at 3 K may be an end effect. | partly | verdict lowered to Partially Supported; severity kept (the 3 T value is not established) | Fig. 3(a) and 3(b) at 3 K give 18.5 and 27 ppm against the printed 20 and 27, so the 5 and 7 T values stand |
| D-05 | The anisotropy could be negligible in a paramagnetic cubic alloy. | yes | none; nothing in the paper bounds it | — |
| D-06 | Ct softens while C11 does not, so the two channels differ whatever the labels. | yes | none; the narrower statement is already given | — |
| E-03 | The values are "≃" and of order 10 ppm either way. | yes | none; 3 and 5 T values change by 6 and 4 ppm | — |
| E-04 | It is offered only as a suggestion. | partly | severity lowered to Minor | Sec. IV, p. 4, "may suggest"; the abstract and Sec. V do not repeat it, so their conclusions stand |
| E-07 | The paper says no causal relation is established. | partly | severity lowered to Minor | Sec. IV, p. 5, the stated limit; the abstract and Sec. V claim only continuity across the crossover (E-05, Supported) |
| F-02 | The measured modes already respond unequally, so suppression is not uniform. | yes | none; one suppressed fluctuation with mode-dependent coupling gives unequal responses | — |
| F-05 | A field-ordered Ct change of 30–65 ppm shows the probe is sensitive. | yes | none; the narrower statement is given, "symmetry-resolved" in field is not shown | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-01 was Unsupported although the paper shows the narrower statement | Partially Supported, narrower statement given | group_A.md, synthesis, claims.json | A-01 | yes |
| 2 | D-04 was Contradicted although two of its three values are reproduced | Partially Supported, narrower statement given | group_D.md, synthesis, claims.json | D-04 | yes |
| 3 | E-04 rated Major | Minor | group_E.md, synthesis, claims.json | E-04 | no (severity) |
| 4 | E-07 rated Major; synthesis finding I-4 listed as Major | Minor; I-4 moved to Section 4 of the synthesis | group_E.md, synthesis, claims.json | E-07, E-04 | no (severity) |
| 5 | 3 T value at T* given as about 14 ppm | about 15 ppm | group_E.md, synthesis | E-03, E-04 | no |
| 6 | Fit residual and coefficients of D-01 not reproduced at 5 T | re-extracted values given; synthesis says "to within 0.3 ppm" | group_D.md, synthesis | D-01 | no |
| 7 | I-1 did not say which printed values survive | sentence added | synthesis | D-03, D-04 | no |
| 8 | C-010 quotation covered only part of the statement | fuller quotation from the same abstract | citations.json | A-09 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-018 (the paper's Ref. [7]). The four ad hoc checklist items (P-21 to P-24) are benchmarked on it and remain unverified judgement. The findings that use them rest on the paper's data or on derivations written out in the review.
