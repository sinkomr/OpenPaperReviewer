# Phase 5: Methods deep-dive

## Topic 1: Reflectance, derivatives and fits

**What the paper does.** 4 K confocal reflectance contrast, 20-50 averages; maps shown as second energy derivatives; dispersive Lorentzian fits (pp. 13-14).

**What standard practice requires.** Fit parameters, derivative and smoothing settings, raw spectra, and the definition of weight.

**Assessment.** Sound for resolving branch positions: the fitted energies are smooth with 1-2 meV errors. Gap: no undifferentiated spectrum or fit is shown, and weight is not defined.

**Claims affected.** C-05, D-02, E-03.

**What would close it.** Raw spectra with fits and residuals at three densities and in the F_z scans.

## Topic 2: Spectral weight and exciton hybridisation

**What the paper does.** Normalises each branch to its neutral parent (Fig. 2d).

**What standard practice requires.** IX absorption strength comes from admixture with X_B and depends on detuning [C-003], so a change of branch energy changes the weight without any change of quasiparticle residue.

**Assessment.** Gap. Reviewer's calculation: admixture f(E) = J²/((E_B - E)² + J²), J = 35.8 meV [C-003], E_B = 2.105 ± 0.01 eV (Fig. 3a). At 0.89e12 the ratios f(branch)/f(neutral) are: RP↑ (2.0275 → 2.0355 eV) 1.17-1.23; RP↓ (1.9865 → 1.9955 eV) 1.14-1.17; AP↓ (1.980 eV) 0.90-0.91. Corrected weights: RP↑ 0.55-0.58, RP↓ 0.26, AP↓ 0.70-0.71 (J from 30 to 40 meV, E_B from 2.095 to 2.115 eV). Assumptions: two-level mixing, B exciton unchanged by doping (it is in fact dressed too, which this ignores). The result would be falsified as a correction if neutral-IX absorption strength in the Fig. 3a data does not follow this energy dependence.

**Claims affected.** C-03 to C-07, E-06.

**What would close it.** Calibrate IX strength against energy from the neutral field scan and divide it out.

## Topic 3: Gate calibration

**What the paper does.** Capacitor model, d = 26 nm from optical contrast, ε_hBN ≈ 3, ε_MoS2 ≈ 7 (p. 14).

**What standard practice requires.** Stated onset voltage and thickness uncertainty; AFM thickness is used, for example, in [C-009].

**Assessment.** Slope and field value recompute correctly (1.28e12 cm⁻²/V; 33.0 mV/nm). Gap: the onset offset (about 0.3 V) and uncertainties are not stated.

**Claims affected.** A-04, E-02, E-04.

**What would close it.** AFM thickness; independent density calibration.

## Topic 4: Model and its comparison with data

**What the paper does.** Ladder T-matrix with E_T = 6, 58, 70 meV; density scaled by 1.23 (pp. 10-11). Details in S5, not available.

**What standard practice requires.** Stated masses, coupling and broadening; all adjusted parameters declared; energies and weights compared [C-001].

**Assessment.** The approach is appropriate and the direction of the effect is right. Gaps: energies not compared (calculated AP↓ redshifts about 10 meV over the measured density range while the data are flat); no IX-B coupling; a fitted density scale. Reviewer's simplified check: Σ(ω) = Σ_c a/ln(E_T,c/(-ω)), a = (E_F)(m_e/μ), one valley per channel, m_e/μ = 1.3-1.5, E_F = 4-5 meV per 1e12, no Pauli-blocking shift or broadening. At n_cal = 1.1e12: total AP weight 0.36-0.41 (IX↓) and 0.13-0.17 (IX↑); at 4.7e12: 0.55-0.59 and 0.32-0.38. Fig. 4b, c give about 0.60 and 0.35, then 0.81 and 0.77. The ordering agrees; the magnitudes and the near-convergence at high density do not. If both valleys scatter in each channel (a doubled), the values are 0.46-0.50 and 0.22-0.27 at 1.1e12, 0.62-0.65 and 0.42-0.47 at 4.7e12: closer, still below the figure. The check is crude and does not show the paper's numbers are wrong.

**Claims affected.** E-01, E-02, E-06.

**What would close it.** Equations, parameters and code; overlay of peak energies.

## Topic 5: Samples, replication and availability

**What the paper does.** One main device; a second for hole doping (supplement). Data statement without a location.

**What standard practice requires.** Number of devices stated; data deposited.

**Assessment.** Gap: the electron-side results rest on one shown device; no repository.

**Claims affected.** B-04, F-03, F-04.

**What would close it.** Second-device electron-side data; repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Same samples and values | complies | Topic 5 |
| P-2 | Numbers recompute | complies | A-04, E-04 |
| P-3 | Figures show what text says | departs | B-03, B-04, D-02 |
| P-4 | Separate panels, separate data | complies | Figs. 1-3 compared; no repeats seen |
| P-5 | Control without the effect | complies | C-01, D-01 (neutral maps) |
| P-6 | Alternatives tested | departs | D-04, E-06 |
| P-7 | Evidence proportional | departs | D-04 |
| P-8 | Processing described | departs | Topic 1 |
| P-9 | Unprocessed spectra | departs | Topic 1 |
| P-10 | Robust to processing | not enough detail to tell | D-02 |
| P-11 | Device number | departs | Topic 5 |
| P-12 | Uncertainties and scatter | departs | C-05 |
| P-13 | Uncertainty and calibration | departs | Topic 3, E-03 |
| P-14 | Data and code | departs | F-04 |
| P-15 | Hybridisation normalisation | departs | Topic 2 |
| P-16 | Density calibration inputs | departs | Topic 3 |
| P-17 | Binding-energy definition | departs | E-03 |
| P-18 | Energies compared with model | departs | E-01 |
| P-19 | Fitted parameters declared | complies | E-02 (scale factor is declared) |

## Effect on verdicts

No verdict changed.
