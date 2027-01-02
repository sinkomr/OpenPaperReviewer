# Phase 5: Methods deep-dive

## Topic 1: ZF-µSR analysis
**What the paper does.** Fits Eq. 5 (static Kubo-Toyabe times exponential plus background), reports Δ(T) with "λ Fixed", and a PCA (p. 4-5, Fig. 2d-f).
**What standard practice requires.** Extra relaxation setting in at TC, normal-state points, longitudinal-field test [C-004].
**Assessment.** Gap. No onset at TC, no LF data, Λ not reported, the scatter in run 2 exceeds the errors, PCA omits three temperatures. Sound: two runs were taken and no order is seen.
**Claims affected.** D-01 to D-04, D-06, F-03, G-01.
**What would close it.** Dense high-statistics runs across TC, LF decoupling, both rates and fit constraints reported.

## Topic 2: TF-µSR and penetration depth
**What the paper does.** Two-component fit (Eqs. 1-2), σ_sc by quadrature, conversion by Eq. 3, one-gap fit.
**What standard practice requires.** One conversion formula with its range stated [C-003].
**Assessment.** Sound data and temperature dependence; gap in conversion: 376 nm (text), 421 nm (printed Eq. 3), 466 nm (Fig. 2c). Fig. 2a's legend swaps the two temperatures. The quadrature subtraction of σ_n = 0.082 recomputes.
**Claims affected.** C-05, C-06, C-07, C-08.
**What would close it.** One formula, a corrected legend.

## Topic 3: Specific heat
**What the paper does.** Debye-Sommerfeld fit at 1.1-2 K; α-model fit (Eqs. S9-S11).
**What standard practice requires.** Entropy balance, stated construction, competing models [C-008].
**Assessment.** Gap. Fig. 1f and S3 disagree near TC; S3 shows about 9% entropy imbalance and C/γT near 0.4 at the lowest T; no competing model. Sound: a clear bulk jump and data down to 60 mK.
**Claims affected.** C-01 to C-04, C-07.
**What would close it.** Raw Cp, addenda description, residual-term fit.

## Topic 4: Structure and sample
**What the paper does.** Powder XRD Rietveld, EDAX, one polycrystalline batch.
**What standard practice requires.** Absolute structure needs single-crystal anomalous scattering; refinement statistics.
**Assessment.** Gap for handedness; phase identification sound. No synthesis conditions or R factors.
**Claims affected.** A-01, A-03, G-02, E-02.
**What would close it.** Flack parameter; corrected Table S1.

## Topic 5: Uncertainties and consistency between techniques
**What the paper does.** Quotes errors to one in the last digit on many derived quantities.
**What standard practice requires.** Propagate input uncertainties.
**Assessment.** Gap. HC1, θD, λGL, κ and HP errors do not follow from inputs; HC2 differs by probe; TC is 1.1 (onset), 0.96 (Cp), 0.9 K (µSR); Δ/kBTC is 1.43 or 1.23.
**Claims affected.** B-03, B-04, B-07, C-02.
**What would close it.** Error budgets and stated TC criteria.

## Topic 6: Calculations
**What the paper does.** DFT and Wannier surface spectra; GL symmetry analysis.
**What standard practice requires.** Band overlay for Wannier models; correct basis functions.
**Assessment.** Band structure settings are stated and adequate; the orbital list, missing Fig. 3(i), Table S2 basis and d-vectors need correction. The computed DFT does not include a gap calculation.
**Claims affected.** E-04, E-05, F-01 to F-03.
**What would close it.** Input files and corrected expressions.

## Topic 7: Availability
**What the paper does.** No data or code statement.
**What standard practice requires.** Deposited data.
**Assessment.** Gap.
**Claims affected.** none
**What would close it.** Deposit µSR run numbers or files, Cp tables, PCA code.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 1, 6 |
| P-3 | Uncertainties propagated | departs | Topic 5; B-03, B-07 |
| P-4 | Calibration, demagnetization | not enough detail to tell | B-03 |
| P-5 | Control for TRS signal | departs | Topic 1 |
| P-6 | Alternatives tested | departs | C-01, D-01 |
| P-7 | Robust to processing | departs | D-04 |
| P-8 | Conclusions match results | departs | D-06, G-02 |
| P-9 | Independent evidence | departs | G-01 |
| P-10 | Values beyond limits | departs | B-04, C-02, D-01 |
| P-11 | Consistency of values | departs | C-05, D-02, B-02 |
| P-12 | Derived numbers recompute | departs | C-05, F-02 |
| P-13 | Same data across panels | departs | C-03 |
| P-14 | Scatter fits measurement | departs | C-03, D-03 |
| P-15 | Number of samples and runs | not enough detail to tell | Topic 4 |
| P-16 | ZF onset at TC | departs | Topic 1 |
| P-17 | σ-to-λ conversion | departs | Topic 2 |
| P-18 | α-model reproduces data | departs | Topic 3 |
| P-19 | Coordinates and handedness | departs | Topic 4 |

## Effect on verdicts
No verdict changed.
