# Phase 5: Methods deep-dive

## Topic 1: Slit-smeared VSANS measurement

**What the paper does.** Sec. 2.5–2.6: event-mode multi-slit data, 20 min frames, absolute scale after Zuo et al.; model smeared, data not desmeared.
**What standard practice requires.** Smear the model with the instrument function and check against standards [C-004].
**Assessment.** Sound in approach. The single slit length replaces a wavelength-dependent resolution, which the paper states.
**Claims affected.** A-01, A-02, A-03.
**What would close it.** A standard-sample fit with the same slit parameters.

## Topic 2: Sample preparation and controls

**What the paper does.** One dilution series; coagulant added; loaded within 3–5 min; 25 °C.
**What standard practice requires.** A no-coagulant time series, repeat preparations, pH and a gel-time measure for kinetics [C-006].
**Assessment.** Gap. No time control, no replicate, no pH, gel outcome not reported. 2 wt% GDL at every milk concentration gives very different acid-to-protein ratios, which the paper notes.
**Claims affected.** C-03, C-06, E-03, E-04.
**What would close it.** Blank kinetic runs, duplicates, pH logs.

## Topic 3: Fractal fitting and its sensitivity

**What the paper does.** Sphere (fixed lognormal R, PD) × Teixeira–Chen S(Q); Df and ξ refined; no fitted curves shown for gel data.
**What standard practice requires.** Show fits and residuals; state scale, background, bounds; test correlations [C-007].
**Assessment.** Gap.

Reviewer reimplementation (speculative to the extent that the authors' SasView settings are unstated), checked in Phase 7 with the sasmodels `fractal` kernel that SasView uses: lognormal radius (median R, σ = PD), form factor and S(q,R) averaged over radius with volume-squared weight, sasmodels slit smearing with slit length 0.02 Å⁻¹ and width 0.0002 Å⁻¹ (a length of 0.01 changes slopes by ≤0.03).

| Case (g/mL) | ξ (Å) | Df pair | rms of Δlog10 I after free scale | max |
|---|---|---|---|---|
| 0.025 | 4000 | 2.66 / 2.85 | 0.013 | 0.042 |
| 0.05 | 3000 | 2.50 / 2.85 | 0.025 | 0.078 |
| 0.10 | 4100 | 2.22 / 2.85 | 0.026 | 0.085 |
| 0.15 | 4000 | 2.15 / 2.85 | 0.028 | 0.094 |

Range 6×10⁻⁴–5×10⁻³ Å⁻¹. Model smeared slope at 0.025 g/mL, Df 2.85, ξ 4087 Å: −1.77 (6×10⁻⁴–2×10⁻³), −2.88 (2–5×10⁻³); even Df 2.999 gives −1.83 in the low range. The data (Fig. 1H, digitized) give −2.3 to −2.7 across these ranges, about −2.45 at low Q.

**Claims affected.** A-01, C-02, D-01 to D-05, E-01, E-03.
**What would close it.** Publication of fits, residuals, parameter files and a χ² map in (Df, ξ).

## Topic 4: Contrast, volume fraction and absolute intensity

**What the paper does.** φ = c_casein × 4 mL/g; micelle SLD 3.08×10⁻⁶ Å⁻²; solvent from whey, lactose, D2O, H2O.
**What standard practice requires.** Micelle SLD and volume describing the same object; measured absolute intensity reconciled with them (unverified judgement, first principles).
**Assessment.** Gap. Reviewer calculation (sasmodels `sphere@hardsphere`, the SasView kernel): solvent SLD 6.10–6.31×10⁻⁶ Å⁻²; Δρ 3.0–3.2×10⁻⁶; Table 3 sizes, stated φ, scale 1, slit length 0.02 Å⁻¹, at Q = 3×10⁻³ Å⁻¹:

| c (g/mL) | model I cm⁻¹ | Fig. 1 ungelled (digitized) | ratio |
|---|---|---|---|
| 0.15 | 4.2×10³ | 540 | 8 |
| 0.10 | 3.2×10³ | 370 | 9 |
| 0.05 | 2.0×10³ | 200 | 10 |
| 0.025 | 1.2×10³ | 100 | 12 |

With a slit length of 0.01 Å⁻¹ the model values double. A micelle SLD including internal solvent (about 5.6×10⁻⁶, assuming casein specific volume 0.73 mL/g) lowers the model by about 30, to below the data. Contrast is a prefactor, so radius and PD are unaffected if the scale was free. Also: Table 2 casein fractions (0.15, 0.104, 0.053, 0.027) differ from 0.272 × c × 4 (0.163, 0.109, 0.054, 0.027), presumably through an unstated definition of g/mL; minerals are left out of the solvent SLD.
**Claims affected.** A-04, B-03.
**What would close it.** Stated scale factors and a solvated-micelle contrast.

## Topic 5: Consistency of text, tables and figures

**Assessment.** Gap. Fig. 1 E–H labels exchanged (C-07); Fig. 3 caption says X-axis shifts for intensity shifts; Sec. 3.2 cites "Fig. 4" for the compensated plots of Fig. 5; Fig. 6 legend says crosses and caption uses ζ where the text uses ξ; Table 1 header gives SLD in Å⁻¹ and lists no densities for three components although the caption says they are listed; GDL frame 29 at 20 min per frame means 10 h against a stated 6–8 h continuous; Q_min 2.8×10⁻⁴ (instrument) against 5.3×10⁻⁴ (data used) is explainable. Fig. 6 values agree with the text.
**Claims affected.** C-07, D-03.
**What would close it.** Corrections.

## Topic 6: Uncertainty, replication and availability

**Assessment.** Gap. Fit errors only; one run per condition; no data or code statement, no parameter files.
**Claims affected.** B-03, D-01 to D-05, E-03.
**What would close it.** Repeats, deposition of reduced data and SasView projects.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | uncertainties and origin | departs | Topic 6; B-03 |
| P-3 | calibration described | complies (by reference) | Topic 1 |
| P-4 | controls and alternatives | departs | Topic 2; C-06 |
| P-5 | processing described, robust | departs | Topic 3 |
| P-6 | evidence proportional | departs | E-02, F-02 |
| P-7 | internal consistency | departs | Topic 5 |
| P-8 | numbers recompute | departs | Topic 4; A-05 |
| P-9 | separate panels, separate data | complies | panels in Figs. 1, 5, 7 differ |
| P-10 | replication stated | departs | Topic 2 |
| P-11 | analysis choices disclosed | departs | frame selection for fits not explained |
| P-12 | scatter and error bars | not enough detail to tell | error origin unstated |
| P-13 | resolution applied and checked | complies | Topic 1 |
| P-14 | fits shown, Q range adequate | departs | Topic 3 |
| P-15 | contrast and intensity consistent | departs | Topic 4 |
| P-16 | aggregation regime consistent | departs | E-02 |
| P-17 | driving variable measured | departs | Topic 2; C-03 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are listed in 07_verification.md.
