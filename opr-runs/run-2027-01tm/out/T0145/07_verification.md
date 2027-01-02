# Verification log

Done in a fresh context: yes
Web access: yes (the publisher of [32] and one repository host were refused)

## 1. Sources

All ten records match by DOI (`verify_citations.py`). C-007 to C-010, the paper's references [6–9] on which E-04's comparison rests, had no entry; they were added as unverified. No source was found in error or left unopened beyond the access level recorded.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001 (passage re-read), C-002 (quotation re-matched), C-003 and C-004 (quotations re-matched), C-005 (abstract re-read on Europe PMC), C-006 (added in Phase 7: reference [48] of the paper, cited with [49] for B-05 and not opened before).

C-005 is valid for what it says (plateau steps of e²/h). The use made of it in E-03 went further than the abstract does; see the defence pass. Full text of [32] not reached: publisher page and supporting-information PDF returned 403; Europe PMC and OpenAlex give no open copy.

## 2. Numbers

Fig. 4 was read again from the page-9 vector file with a new script; axis scales were taken from the tick paths.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, dotted-curve exponents | 0.66, 0.73, 0.74, 0.75 | 0.66, 0.73, 0.74, 0.75 | ln E against ln B, 1–14 T (0.62–0.69 with all dots, 0.68–0.77 above 2 T) | yes; fit range now stated |
| D-03, v_F(E) of the curves | 3.2, 3.5, 3.9, 4.4, 4.8 ×10^5 m/s at 25–90 meV | same, all four curves | E/√(2eℏNB) | yes |
| D-03, N = 4 curve | 36 and 94 meV at 2 and 7 T; 41 and 77 for constant v_F | 36.1, 93.9; 41.0, 76.8 | interpolation; Eq. (1) at 4.0×10^5 | yes |
| D-03, dots per curve | 43–57 | 50–63 | subpath count | no; now "about 50–60" |
| D-03, v_F needed by the points | 2.6–4.7 | 2.6–4.7 | E/√(ℏeνB), 58 points | yes |
| D-03, new: points by ν | — | B^0.89, 0.75, 0.72; at most 26 of 58 in their interval for one v_F of 3.5–4.3 | fits; N_eff = (E/v_F)²/(2eℏB) | added |
| D-02, Fig. 4(b) exponent | 0.19 ± 0.01; 0.22 ± 0.02 | 0.19 ± 0.01; 0.22 ± 0.02 | 27 points, log fit | yes |
| D-02, mass and √n factor | 0.043 → 0.086 m0; 5.4 | same | √(1.12×10^13/3.9×10^11) = 5.4 | yes |
| D-02, exponent against B_F | "near 0.3" | 0.22 (below 2.5×10^12), 0.24 (all) | m against matched B_F | no; corrected |
| D-02, E − E_DP | within 1 % of 2ℏeB_F/m | ratio 0.989–1.010 | matched films | yes |
| I-2, per-film v_F | 3.0–5.7 ×10^5 m/s | 3.0–5.7 | ℏ√(2eB_F/ℏ)/m | yes |
| D-01 | 0.92 and 0.73 | 0.92, 0.72 | log fits | yes |
| D-04, νB/2B_F | 1.18, 1.10, 1.07; 0.94–1.47 | 1.19, 1.11, 1.07; 0.94–1.47 | matched films | yes |
| D-06, Fig. 4(e) | 0.97 (0.80–1.12); 0.71, 0.68, 0.68 | same | n_QHE/n_Hall | yes |
| D-06, 2eB_F/h over Hall density | 0.41–0.83 | 0.41–0.85 | 31 films, n < 4.2×10^12 | nearly; corrected |
| C-05 | v_F 4.3×10^5 m/s, 64.5 meV | 4.31×10^5, 64.4 meV | from B_F = 17 T, m = 0.061 m0 | yes |
| C-03 | 8.2×10^11 cm^-2 | 8.22×10^11 | 2eB_F/h | yes |
| Fig. 2(e) readings (B-04, B-06) | maximum near 0.9×10^12; low-density points 140–2000 cm²/Vs; guides dashed, tie lines dotted, square plotted for a legend triangle | confirmed on a 400 dpi render | visual | yes |

## 3. Quotations

All 39 claim texts were matched by `build_claims.py`: 36 exact, 2 as words only (C-07, D-04), 1 not found (B-03); the three were checked by hand and are verbatim (B-03 is split by the figure page). D-02 and D-03 had lost a square-root sign in extraction ("a n2D dependence", "the BN scaling"); both restored. Quotations from C-001, C-002, C-003, C-004, C-005 were found in the sources.

## 4. Consistency

Before the corrections below, blocks and the synthesis table agreed with `claims.json`. It was rebuilt from the registry and blocks afterwards. Each Critical or Major claim (D-03; A-04, D-02, D-04, D-05, E-02) appears in exactly one issue heading.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 (Critical) | The curves are Landau levels of a dispersion with energy-dependent velocity; odd-ν points belong between levels, and lie there | no | answered with evidence; stays Critical: the Fig. 4 caption calls them linear-dispersion curves, and with one v_F most points leave their intervals, so no narrower form of the collapse stands | — |
| D-02 (Major) | n2D includes bulk carriers, which flattens m(n) | partly | answered with evidence (exponent against B_F still about 0.23) | — |
| D-05 (Major) | Odd filling and 2D response show Dirac surfaces | yes | none; that is the narrower form already granted | — |
| D-04 (Major) | Points do fall in the stated intervals | partly | answered; marked blocked by D-03 | — |
| A-04 (Major) | Converging structural and transport trends; Notes S1, S2 | yes | none | — |
| E-02 (Major) | A gate-free route to quantum Hall transport is shown | yes | none: that narrower form is granted; "versatile" and the stoichiometry driver are not shown | — |
| E-01 (was Major) | The abstract says such films are realized, not that the whole series is surface dominated | no | verdict raised to Supported; severity removed | Fig. 2(c),(d) and Fig. 4(e): 11–12 min films show ν = 1, Rxx ≈ 0; Conclusion, p.12, itself names bulk- and surface-dominated regimes |
| E-03 (was Contradicted, Major) | Full quantization, not any plateau, is what was prevented; steps of e²/h can sit on a bulk background | mentioned, not weighed | Cannot Evaluate; severity Minor | Introduction, pp.3–4: "prevent full quantization"; the sentence is a statement about earlier work and no result of the paper rests on it |
| B-05 (was Major) | The exponent attribution is incidental | no | severity Minor; verdict stays | Abstract p.1 and Conclusion p.12 use no exponent; Fig. 2(e) data stand |
| B-06 (was Major) | Same | no | severity Minor | same |
| B-07 (was Unsupported, Major) | The case is in Supplementary Note S2 | partly | Cannot Evaluate; Minor | p.7 and p.11 refer to S2; tunability and mobility are measured in Figs. 1(f), 2(e) |
| D-01 (was Major) | A bulk channel explains the high-density saturation and low slope | partly | severity Minor | p.10, "residual bulk-parallel channel"; below 2.5×10^12 the slope 0.92 ± 0.06 fits linearity; abstract and Conclusion do not use B_F ∝ n |
| D-06 (was Major) | The sentence is limited to the lowest-density films | partly | severity Minor | p.10 and Fig. 4(e), Fig. 2(c),(d): mean ratio 0.97 and Rxx ≈ 0; only a bound on "negligible" is missing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 judged as if it claimed surface dominance across the series | Supported | group_E, synthesis, methods, claims | E-01 | yes |
| 2 | Contradicted rested on an abstract that does not decide "full quantization" | Cannot Evaluate, Minor | group_E, ref_32, synthesis, claims | E-03 | yes |
| 3 | B-07 judged Unsupported although its evidence was not supplied | Cannot Evaluate, Minor | group_B, synthesis, claims | B-07 | yes |
| 4 | Severity overrated | Major → Minor | group_B, group_D, ref_49, synthesis, claims | B-05, B-06, D-01, D-06 | no |
| 5 | Exponent against B_F, ratio range, dot count, missing fit range | corrected | group_D, methods, synthesis | D-02, D-03, D-06 | no |
| 6 | Square-root signs missing from two claim texts | restored | registry, group_D, claims | D-02, D-03 | no |
| 7 | [48] not opened although B-05 concerns it | opened, added as C-006 | citations, group_B, synthesis | B-05 | no |
| 8 | D-04's dependence on D-03 not marked; per-ν test absent | blocked by D-03; evidence added to D-03 | group_D, methods, synthesis | D-03, D-04 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: the paper's literature mobility data [6–9] plotted in Fig. 2(e) were not opened, and E-04 (Supported, Low confidence) rests on them as plotted (C-007 to C-010, unverified). Background references were not opened. The full text of [32] was not reached (E-03, Cannot Evaluate).
