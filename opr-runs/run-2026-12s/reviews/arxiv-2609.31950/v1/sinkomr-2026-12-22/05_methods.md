# Phase 5: Methods deep-dive

## Topic 1: CW-ODMR readout and field sweeps

**What the paper does.** CW-ODMR maps of single drop-cast 140 nm NDs while H is swept from each saturation (Figs. 2, 3; p. 11).

**What standard practice requires.** Both sweep directions, an off-sample reference, stated field step and dwell time, repeats.

**Assessment.** Sound for detecting steps: both directions are shown and an off-strip ND serves as reference. Gap: field step, dwell time and number of repeats are not stated.

**Claims affected.** B-01, B-05.

**What would close it.** Acquisition settings and repeated loops.

## Topic 2: Constrained fit and uncertainties

**What the paper does.** Hamiltonian plus Lorentzian lineshape, five free parameters (pp. 4-6); details in the SI.

**What standard practice requires.** Data-model overlay, residuals, uncertainties and degeneracy checks; a Hamiltonian-plus-lineshape fit is described in [C-007].

**Assessment.** Gap: none of these is in the main text; no field value carries an uncertainty.

**Claims affected.** A-04, B-04, D-03.

**What would close it.** Show fits with errors for each ND on both sides of Hc.

## Topic 3: Treatment of the null result (ND5)

**What the paper does.** Reads "no discernible" change from color maps (Fig. 3c,d).

**What standard practice requires.** A fitted value or upper bound compared with the prediction.

**Assessment.** Gap. My ridge fit of the rendered maps (each 0.5 mT column: centroid of the lower resonance; fit of a straight line in |H| plus a step) gives steps of -6.8 +/- 1.0 and -4.9 +/- 1.1 MHz at 22.25 mT (about +0.2 mT); at 22.9 mT, -0.5 +/- 1.8 and -2.2 +/- 1.5 MHz. Errors are statistical, the switching field is not known for ND5, and pixel data are not raw data.

**Claims affected.** B-06, B-08, C-03, C-08.

**What would close it.** Fit the raw ND5 spectra with finer steps near Hc.

## Topic 4: Stray-field model and simulation

**What the paper does.** Eq. (2) and OOMMF with Ms = 1.3e6 A/m, z = 70 nm (pp. 7-8, Fig. 4c).

**What standard practice requires.** Correct edge formula [C-001]; Ms t measured or justified [C-001, C-002]; all inputs stated.

**Assessment.** Sign structure sound. Gaps: Eq. (2) numerator; no anisotropy constant or simulated thickness; Ms t unjustified; plotted values about 0.8 of the analytic value for 1 nm; no sensitivity of distance to inputs. Thickness is 1 nm in Fig. 1 caption and 1.2 nm in Methods.

**Claims affected.** C-01, C-05, C-06, C-07.

**What would close it.** Publish the input file, measure Ms t, give an error budget.

## Topic 5: Sensor positions and sample size

**What the paper does.** NDs chosen from a confocal image (Fig. 2a); distances inferred from simulation; one ND per response.

**What standard practice requires.** Independent positions, for example AFM after placement as in [C-003]; several sensors per class.

**Assessment.** Gap. ND1 and ND2 sit on the drawn outline within a pixel.

**Claims affected.** B-08, C-06, C-09, D-01, D-02.

**What would close it.** AFM/SEM of the measured NDs and more sensors.

## Topic 6: Cross-technique consistency and availability

**What the paper does.** MOKE Hc 21.0 +/- 0.4 mT; ND Hc 22.9 +/- 0.3 mT; no data or code statement; SI referred to.

**What standard practice requires.** Discuss disagreements; make data and SI available.

**Assessment.** Gap: the 1.9 mT offset is called agreement. SI not obtained (publisher HTTP 403; no arXiv ancillary files). ND3 calibration of H is sound in order of magnitude.

**Claims affected.** B-02, A-06.

**What would close it.** Same-spot MOKE; data and code deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, SI | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | claims B-04, B-06, C-06; Topic 2 |
| P-3 | Controls | complies | claim A-06; Topic 1 |
| P-4 | Processing shown | not enough detail to tell | Topic 2 |
| P-5 | Evidence proportionate | departs | claims C-08, D-01, D-02 |
| P-6 | Internal consistency | departs | claims B-02, B-03, B-09, C-01 |
| P-7 | Sample size and replicates | departs | claim B-08; Topic 5 |
| P-8 | Fit shown and unique | not enough detail to tell | claim A-04 |
| P-9 | Edge-field formula | departs | claim C-01 |
| P-10 | Magnetization input | departs | claims C-05, C-06 |
| P-11 | Independent positions | departs | claim B-08; Topic 5 |

## Effect on verdicts

No verdict changed.
