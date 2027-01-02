# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source was found in error. All 12 records matched (`verify_citations.py`). The recorded quotations of C-001 to C-007 were found in the saved arXiv copies. C-008 to C-011 (abstracts) were not reopened; no Major or Contradicted finding rests on them. C-012 stays unverified, as recorded in Phase 4.

Valid: C-001 to C-011 (11 sources). Unverified: C-012.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 | Γ 89.93° (16), 89.97° (17) | 89.89°, 90.00° (tables); 89.56-90.85° (16, all T) | A² = m²a² + b² + 2mab cos γ; cos Γ = (ma cos γ + b)/A | nearly; values replaced |
| D-05 / D-01 | 16 (31) high by 1.7-3.6 % | 1.7-3.6 % | 2.896/2.846 ... 2.885/2.784 | yes |
| D-02 | 17 (31̄) low by 4.1-5.0 % | 4.1-5.0 % | 3.354/3.496 ... 3.288/3.460 | yes |
| D-02 | marker at 3.33 nm | 3.34 nm | radius about 90 px at 48 px per nm⁻¹; d = 2π/q | yes |
| D-02 | grid of SI Fig. 62d | 0.595 against 2π/11.27 = 0.558 nm⁻¹ | line spacing on the embedded raster | new |
| D-08 | a sin γ = 12.87, b sin γ = 5.27 nm | 12.87, 5.27 | 14.09 and 5.77 × 0.9134 | yes |
| E-05 | 1.58 and 1.36 g/cm³ | 1.58, 1.35 | 14 or 12 × 743.7 g/mol / N_A / 10.94 nm³ | yes |
| B-06 | 1° in β changes L_app by 1.5 % | 1.46 % | tan 40° × 0.01745 | yes |

## 3. Quotations

`build_claims.py --paper`: all claim texts were found exactly or as words, except A-06 and E-02. Both were checked by hand and are verbatim (hyphenation at line ends: "two-dimensional", "molecule-per-layer"). The numbers in C-01, C-02 and F-05 and the wording of E-04 (split by a page break) raised no error.

## 4. Consistency

After the changes below, `claims.json` was rebuilt from the registry and the blocks. A-06 ("two lattice types", established) is now consistent with D-01 (Supported); before, the synthesis rated A-06 established while calling the second type not established.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | A right-angled metric does not make the symmetry rectangular: the field direction, shown by the meridional reflection, lies 24° off the axes and the mirror reflection is absent | no | verdict raised to Supported; severity removed | Fig. 7f and SI Fig. 62b: (22) on the meridian, nothing 48° from it at the same radius; a rectangular plane group would require equal intensity there, so the oblique type survives |
| E-03 | The claim speaks only of the simulated phase, and the paper says local tilt in 16 is not measured | partly | verdict raised to Supported; severity removed | Conclusion p. 17 ("in the simulated oblique phase"); Sec. 2.5 p. 12-13; SI Fig. 65b,d show tilt from both starts. What the box imposes is weighed under F-01 |
| F-01 | "Support" means compatible with; Sec. 2.7 states that dimensions are unmeasured and populations are inputs | yes | none | — (the abstract, conclusion and Sec. 2.7 still offer the MD, which was built with the columns, as support; an expert could weigh this as Minor, hence Medium confidence) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 said the oblique type was not established; it did not consider the intensity and director evidence | Supported, Medium; finding I-1 removed; former I-2 renumbered I-1 | group_D, synthesis, methods, ref_36 | D-01, D-03, D-05 | D-01: Partially Supported/Major to Supported |
| 2 | "(H,K) and (H,−K) coincide, so the mirror domains are what one rectangular lattice produces" | Removed: equal spacing does not imply equal intensity | group_D, synthesis | D-01 | with 1 |
| 3 | The 17 misfit and the overlay statement sat under D-01 | Moved to D-02; the pixel statement was confirmed and the grid mismatch added | group_D, synthesis | D-02 | no |
| 4 | E-03 faulted a claim for not transferring to the material, which it does not assert | Supported; the dependence on the imposed cell stays under F-01 | group_E, synthesis, methods | E-03 | Partially Supported/Major to Supported |
| 5 | F-01 did not answer the stated-limitation rule in its block | Reason added | group_F | F-01 | no |

A possible reading of the 16 (31) spacing as the rectangular-setting (02), which has the same value, was tested and not adopted: the faint arc in Fig. 7f lies nearer the (31) azimuth, and the raster cannot resolve a 2 % difference in d.

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (chain-length statement in the reference check of [13]); no verdict rests on it.
