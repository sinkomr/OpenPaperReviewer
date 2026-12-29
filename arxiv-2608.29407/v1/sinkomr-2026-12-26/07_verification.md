# Verification log

Done in a fresh context: yes
Web access: yes (Crossref and arXiv record lookups; source copies downloaded earlier in the run were read)

## 1. Sources

No entry in `citations.json` has the result error or could not open. Records: 13 of 13 match on the identifier lookup (C-001 title completed). All 13 supporting quotations were found verbatim in the downloaded copies. Sources behind Major findings (C-001, C-002, C-004, C-005) and C-003 were searched or read again for the statement attached to them.

Two statements were reworded because they leaned on unopened material: a remark on the paper's refs. [55] and [56] in C-06 was dropped, and a barrier definition in Methods Topic 1 is no longer attributed to a named source. Refs. named in the Phase 1 triage are descriptions of the paper's reference list; no verdict rests on them.

Valid: C-001 to C-013 (13 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Methods Topic 1, ED4 d1–d4, e1–e4 | 2.6, 2.7, 1.9, 1.25, 2.7, 2.4, 1.5, 1.24 | 2.60, 2.73, 1.86, 1.25, 2.68, 2.38, 1.48, 1.24 | Own implementation of Daghero Eqs. 2, 4–7: τ = cos²θ/(cos²θ+Z²), E+iΓ, Δ(±θ−α), cosθ·τ weight, thermal kernel at 1.3 K, Gauss-Legendre | yes |
| Methods Topic 1, Fig. 5d | 2.3, 1.8, 1.6, 1.3 | 2.26, 1.78, 1.56, 1.26 | same, Z 0.5, Γ 0.2, Δd 3, Δs 0 | yes |
| Plotted zero-bias values, ED4 and Fig. 5d | as tabulated | same within 0.1 | 300 and 600 dpi crops of pp. 43, 48 | yes |
| Ceiling 2/<σN> | about 4.1 at Z 0.78 | 4.1 (4.0 at Z 0.76) | <σN> = 1 − (Z²/2b) ln((b+1)/(b−1)), b = √(1+Z²) | yes |
| Other conventions | d1, d2, e1, e2 stay below 3.0 | 2.04–2.94 | other Z definition; no cosθ weight. T = 0 gives 2.49–2.99 (d1–e2) and up to 3.35 without cosθ | yes, for the two named |
| Single Z multiplier | none fits all | none | multipliers 1 to 4 on all 12 curves, at 1.3 K and 0 K | yes |
| ED Fig. 3d | plotted 3.8, formula 2.4 | 2.34 | Z 0.3, T 0 | yes; ED Fig. 3e differs the other way (added) |
| C-06, Methods Topic 5, Fig. 4e | line rms 0.14, r 8.8 nm; Doppler rms 0.16; vortex fraction 1 at 6.0 T | 0.140, 8.81 nm, 0.163, 5.97 T | least squares on values re-read from p. 42 | yes |
| B-01, Raman ratios | B1g 5.2 and 4.4; B2g 2 to 2.8; bulk peak 2.2 | same | ED Figs. 1e, 2e,f (pp. 45–46) | yes |
| E-03 | a = 3.94 Å is 4.4% above bulk | 4.45% | 3.94/3.772 | yes |
| D-03 | 2Δ/kBTc = 11 | 11.2 at 5.2 K, 9.7 at 6 K | p. 15 gives Tc ≈ 6 K for the angle devices | corrected to 10–11 |
| D-07 | formula about 2.3 at Z 0.4–0.6 | 2.11–2.43 | same code | corrected to 2.1–2.4 |

## 3. Quotations

All 37 claim texts were matched against the paper's text: 35 exact, 2 (A-01, D-05) match only when numbers and symbols are ignored, 0 not found. A-01 and D-05 carry no Critical or Major finding and were not checked by hand.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` after it was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (I-1) | Peak height depends on barrier, normalization and effective temperature, so the gap components are the robust output (p. 17); the model may be defined in the supplement | no | answered with evidence (T = 0 still falls short; components come from the same fits) | — |
| D-08, D-09 | The paper limits the trend to the available devices and leaves the crossover form open (p. 17) | partly | none: the values remain unverifiable | — |
| D-10, D-11 | Angle dependence and the thick-flake contrast need no fit; plasma dose was optimized (pp. 32–33) | partly | answered with evidence (optimization series does not test the gap) | — |
| B-01, B-02, B-05 | The smooth rise is Si substrate (p. 8); residual correlations are not excluded (p. 9) | partly | answered with evidence (B1g rises twice as much as B2g; strong weakening is still claimed) | — |
| C-01 | Nanometre contact sizes from GN, flat high-bias conductance, features vanish at Tc (pp. 10–11) | partly | answered: sizes are stated, inputs unseen | — |
| C-03 (Contradicted, Minor) | Ref. [54] spectra show one double-minimum; its two gaps come from fits, so separate "features" were not observed | no | verdict lowered to Partially Supported | p. 10, "subgap maxima marked by black arrows in Fig. 3c" reveal the structure; the claim holds for visible maxima, not for two-gap behaviour [C-003] |
| C-06 | The out-of-plane vortex radius is set by the coherence length, not free | no | confidence lowered to Medium; verdict and severity kept (no such value is given in the main text) | — |
| D-04 | Continuous evolution over 0–34 degrees also argues against s± (p. 14) | no | added to the block; still rests on Supplementary Section III | — |
| E-02 | DFT and RPA give a route (pp. 18–20) | yes | none | — |
| E-03 | The text allows Se height and local changes (p. 18) | partly | answered with evidence (all calculated a values exceed the measured ones) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-03 judged Contradicted although ref. [54] shows no separate maxima | Partially Supported, Minor | group_C, ref_54, synthesis, claims.json | C-03 | yes |
| 2 | C-06 confidence High despite a possible physical constraint on the radius | Medium; reply stated | group_C, methods, synthesis | C-06 | no (confidence) |
| 3 | Methods said no plasma control was reported; the paper reports a dose-optimization series | Statement and checklist P-3 reworded | methods, group_D | D-10, C-01 | no |
| 4 | "ED Fig. 3d shows the same offset" left out that ED Fig. 3e does not | Both stated; conventions and refit caveat added | methods, synthesis | D-02 | no |
| 5 | D-03 ratio used one Tc; D-07 formula range rounded | Corrected | group_D | D-03, D-07 | no |
| 6 | Paper's substrate attribution and nanometre contact sizes not mentioned | Added | group_B, group_C, synthesis | B-01, C-01 | no |
| 7 | Unopened refs. leaned on | Dropped or reworded | group_C, methods | C-06 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All were read as arXiv copies, not the published versions.

Not checked: the DFT and RPA calculations, the magnetotransport fit values in Methods Topic 4, and the fit curves' shapes away from the zero-bias value.
