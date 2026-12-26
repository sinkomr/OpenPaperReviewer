# Methods deep-dive

## Topic 1: Buffer reflectometry and swap identification

**What the paper does.** VNA reflection versus flux and bias (Fig. 2, S III, S VI).
**Standard practice.** Stated probe power, fit parameters, one flux axis.
**Assessment.** Sound for identifying swap orders through energy matching, with independently calibrated V. Gap: Eq. (S7) with the quoted values does not reproduce Fig. 2b; Fig. S8 flux values conflict with Fig. 2a; probe power not stated.
**Claims affected.** B-01, B-03, B-04, B-05.
**What would close it.** Publish data, fit code and parameters.

## Topic 2: Wigner tomography and photon-number calibration

**What the paper does.** Vacuum-width axis calibration taken three months after the data, times a fitted factor A = 1.131; decay correction over the 420 ns sequence (S V, S VIII B).
**Standard practice.** Calibration at the operating point with known states.
**Assessment.** Disclosed well, including the one-sided systematic and the residual drift. Gap: A is unexplained and degenerate with g2max; the main text quotes g2max without the systematic.
**Claims affected.** C-07, C-08.
**What would close it.** Coherent-state calibration with the flux pulse and bias on.

## Topic 3: Extraction of one-photon loss, dephasing and Kerr

**What the paper does.** Parity fit (S VII B), Wigner fits with κφ and Δa free, Kerr bound from one movie.
**Standard practice.** A model valid in the regime, raw traces, uncertainties.
**Assessment.** Gap: the stated parity formula assumes one-photon loss only (C-05), and κa is then held fixed in the deflate fit. The population tail of Fig. 3c agrees with the quoted κa at that flux, so the size of any error is unknown. Wigner fits separating dephasing from detuning, with model-data panels, are a good practice. The Kerr bound at one flux does not measure a trend.
**Claims affected.** C-05, C-07, D-01, D-07.
**What would close it.** Joint fit of populations and parity including κ2; Kerr movies at higher EJ.

## Topic 4: Voltage bias and noise

**What the paper does.** Emission-peak calibration and linewidth (S III).
**Standard practice.** Compare noise with the competing rate [C-001].
**Assessment.** The in-situ calibration and noise measurement are sound and clearly shown. Gap: the criterion used (σJ ≪ κb) is not the one that bears on coherence.
**Claims affected.** A-05, A-06, E-04.
**What would close it.** Dynamics at two noise levels (pulse tube on and off).

## Topic 5: Parasitic-mode identification and impedance

**What the paper does.** Emission sidebands, spectroscopy fit, idler-loss formula, filter simulations.
**Assessment.** The 227 MHz mode is well identified by two independent observations. Gaps: free amplitudes and an unidentified mode in the Fig. 4c fit; Re Z inferred rather than measured; Eq. (S16) prefactor inconsistent with Eq. (S15).
**Claims affected.** D-01, D-02, D-03, D-04, D-05, D-08.

## Topic 6: Data, code and reporting

**Assessment.** Gap: no data or code availability statement. The supplement is unusually detailed about the two-mode fit, its fixed parameters and its systematics.
**Claims affected.** All fitted quantities.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, benchmarks | departs | Topic 6; E-01 |
| P-2 | Complete uncertainties | departs | C-04, C-07 |
| P-3 | Calibrations described | complies | Topics 2, 4 |
| P-4 | Controls for cancellations | departs | A-01, D-07 |
| P-5 | Valid extraction model | departs | C-05; Topic 3 |
| P-6 | Control point off resonance | departs | C-02 |
| P-7 | Figures match text | departs | C-03, C-08 |
| P-8 | Noise versus competing rate | departs | A-05, A-06 |
| P-9 | Numbers recompute | departs | B-03, B-05, D-02 |
| P-10 | Drive power stated | departs | B-01 |
| P-11 | Fit choices propagated | departs | C-07 |
| P-12 | Mechanisms tested | departs | D-01, D-04 |
| P-13 | Coherence conditions | departs | E-04 |
| P-14 | One flux calibration | departs | B-05 |
| P-15 | Conclusions traceable | departs | E-01, E-09 |
| P-16 | Superlatives supported | departs | E-01, E-06 |

## Effect on verdicts

No verdict changed.
