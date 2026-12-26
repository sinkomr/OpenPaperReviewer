# Phase 5: Methods

## Topic 1: Surface preparation and composition

**What the paper does.** Polishing and UHV annealing (Sec. II); LEED and STM; composition taken from Ref. [35].

**What standard practice requires.** A composition-sensitive check on the surface measured.

**Assessment.** Structure: sound. Composition: gap; the cited photoemission studied other conditions [C-002].

**Claims affected.** A-02, A-03, A-09, D-07.

**What would close it.** PES or XPS on the 1200 °C surface.

## Topic 2: Energy resolution and acquisition conditions

**What the paper does.** Lock-in at 5 K (1 mV) and 80 K (20 mV).

**What standard practice requires.** Features and fitted separations compared with thermal and modulation broadening.

**Derivation.** (dI/dV)_measured = DOS * (-df/dE) * h_mod (convolutions). -df/dE = 1/(4 k_B T cosh²(E/2k_B T)) has FWHM 3.53 k_B T: with k_B = 0.0862 meV/K this is 1.52 meV at 5 K and 24.3 meV at 80 K. h_mod for amplitude V_m is a semicircle of half-width V_m (peak), FWHM √3 V_m: 1.7 mV for 1 mV, 35 mV for 20 mV. At 5 K the quadrature sum is √(1.52² + 1.73²) = 2.3 mV (2.9 mV if 1 mV is rms). For the 80 K test, a kink |V-V0| J/2 (V0 = -3 mV) was convolved numerically and straight lines were fitted on each side of V0, to the model and to the curve's vector coordinates. Observed slope differences are 0.136, 0.147, 0.155 and 0.175/mV for windows of 4, 8, 12 and 17 mV. Per unit J the model gives 0.143, 0.278, 0.397 and 0.521 (thermal) or 0.099, 0.196, 0.289 and 0.397 (thermal and 20 mV), so J would need to be 0.95 to 0.34 (thermal) or 1.37 to 0.44 (both); the curve's slope changes by about 0.24/mV (-0.079 over -20..-10 to +0.159 over 10..25). The excess therefore depends on the window and on assuming one kink.

Shape-free test: the curve was fitted by non-negative least squares to K*D with D >= 0 on a 1 mV grid over ±140 mV. Point-to-point noise, from second differences, is about 0.011. With the plotted zero as the true zero the largest misfit within 8 mV of -1 mV is 0.18 (thermal) and 0.20 (both), against at most 0.08 elsewhere (thermal). With an assumed baseline of 20 units added, it is 0.07 and 0.08, against 0.06 to 0.07 elsewhere. The baseline is not stated; in Fig. 4(b) the 80 K spectrum is only about 1.2 to 1.3 times higher at ±40 mV than at zero, which would need such a baseline under the black curve of Fig. 4(a).

**Assessment.** Gap: the 80 K curve's offset and conditions are not stated, so its sharp minimum cannot be checked against them; the two-Gaussian separation is below the 5 K resolution.

**Claims affected.** B-04, D-01, D-02, C-04.

**What would close it.** Conditions per curve; a calibration spectrum on a metal.

## Topic 3: Fitting and decomposition

**What the paper does.** Fano plus two common-position Gaussians (Fig. 6).

**What standard practice requires.** Stated model, range, parameters, uncertainties, residuals and a comparison with alternatives [C-006].

**Assessment.** Gap. Positive: the raw data are shown as points with the fits, and Appendix C shows them unfitted.

**Claims affected.** C-01, C-03, C-04, C-05, D-05.

**What would close it.** Parameter table, residuals, free-position fit.

## Topic 4: Tip-distance series

**What the paper does.** It from 30 down to 10 nA at one site, bracketed by a 15 nA repeat, maps and topographs (App. C).

**What standard practice requires.** Repeat on more than one tip and site; z recorded; tip-induced effects considered [C-007].

**Assessment.** Sound for repeatability within one session. Gap for generality and interpretation. The apparent raw features move with It (digitised values in 00_extraction.md), which is not discussed.

**Claims affected.** C-03, D-04, B-06.

**What would close it.** Series on other sites and tips with z(I).

## Topic 5: Replication, calibration and availability

**What the paper does.** No counts of spectra, sites, tips or preparations; no uncertainties; no data statement.

**What standard practice requires.** Counts and uncertainties.

**Assessment.** Gap. Scale bar of Fig. 8(d) and momentum unit of Fig. 5 are wrong.

**Claims affected.** B-01, B-03, B-07, D-05.

**What would close it.** Counts, corrected labels, deposited spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Uncertainties and calibration | departs | Topic 5; C-05 |
| P-3 | Control comparison | departs | D-01, D-03 |
| P-4 | Alternatives measured | departs | D-03, D-04 |
| P-5 | Fit steps described | departs | Topic 3 |
| P-6 | Robustness to fit model | departs | C-04 |
| P-7 | Conclusions match results | departs | D-04, D-05 |
| P-8 | Independent evidence | not enough detail to tell | D-03 |
| P-9 | Consistent values | departs | A-02, A-05, A-07 |
| P-10 | Units and scale bars | departs | B-01, B-07 |
| P-11 | Numbers of measurements | departs | Topic 5 |
| P-12 | Broadening versus features | departs | Topic 2 |
| P-13 | Tip-distance effects separated | departs | Topic 4; D-04 |
| P-14 | Fano parameters reported | departs | C-05, D-02 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 later changed B-04, C-04, D-02 and D-04 (07_verification.md).
