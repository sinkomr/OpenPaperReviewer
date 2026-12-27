# Phase 5: Methods deep-dive

## Topic 1: 4D-STEM geometry, probe and broadening

**What the paper does.** α ≈ 250 µrad probe (~10 nm), four-point precession ±1°, specimen tilted 6-8° from the zone axis "in the horizonal direction relative to the junction" (Sec. 4.5); forward model convolves a probe function K (Fig. SI7, not supplied).

**What standard practice requires.** Off-axis alignment and precession against diffraction contrast are accepted [C-012], [C-011]. The interface should then stay edge-on, or its projection should be part of the kernel.

**Assessment.** Gap. If the tilt inclines the interface, the projected width is t·tanθ = 170 nm × tan(6°..8°) = 18-24 nm (assumes t = t_eff of the 200 nm step; thicker steps give more). That exceeds the probe and is absent from the model.

**Reviewer calculation.** Data: 21 points digitized from Fig. 6c (±3 kV/cm, ±1 nm). Kernel: 3 nm Gaussian convolved with a top-hat of width w. Intrinsic field zero for x < 0, A[f·exp(-x/λ1) + (1-f)·exp(-x/λ2)], least squares.

| w (nm) | rms (kV/cm), σ = 3 nm | rms, σ = 4 nm |
|---|---|---|
| 0 | 27 | 20 |
| 18 | 7.9 | 6.6 |
| 21 | 5.6 | 6.1 |
| 24 | 7.9 | 9.2 |

The conclusion depends strongly on the tilt axis: if the tilt is purely about the interface normal, w ≈ 0 and this explanation does not apply. For w = 18-24 nm it depends weakly on σ; with w = 0 the misfit falls from 27 (σ = 3 nm) to 10 kV/cm (σ = 6 nm), so the measured probe function matters. The w = 21 nm fit needs about 690 kV/cm at the interface before broadening.

**Claims affected.** D-02, E-02, E-04, F-02.

**What would close it.** State the tilt axis; image the interface width in projection; repeat edge-on; include the measured kernel.

## Topic 2: Reference subtraction and non-field contributions

**What the paper does.** Averages CoMx at +1.2, +1.6, +2.0 V and subtracts it (Sec. 2.4a).

**What standard practice requires.** Static mean-inner-potential and diffraction terms need separating [C-011], [C-012]; a far-field region should then read zero.

**Assessment.** Sound for static terms. Gap: bias-dependent residual of -30 to -60 kV/cm deep in LSMO (Fig. 6a, 6d); no vacuum-beside-lamella or far-field bias series. Forward-bias saturation in Fig. 3b and EBIC suppression support the choice of reference; a current divider can account for at most about half of the EBIC drop at +1 V.

**Claims affected.** B-02, E-02.

**What would close it.** CoM against bias in field-free regions; junction voltage at reference biases.

## Topic 3: Thickness, inactive layer and field calibration

**What the paper does.** EELS thickness with the intrinsic-STO mean free path (±10%); t_inactive from EBIC maximum against thickness (30 ± 5 nm); Eq. 9.

**What standard practice requires.** A thickness-series intercept [C-006] with propagated uncertainty.

**Assessment.** Method sound and matched by an independent study [C-006]. Gaps: the step used for 4D-STEM is unstated; no error on E; Fig. 5c and 5d amplitudes differ (intercept 31 ± 10 or 47 ± 10 nm); EELS scale error enters E directly. The bias-slope test (-0.94 ± 0.03 free fit against -1) is a good internal check of the overall scale.

**Claims affected.** D-01, D-03, D-04.

**What would close it.** Uncertainty budget and stated step.

## Topic 4: Electrical characterization

**What the paper does.** Bulk J-V and C-V fits; Cheung-Cheung fit for the lamella with Aeff ≈ 3.2 µm².

**What standard practice requires.** Fitted parameters [C-010] that reproduce the measured curve.

**Assessment.** Rectification is well shown. Gap: Rs = 3.4 MΩ exceeds the differential resistance (~1.4 MΩ) of Fig. 2c, and the fits (Figs. SI4-5) are not supplied.

**Claims affected.** A-03, A-05, A-06, D-03.

**What would close it.** Raw I-V with fit overlay.

## Topic 5: STEM-EBIC processing and interpretation

**What the paper does.** Baseline correction, profile integration, Savitzky-Golay (41 of 373 points), inflection points for W, exponential tail for Leff.

**What standard practice requires.** Ref. 41's edge method [C-009]; dead-layer treatment [C-006].

**Assessment.** Processing is described and W is reported with large errors, which is sound. Gaps: the baseline procedure is not specified; the readout circuit is not discussed at forward bias (its effect is bounded at about a factor of two at +1 V); Leff fit range not given.

**Claims affected.** B-03, C-02, C-04.

**What would close it.** Baseline description and amplifier input impedance.

## Topic 6: Modelling and physical interpretation

**What the paper does.** 5th-order polynomial f(W - x) with linear ramps, shared across 0 to -2 V, probe-convolved (Sec. 4.7).

**What standard practice requires.** To name a mechanism, a model containing it, such as Poisson with εr(E) [C-001], [C-002] or an interfacial layer [C-019].

**Assessment.** Fitting all reverse biases at once is a strength. Gap: no εr(E) or ND(x) model, no parameters or uncertainties. With the ref. 4 constants a uniform-doping εr(E) model predicts peaks (390 kV/cm at 0 V, 920 at -2 V) near the reconstructed ones (290, 885) but only mild curvature, so the long tail needs something more. A W that grows less than sqrt(Vbi - V) is qualitatively expected for field-reduced εr [C-002].

**Claims affected.** E-04, E-05, E-07.

**What would close it.** Physics-based fits with uncertainties.

## Topic 7: Sampling and availability

**What the paper does.** One bulk device, one lamella; no data or code statement; supplementary figures absent.

**What standard practice requires.** Stated repeats and available data.

**Assessment.** Gap. Reproducibility across lamellae is unknown.

**Claims affected.** F-02.

**What would close it.** Supplement, raw 4D-STEM and EBIC data, a second lamella.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 7; E-04 |
| P-3 | Uncertainty on headline quantities | departs | D-01 |
| P-4 | Uncertainty propagation | departs | D-03 |
| P-5 | Calibrations described | not enough detail to tell | Topic 3 |
| P-6 | Field-free control | departs | B-02 |
| P-7 | Alternatives tested | departs | E-02 |
| P-8 | Processing described | complies | Topic 5 (baseline excepted) |
| P-9 | Unprocessed data shown | complies | Fig. 3b |
| P-10 | Robustness to processing | departs | E-04 |
| P-11 | Evidence for exceptional claims | departs | E-02, E-05 |
| P-12 | Independent lines | complies | D-05 (EBIC and 4D-STEM; not for LSMO) |
| P-13 | Conclusions matched | departs | E-07 |
| P-14 | Values against limits | departs | E-02, E-03 |
| P-15 | Same value everywhere | departs | D-07; W0 52/57/55 nm |
| P-16 | Numbers recomputable | departs | A-05, D-04 |
| P-17 | Figures match text | complies | except D-07 |
| P-18 | Separate panels, separate data | complies | Fig. 5a replots Fig. 3b, as stated |
| P-19 | Number of devices | departs | Topic 7 |
| P-20 | Choices disclosed | departs | Topic 3 (step) |
| P-21 | Scatter against noise | not enough detail to tell | Fig. 4f point-to-point scatter is far below its bars, which suggests the bars are systematic |
| P-22 | Projection over tilted interface | departs | Topic 1 |
| P-23 | MIP and diffraction removal | not enough detail to tell | Topic 2 |
| P-24 | Inactive thickness uncertainty | departs | D-04 |
| P-25 | Circuit effect on EBIC | departs | B-03 |
| P-26 | Depletion edges checked | complies | C-04 |
| P-27 | Diode parameters against J-V | departs | A-05 |
| P-28 | Permittivity treated quantitatively | departs | E-07 |

## Effect on verdicts

No verdict changed.
