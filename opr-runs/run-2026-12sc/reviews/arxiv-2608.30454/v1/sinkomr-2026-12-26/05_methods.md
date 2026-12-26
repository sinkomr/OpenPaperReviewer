# Methods

## Topic 1: Cryogenic transmission spectroscopy

**What the paper does.** VNA S21 at about 1.6 K, attenuators at the cryostat, stated input power of -22.5 dBm, field from a vector magnet (pp. 2-4).

**What standard practice requires.** Stated power, temperature and a bare-resonator reference, as in [C-002].

**Assessment.** Sound. The bare resonator and the loaded ones are all shown. Field-sweep direction and magnetic history are not stated, and the resonance moves irregularly below about 15 mT in the two-stripe maps; no power dependence is reported.

**Claims affected.** B-12, C-02.

**What would close it.** Sweep protocol, and one map repeated with the opposite sweep direction.

## Topic 2: Extraction of g, linewidths and cooperativity

**What the paper does.** Fits the zero-field resonator lines; quotes g without a procedure; takes the magnon width from an unshown control sample (p. 2).

**What standard practice requires.** A fit of the hybrid spectra to an input-output model, with the magnon width measured under the same conditions [C-002].

**Assessment.** Gap.

**Reviewer's refit (calculation, on the deposited data [C-001]).** Model, per map, over 14-46 mT (checked with a second window): |S21| in dB = bg(f) + 20 log10 |1 + Z / D|, with D = kappa/2 - i (f - fr(B)) + sum over stripes of g_i^2 / (gamma/2 - i (f - fm_i(B))). Z is complex, fr(B) quadratic in B, fm(B) = fr0 sqrt[(B+b)(B+b+M) / ((B0+b)(B0+b+M))] with M = 1000 mT, and bg(f) the field-median of the residual at each frequency. All widths are full widths in GHz. The fit used a soft-L1 loss; residual rms 0.14-0.30 dB (one stripe), 0.3-0.7 dB (two stripes).

What the maps fix well is g^2/S and gamma/S, where S = dfm/dB at resonance. Phi = 0: g^2/S = 168 to 172 MHz mT, gamma/S = 3.1 to 3.4 mT. S itself is weakly fixed (83 to 127 over two windows). A Kittel mode at 5.5 GHz with Ms = 800 kA/m and 28-29.5 GHz/T has S = 77 to 85 MHz/mT (minimum 72 to 80). Using instead the fitted resonance field (21 mT) with the 5.9 mT anisotropy estimate gives about 105, which implies a larger Ms. The review takes S = 75 to 105, and 70 as a floor.

| S (MHz/mT) | g/2pi (MHz) | gamma/2pi FWHM (MHz) | g / (gamma/2) | C at kappa = 5.36 MHz |
|---|---|---|---|---|
| 60 | 100 | 188 | 1.07 | 40 |
| 75 | 112 | 235 | 0.96 | 40 |
| 85 | 120 | 266 | 0.90 | 40 |
| 105 | 133 | 329 | 0.81 | 40 |
| 127 | 146 | 398 | 0.73 | 40 |

Formulas: g = sqrt(168 S), gamma = 3.13 S, C = 4 g^2 / (kappa gamma) = 4 x 53.7 / kappa. C scales as 1/kappa; the field-map fits give kappa = 4.0 to 4.4 MHz at phi = 0 (C = 49 to 54) and 2.2 to 5.6 MHz over all maps.

Test of the procedure: synthetic maps built from the model with noise at the level of the real residual returned (140, 150) MHz as (140.0, 150) and (120, 280) as (117.5, 265); this tests noise and the optimiser, not the choice of model. Fixing gamma = 150 MHz on the real phi = 0 map forced S to 54 and raised the rms from 0.139 to 0.167 dB.

Limits: one magnon mode per stripe; magnitude data only, so Z and the background are not unique; no error bars are quoted because window and model choice dominate the formal ones. Two other cross-checks (tracking the resonator edge, and free per-field resonator fits) were unstable and neither confirm nor refute these numbers.

**Claims affected.** B-02, B-03, B-04, B-05, B-11, C-03.

**What would close it.** An independent cryogenic FMR measurement of the same stripe geometry (fixes S and gamma), and a phase-resolved, background-calibrated fit.

## Topic 3: Angle control and calibration

**What the paper does.** Rotates an in-plane vector field and labels maps by the nominal angle to the stripes.

**What standard practice requires.** An angle reference, for instance the measured symmetry axis of the anisotropy.

**Assessment.** Gap. The fitted resonance fields are not symmetric in the sign of the angle (22.2 vs 23.6 mT at -25/+25; 28.2 vs 32.2 mT at -60/+60). An offset near 8 degrees reduces but does not remove the residuals.

**Claims affected.** B-10, B-12.

**What would close it.** A fine angular scan.

## Topic 4: Micromagnetic simulation

**What the paper does.** mumax3, 14 um x 100 um x 30 nm, Ms 800 kA/m, 30 mT (Fig. 1; scripts in [C-001]).

**What standard practice requires.** Geometry matching the device and cells small compared with relevant length scales.

**Assessment.** Sound for the qualitative trend used. The width differs from the device and the in-plane cells are about 0.1 um.

**Claims affected.** A-04 to A-07.

**What would close it.** Not needed for any conclusion.

## Topic 5: Data availability and consistency of quoted numbers

**What the paper does.** Deposits raw maps, fit notebooks and simulation files (p. 5) [C-001].

**What standard practice requires.** Data for the main results, and numbers that agree between text and figure.

**Assessment.** Sound for availability, which made this refit possible. Gap for consistency: the 2g arrows and the quoted g differ (figures/arrows_vs_text.png); no data for the control sample or for |phi1| = 50 and 55 degrees were found.

**Claims affected.** B-03, B-11, C-03, C-07.

**What would close it.** Add the control-sample data and the extraction code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | complies | Topic 5 |
| P-2 | Uncertainties stated | departs | B-02, B-10 |
| P-3 | Uncertainty propagation | departs | B-04 |
| P-4 | Control without the effect | complies | D-01; 90 degrees B-09 |
| P-5 | Alternatives tested | departs | B-12 |
| P-6 | Processing described | departs | Topic 2 |
| P-7 | Robust to processing choices | not enough detail to tell | Topic 2 |
| P-8 | Conclusions match results | departs | B-05 |
| P-9 | Same values, recompute | departs | B-07, B-11, C-03 |
| P-10 | Figures show what text says | departs | B-11, C-07 |
| P-11 | Separate panels, separate data | complies | deposited files are all distinct |
| P-12 | Device numbers and selection | departs | C-07 |
| P-13 | Linewidth under same conditions | departs | B-03 |
| P-14 | Criterion with half widths | departs | B-05 |
| P-15 | Fitted g and widths | departs | Topic 2 |
| P-16 | sqrt(N) enhancement | departs | C-04 (reviewer tested it) |
| P-17 | Angle factor and anisotropy | not enough detail to tell | B-07 |

## Effect on verdicts

No verdict changed.
