# Verification log

Done in a fresh context: yes
Web access: yes (Crossref, OpenAlex and the source texts downloaded earlier in the run; no publisher page that had returned 403 was requested again)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Tian, Ye, Jin, PRL 103, 087206 (2009) | full_text (arXiv v1) | error | unsupported | The review cited it for saying a temperature series of one film cannot separate side jump, intrinsic and inelastic terms. In its scaling the ρxx² coefficient of such a series is the intrinsic term. D-02, I-3, methods Topic 3 and the reference note rewritten; quotation replaced with a verbatim one. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009, C-010, C-011, C-013, C-014 (12 sources). C-001, C-006, C-011, C-013 and C-014 were checked against abstracts only. The year differences reported by the record lookup for C-002, C-005 and C-010 are preprint year against publication year. The published venue of C-005 was added in the synthesis. No C-012 is cited anywhere. The corrections to refs [34] and [44] and the journal version's record were confirmed in Crossref.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, F-01: M/Ms, 350 K | 0.59 at 0.3 T, 0.77 at 0.5 T, 0.95 at 1 T | 0.59, 0.77, 0.94 | pixel trace of Fig. 3(b), saturation 600 | yes |
| D-05, F-01: ρ_A/ρ_A(sat), 350 K | 0.37, 0.72, 0.95 at 0.3, 0.6, 0.9 T | 0.38, 0.71, 0.94 | pixel trace of Fig. 4(d), saturation 7.0 | yes |
| F-01: residual at 0.3 T | about −1.6 µΩ cm | −1.5 to −1.6 | 6.97 × (0.59 − 0.37 or 0.38) | yes, within reading |
| F-01: emergent field | 50-500 T | 54-540 T | 1.63×10⁻⁸ / (0.3 × R0) | yes |
| F-01: bubbles at ~100 nm | about 0.01 µΩ cm | 0.012 | B = 4.14×10⁻¹⁵/(10⁻⁷)² = 0.41 T; ×0.3×10⁻⁹ | yes |
| F-03: loop in Fig. 4(d) | none | none resolved | 350 K line is about 4 pixels wide horizontally, as at 200-300 K; 1 pixel ≈ 0.023 T | yes, resolution now stated |
| F-03: expected zero-field residual | 0.8 µΩ cm | 0.78 | 6.97 × 67/600 | yes |
| F-04: Fig. 6(a) at H = 0 | 300 K 0.4 ± 0.1; 350 K 0.48 ± 0.08 | 200 K 0.23; 300 K 0.28; 350 K 0.48 | pixel trace; ratios 0.33, 0.24, 0.29 against 0.34, 0.20, 0.12 | no at 300 K: corrected |
| D-02: non-intrinsic part at 2 K | −134 S/cm, 39 % | 134 S/cm below β (28 % of β, 39 % of the measured value); fitted α′ term only −43 S/cm | least squares: intercept −0.069 µΩ cm, β = 478; −0.069/40² = −43 | partly: corrected |
| D-04: angle to [010] | about 66° | 66.0° to the lattice a₂; 45.2° to the Cartesian y normal to a₁ | (112̄1) = Miller (111), a = 6.759, c = 4.72 | yes; qualifier added. c: 54.4° |
| B-03: K_eff from the area | about 2×10⁵ J/m³ | 1.4-2.1×10⁵ | area between anhysteretic loops, 0.30 T × Ms (480-700 kA/m) | yes, within ±30 % |
| B-01: paramagnetic estimate | order 1 emu/cm³ | 1.45 | Curie-Weiss with the stated inputs | yes |
| B-04 | 7.05 µB | 7.05 | cell 186.7 Å³, two formula units | yes |
| C-04: MR slope | 0.24 µΩ cm/T | 0.24 | 0.02 × 83 / 7 | yes |
| D-08, D-09 | 2.23; 94.8 % | 2.23; 94.8 % | as stated | yes |

## 3. Quotations

All 45 claim texts were matched against the paper's text by `build_claims.py`: 41 exact, 2 as words only (D-07, G-02: math italic and a page break), 2 not found (A-01: combining overline; F-07: line-break hyphen). All four were checked by eye and are verbatim. Locations of F-04 to F-07 were p. 16 and are p. 17; corrected in the registry and blocks.

## 4. Consistency

Verdicts, severities and confidences agree between blocks, the synthesis table and the rebuilt `claims.json` (validator).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 | The residual is a measured 1.6 µΩ cm, so a narrower statement stands | yes: a residual is not a topological Hall resistivity, which is the content of the claim | none, Critical kept | — |
| F-02 | The abstract says only "possibility" | partly: the Conclusion and p. 15 assert stabilization without that hedge | none, Critical kept | — |
| G-02 | Calculated momentum-space topology stands alone | yes: the claim is that both are intertwined | none | — |
| C-04 | The abstract says "consistent with"; the SI may hold angle dependence | yes: the Conclusion says the MR "signals the presence" of the anomaly; no such test is described | blocked-by C-03 removed (the inference fails on its own) | — |
| C-03 | The data are in the SI | yes (Cannot Evaluate) | none | — |
| A-02 | XRD and GIXRD show no other peak | yes, Fe3Si overlap and M(400 K) | none | — |
| B-01 | Substrate or holder background | yes; GaAs is diamagnetic | none | — |
| B-02 | c is inclined, so neither loop is along the easy axis; SI has more | yes | evidence corrected (unequal field ranges) | — |
| B-03 | A different K definition | yes | wording corrected | — |
| B-05 | Steps may be texture switching | yes | none | — |
| D-02 | Tian scaling makes β intrinsic; side jump is not in it | no: the review had said otherwise | statement corrected, verdict kept on the misfit; confidence High to Medium | — |
| D-04 | Same order of magnitude | yes (strongest reading) | angle qualified | — |
| D-05 | Wording only; the difference is the separate Hall term | no | severity Major to Minor | p. 15, decomposition ρ = R0H + RsM + ρ_THE; p. 11, ρ_A taken from the high-field extrapolation. The saturated conductivities and every conclusion stand with the sentence corrected. |
| D-06, D-07, D-14 | Supporting arguments; the TYJ fit carries the intrinsic claim | yes, D-02 narrows it | none | — |
| D-10 | p. 14: β is an effective coefficient, so 340 against 333 is not inconsistent | partly | verdict Contradicted to Unsupported; confidence High to Medium | p. 14: the data do not contradict a low-temperature intrinsic value; they do not establish it. Major kept. |
| E-01 | Node table is in the SI | yes (Cannot Evaluate) | none | — |
| F-03 | Raw loops used for the subtraction may be hysteretic | yes, marked as hypothesis | resolution and processing caveat added | — |
| F-04 | Panels 6(a) and 6(c) agree | partly | numbers corrected: disagreement is at 350 K only; verdict kept | — |
| G-01 | DFT plus compatible transport | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-008 cited for a statement it does not make | D-02 reasoning rewritten; C-008 status corrected | group_D, 05, 06, ref_38, citations | D-02, D-10 | confidence only |
| 2 | "−134 S/cm non-intrinsic term under the paper's own β" overstated what the fit contains | α′ term −43 S/cm; remainder is misfit | group_D, 06 | D-02, D-10 | see 3 |
| 3 | D-10 Contradicted although the paper calls β effective | Unsupported, Medium | group_D, 06 | D-10 | yes |
| 4 | D-05 severity did not meet the Major test | Minor; moved to minor points | group_D, 06 | D-05 | severity |
| 5 | Fig. 6(a) zero-field value at 300 K read too high | 0.28; disagreement with 6(c) at 350 K only | group_F, 00, 06 | F-04 | no |
| 6 | "Which one sample cannot do": in-plane loops stop at 0.5 T and are still rising | Statement withdrawn | group_B, 05, 06 | B-02 | no |
| 7 | B-03 said the formula is in the SI; the paper does not say so | Reworded | group_B | B-03 | no |
| 8 | No-loop statement had no resolution limit | Added | group_F, 06 | F-03 | no |
| 9 | C-04 listed as blocked by C-03 | Removed | group_C | C-04 | no |
| 10 | Angle to [010] depends on the axis convention | Qualified | group_D | D-04 | no |
| 11 | Page numbers of F-04 to F-07 | p. 17 | registry, group_F | F-04 to F-07 | no |
| 12 | Not noted: 20 K curve of Fig. 4(d) main panel is about half its inset and Fig. 4(g) | Noted | group_D, 06 | D-01 (unchanged) | no |

Final sweep: after corrections, a search of the phase files found no remaining use of C-008 for the withdrawn statement.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
