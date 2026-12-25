# Methods deep-dive

## Topic 1: Rate-equation model and its regime

**What the paper does.** Three-state spinless Pauli master equations for an excited state of the N+1 state (Eqs. 1-5) and of the N state (SM VI).

**What standard practice requires.** Sequential tunnelling, k_BT above the level broadening, consistent degeneracy [C-006].

**Assessment.** Sound in structure: an independent implementation reproduces Figs. 2c, 3, 4 and 5e (the last only with E_E = E_G - ΔE). Gap: broadening condition fails for Γ_E = 50 GHz and for the fitted values (ħ·2Γ_E = 51-66 µeV against k_BT of 8.6-53 µeV); spin degeneracy is used to extract Γ_G (S1-S2) but not in the thermocurrent model; the SM VI definition of E_E has the wrong sign; relaxation has no thermally activated reverse rate (a small effect, e^(-ΔE/k_BT) = 0.015 at 0.62 K and 226 µeV).

**Claims affected.** B-02, B-03, D-01, E-07.

**What would close it.** A broadened-level calculation and a spin-resolved rate model.

## Topic 2: Criterion and thermal-bias dependence

**What the paper does.** Infers the conditions for additional zeros from a few parameter sets.

**What standard practice requires.** A parameter map or analytic condition.

**Assessment.** Gap. For γ = 0, J ∝ Γ_G Δ_G/(1-s_G) + Γ_E Δ_E/(1-s_E), with Δ = (f_L-f_R)/2, s = (f_L+f_R)/2, so the zeros depend on Γ_E/Γ_G and the two temperatures. Above the window the single zero moves to near -ΔE. Scans show a bounded window in Γ_E/Γ_G for additional zeros that narrows with T_L: about 8.5-430 at 0.25 K, 5.2-28 at 0.5 K, 4.4-10.6 at 0.8 K, 4.1-7.8 at 1.0 K (ΔE = 150 µeV, T_R = 0.1 K, γ ≈ 0).

**Claims affected.** C-05, C-06, C-07.

**What would close it.** Publish the map.

## Topic 3: Noise heating and thermometry

**What the paper does.** White noise on the source; T_L, T_R from a ground-state fit at zero drive; at 60 mVpp T_R held fixed and T_L fitted.

**What standard practice requires.** Both temperatures determined at each drive, and rectification excluded [C-003, C-008].

**Assessment.** Gap. No bandwidth or attenuation given in this paper ([32] states 80 MHz); no thermometry at drive; no swap or frequency control reported for this data, although the cited earlier work used a swap test; tunnel barriers are asymmetric by about 4.8 (Fig. S3).

**Claims affected.** D-07, D-08, D-09, E-08.

**What would close it.** Source-drain exchange at 60 mVpp, several drive levels, both temperatures fitted.

## Topic 4: Fit and comparison with data

**What the paper does.** Three-parameter least squares on the ε_g > 0 half of one trace.

**What standard practice requires.** Stated objective, weighting, bounds, uncertainties, correlations, residuals.

**Assessment.** Gap. The curve fits worse than a zero line (about 100 against 45 pA² over ε_g > 0, read points), γ does not affect the curve within noise, T_L sits at its bound, the plotted curve is cut at 0.025 meV where the model turns large and positive (+43 pA at -0.049 meV). An unweighted refit to read points is approximate.

**Claims affected.** E-01 to E-05, F-01.

**What would close it.** Overlay with residuals and confidence intervals over all data.

## Topic 5: Spectroscopy, rates and calibration

**What the paper does.** Γ_G from saturation currents, ΔE from pulsed-gate data, lever arm from diamonds.

**What standard practice requires.** Uncertainties propagated from readings.

**Assessment.** Spectroscopy is a real strength: the excited line and rates are measured on the same device. Gaps: ±0.015 GHz on Γ_eff does not follow from the inputs (±0.054 GHz), the positive plateau is not flat, ΔE and the lever arm carry no uncertainty.

**Claims affected.** D-01, D-02, D-04.

**What would close it.** Error analysis for each.

## Topic 6: Availability

**What the paper does.** No data or code statement; a Python fitting script is mentioned.

**What standard practice requires.** Deposited data and code.

**Assessment.** Gap.

**Claims affected.** E-04.

**What would close it.** Deposit traces and script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Code available or described | departs | Topic 6 |
| P-3 | Values agree across sections | departs | E-02, E-03, E-06 |
| P-4 | Derived numbers recomputable | departs | D-01, E-06, E-07 |
| P-5 | Figures match text | departs | E-01, E-02 |
| P-6 | Separate panels separate data | complies | Figs. 3-5 are distinct calculations or sweeps |
| P-7 | Control where effect absent | departs | D-07; zero drive only |
| P-8 | Protection against expectation | departs | Topic 4 (fit bounds chosen from theory) |
| P-9 | Alternatives tested | departs | D-08, D-09 |
| P-10 | Processing steps described | not enough detail to tell | Topic 4 |
| P-11 | Unprocessed data shown | complies | Fig. 5 shows measured points |
| P-12 | Robust to choices | departs | E-04, C-06 |
| P-13 | Evidence proportionate | departs | E-05 |
| P-14 | Independent lines of evidence | departs | E-05 |
| P-15 | Conclusions no stronger than results | departs | C-06, E-05, F-01 |
| P-16 | Validity limits respected | departs | B-03 |
| P-17 | Devices and sweeps stated | departs | D-07 |
| P-18 | Effect sizes with uncertainty | departs | E-03 |
| P-19 | Analysis choices disclosed | departs | Topic 4 |
| P-20 | Scatter fits error bars | not enough detail to tell | error-bar origin not stated; D-07 |
| P-21 | Uncertainty on headline quantities | departs | E-04, D-04 |
| P-22 | Uncertainty propagated | departs | D-01 |
| P-23 | Calibration described | departs | D-02, Topic 3 |
| P-24 | Broadening below k_BT | departs | B-03 |
| P-25 | Same degeneracy convention | departs | D-01 |
| P-26 | Rectification excluded | departs | D-08 |
| P-27 | Both temperatures at drive | departs | D-08, E-08 |
| P-28 | Identifiability and goodness of fit | departs | E-04 |

## Effect on verdicts

No verdict changed.
