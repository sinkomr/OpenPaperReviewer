# Phase 5: Methods

## Topic 1: Transport measurement

**What the paper does.** Four-probe I-V, 1 µV/cm, maximum-Lorentz-force geometry, ~77.4 K, up to 1.5 T, both polarities at fixed mounting (pp.6-7).
**What standard practice requires.** Stated criterion, geometry, field and temperature; polarity check; zero-angle reference.
**Assessment.** Sound for criterion, geometry and polarity reversal. Gap: no Ic uncertainty, one specimen per tape, no description of how θ = 0 was set.
**Claims affected.** A-04, D-09.
**What would close it.** Error bars, repeat mounting, a stated angle reference.

## Topic 2: Samples

**What the paper does.** Table 1: four pilot-line tapes of different RE, HTS thickness 1.05-1.60 µm, self-field Ic 84-148 A.
**What standard practice requires.** Several specimens or matched controls to attribute differences to composition; microstructure to attribute them to pinning.
**Assessment.** Gap: composition confounded with thickness and processing; no texture or defect data.
**Claims affected.** E-01, E-02, E-05.
**What would close it.** Matched-thickness series with TEM/XRD.

## Topic 3: Fitting and model comparison

**What the paper does.** Fits Eq. (1), Lorentzians (Eq. 3) and Eq. (7); ranks by an "adjusted" R (Tables 2-4).
**What standard practice requires.** Define the statistic, fitted data, weights; publish the exact fitted function.
**Assessment.** The fits themselves are largely reproducible (below), which is a strength. Gaps: the APM formulas printed are not those fitted; R adjusted is not defined; model ranking rests on third-decimal differences.
**Claims affected.** D-02 to D-05, D-08, C-04.
**What would close it.** Exact expressions, code, and data.

Method used by this review: the plot images embedded in the PDF (about 900 x 1150 px, lossless) were extracted, axes calibrated from their tick marks, and marker centroids located on the grid-line-free colour or dark mask; closed symbols were used for SmBCO. Typical reading error about ±0.5 A or less; blob merging loses some points near peaks. R² is the unadjusted coefficient on these points.

| Data | Result |
|---|---|
| YBCO, Table 2 γ | R² 0.97, 0.97, 0.98, 0.99, 1.00 |
| GdBCO, Table 2 γ | 0.96, 0.92, 0.89, 0.86, 0.86 |
| GdBCO, Table 3 | 1.00, 0.97 (0.3 T row, see C-04), 1.00, 0.98, 0.99 |
| SmBCO, Table 3 | 0.94, 0.98, 0.98, 0.99, 1.00 |
| GdBCO, Eq. (7) as printed, θ from normal | 0.97, 0.82, 0.75, 0.71, 0.74 |
| GdBCO, Eq. (7) as printed, opposite θ0 sign | 0.82, 0.56, 0.56, 0.67, 0.74 |
| GdBCO, θ0 in kL factor | 1.00, 1.00, 0.99, 0.98, 0.98 |
| SmBCO, reconstructed form of D-04 | 0.99, 0.99, 0.98, 0.97, 0.99 (only 9 and 3 closed points resolved at 1 and 1.5 T) |

The GdBCO (θ0 in kL factor) and SmBCO reconstructed curves were also compared with the fitted curves drawn in Figs. 13 and 14: median offset about 0.05 A.

## Topic 4: Scaling analysis

**What the paper does.** Fits f(θ) at each field, then plots Ic against H/f(θ) with one γ (Fig. 8).
**What standard practice requires.** Test Ic(H,θ) = Ic(H/f(θ)) globally with Ic(H̃) free [C-002, C-003].
**Assessment.** Gap, with consequence: per-field fits assume Ic ∝ 1/H̃, and Fig. 8's abscissa range implies γ ≈ 3.4, not the stated 6.7. A global collapse of the YBCO data works at γ ≈ 11.6 (RMS scatter 0.06 in ln Ic against 0.19 at 3.4). Collapse is close, not exact; for GdBCO it is poorer (0.09 at γ ≈ 5.5).
**Claims affected.** B-03, B-04, B-05.
**What would close it.** Corrected Fig. 8 and a global fit.

## Topic 5: Alternative origins of polarity asymmetry

**What the paper does.** Attributes Lorentz-force-sense dependence to anisotropy of the pinning well.
**What standard practice requires.** Exclude unequal surface barriers at the two HTS interfaces [C-004].
**Assessment.** Gap.
**Claims affected.** E-03, D-04.
**What would close it.** Surface modification or thickness series.

## Topic 6: Availability

**What the paper does.** No data or code statement.
**What standard practice requires.** Data and fit code, or enough detail to redo.
**Assessment.** Gap; the egg-shaped model cannot be rebuilt from the text.
**Claims affected.** D-04, D-05.
**What would close it.** Deposit Ic(θ, H) tables and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on Ic and parameters | departs | Topic 1 |
| P-3 | Polarity, zero angle, remounting controls | not enough detail to tell | Topic 1; A-05 |
| P-4 | Fit function and statistic stated | departs | Topic 3 |
| P-5 | Evidence proportionate to claims | departs | E-01, E-02, E-05 |
| P-6 | Equations, tables, figures agree | departs | D-02, D-03, B-04, C-04 |
| P-7 | Sample number and comparisons | departs | Topic 2; D-08 |
| P-8 | Global scaling test | departs | Topic 4 |
| P-9 | Angle convention consistent | departs | D-02 |
| P-10 | Surface barrier excluded | departs | Topic 5 |
| P-11 | Vortex-path components reproducible | complies, except one entry | C-03, C-04 |

## Effect on verdicts

No verdict changed.
