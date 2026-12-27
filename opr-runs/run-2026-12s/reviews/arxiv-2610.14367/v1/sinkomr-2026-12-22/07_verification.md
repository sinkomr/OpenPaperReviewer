# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was in error or could not be opened.

Valid: C-001 to C-011 (11 sources). The record lookup matched all 11. The quotations of C-001, C-002, C-003, C-004, C-007, C-008 and C-009 were compared with copies of the full texts, and those of C-010 and C-011 with the abstracts in the Crossref and OpenAlex records. C-005 and C-006 are confirmed by the quotation and URL recorded in Phase 4 and support only Minor findings. C-002 was also checked against its Fig. 3a (D‖ stays below 0.005 within 0.06 eV of the valence-band edge) and Eq. (5) (Dxx = -D‖/2).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01 | prefactor 3/2 times Eq. (4) | 3/2 | chi_yxz = -C ε_yxz Dxx = C Dxx; chi_yzx = -C ε_yzx Dzz = 2C Dxx; sum 3C Dxx, against 2C Dxx in Note 3 (C = e³τ/2ħ²) | yes |
| E-03 | 0.093, 0.115; 0.062, 0.077 | 0.0925, 0.115; 0.0617, 0.0768 | D = 2ħ²χ/(e³τ), and two thirds of it, with τ = 308 and 294 fs | yes |
| E-04, D-04 | \|Dxx\| about 0.005 or less to 0.16 eV below the edge; 0.06 to 0.08 near -0.68 eV | same, on the valence side | Fig. 3d image enlarged. Values of this size also occur on the conduction side, so "only near -0.68 eV" was narrowed | yes, after correction |
| E-04 | about 5×10¹⁸ cm⁻³, E_F 0.05 to 0.07 eV | 4.6×10¹⁸ cm⁻³, 0.068 eV | n_s = 1/(e × 27 Ω/T) = 2.3×10¹⁷ m⁻²; n = n_s/50 nm; E_F = ħ²(3π²n)^(2/3)/2m* | yes |
| E-04 | (added) density from resistivity | 7×10¹⁶ cm⁻³ | n = 1/(eρμ), ρ = 2.8×10⁻⁴ Ω·m, μ = 0.3445 m²/Vs | added |
| E-04 | C-002: below 0.0025 | below 0.0025 | half of D‖ < 0.005 | yes |
| C-02 | 0.41 to 0.50 at 22.5°; required 0.71 | same in the first quadrant; 0.31 at 202.5°/225° (LH) | Fig. 2c-e; sin 45° | yes |
| C-02 | curves miss 45° points by 15 to 30% | points exceed curves by about 14 to 33% | curve maxima 0.96 and 1.52; points 1.12 to 1.28 and 1.74 to 1.83 (10⁸ V/A²) | yes, rewording |
| C-02, C-08 | in-plane form requires 0.38 and 0.92; data 0.50 | 0.38, 0.92; 0.50 | sin²θ cosθ; Suppl. Fig. 1 | yes |
| C-05 | 2.28, 2.82; in-plane 16 to 18 times larger | 2.28, 2.82; 18 and 16 | 5.27/2.31, 6.26/2.22; 2350/128, 2830/178 | yes |
| F-01 | Fig. 4a,c are half of Suppl. Fig. 3c,a | 0.501 ± 0.001, 0.498 ± 0.001 | markers re-digitised from the embedded images, ten temperatures | yes |
| E-02 | R_sheet 79 Ω; t of 3 to 7 µm | 78.5 Ω; 3.2 to 7 µm | 1/(n_s e μ); ρ/R_sheet | yes |
| E-02, synthesis | ρ about 70 times above the Hall estimate | 64 to 140 times | 2.5 to 5.5×10⁻⁴ over 3.9×10⁻⁶ Ω·m | no, corrected to 60 to 140 |
| F-03 | out-of-plane coefficients low by about 10⁴; in-plane γ by 10⁴, RH β by about 10 | 1.1 to 1.4×10⁴; γ 6×10³ to 8×10³; RH β 7 | quadratic fits to re-digitised points against Table 2 and Suppl. Table 2 | yes |
| F-04, F-05, F-07 | γ not resolved in any panel | \|γ\|/SE = 0.6, 1.3, 0.2, 0.2 | refit of re-digitised points | yes |
| E-02 (random) | 294 fs; 308 fs needs μ near 3610 | 293.8 fs; 3610 | τ = μm*/e | yes |
| C-04 (random) | differ by 19% | 1.188 | 6.26/5.27 | yes |
| Synthesis §4 (random) | 28% | 1.281 | 1.64/1.28 | yes |

## 3. Quotations

All 33 claim texts were matched against the paper's text: 31 exactly. A-03 and C-03 were not matched because a word is hyphenated across a line break; both were checked by hand and are verbatim (p. 6, abstract). The Methods quotation in B-01 is verbatim.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 (Critical) | chi_xxx has no BCD term, so a larger chi_yxz points to the BCD | yes: chi_yxz has its own extrinsic terms (Eq. 6) | none | — |
| D-04 (Critical) | The abstract's calculation concerns the texture and the sign reversal, which Fig. 3b-d show | no: the block treated the whole claim as failing although D-03 is Supported | verdict raised to a narrower form, severity Critical to Major | Results pp. 8-9, Fig. 3b-d: a traceless dipole that reverses with handedness. The narrower statement survives; the size (E-04) and the "hedgehog" (D-01) do not |
| E-04 (Critical) | The curves of Fig. 3d reach 0.06 to 0.08, and the Fermi level may be deep | yes; a second density route was added | answered with evidence | — |
| F-06 (Critical) | Cin appears only in δ, and γ and δ share a sign | yes: F-05, and the in-plane data scale the same way | none | — |
| G-01 (Critical) | A chirality-odd voltage appears in the one channel the BCD allows | yes: that observation is C-03 and does not measure the BCD | none | — |
| B-01 (Major) | Methods describe 30° rotation and comparison with models | yes: tilt sense, simulations and link to Devices 1 and 2 are absent | none | — |
| C-02 (Major) | Zeros and sign follow the model, and the fit follows the trend | yes: the amplitude is the reported quantity and the shape misses it | none | — |
| C-03 (Major) | Symmetry requires reversal and two devices show it | yes | none | — |
| C-05 (Major) | The arithmetic of Table 1 and Suppl. Table 1 is right | yes | none | — |
| C-07 (Major) | Eq. (3) and Note 2 give the route | yes: its inputs are not reported | none | — |
| D-01 (Major) | Pp. 8-9 describe the plotted pattern correctly and "hedgehog" is loose usage | yes: the claim also asserts non-trivial topology, which the abstract relies on | none | — |
| E-01 (Major) | Table 1's LH value already corresponds to the correct prefactor, so only the printed equation is wrong | partly | severity Major to Minor | Table 1 (p. 19) with the inputs of p. 10 reproduces the LH value under the corrected formula; the order of magnitude of Dxx and the comparison with Fig. 3d stand |
| E-02 (Major) | A Hall mobility was measured (Suppl. Fig. 2) | yes: one trace, inconsistent with ρ and thickness | none | — |
| E-03 (Major) | The LH value is right and the RH one is off by about 12% | partly | severity Major to Minor | Table 1 (p. 19) and p. 10: sign and order of magnitude are unchanged by correcting the RH entry |
| F-01 (Major) | The quadratic form survives a swap or rescaling of the abscissa | yes: the scaling analysis still needs a measured ρ_l | none | — |
| F-05 (Major) | A dominant C1sj would give opposite signs | yes: it need not dominate both γ and δ, and γ is unresolved | none | — |
| F-07 (Major) | Side jump in-plane is taken from ref. 41 (p. 11) | yes: that work's coefficient pattern differs from these data | none | — |
| G-02 (Major) | The selection rule holds | yes: the narrower form is stated | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 rated as not standing in any form | Partially Supported, Major, Medium confidence; narrower statement given; blocked-by removed | group_D, synthesis, claims.json | D-04 | yes |
| 2 | E-01 severity above the rubric's test | Minor; finding moved to minor points | group_E, synthesis, claims.json | E-01 | severity only |
| 3 | E-03 severity above the rubric's test | Minor; finding moved to minor points; later main problems renumbered | group_E, synthesis, claims.json | E-03 | severity only |
| 4 | "0.06 to 0.08 only near -0.68 eV" ignored the conduction side | "on the valence side" | group_E, synthesis | E-04 | no |
| 5 | Fermi-level estimate used only one of two inconsistent transport numbers | added the resistivity route | group_E, synthesis | E-04 | no |
| 6 | "about 70 times" | "about 60 to 140 times" | group_E, synthesis | E-02 | no |
| 7 | 45° misfit wording and quadrant not stated | "points exceed curves by about 15 to 33%"; first quadrant named | group_C, synthesis | C-02 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-005, C-006, C-010 and C-011 were read as abstracts only.
