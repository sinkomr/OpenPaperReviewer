# Methods deep-dive

## Topic 1: Samples and characterization

**What the paper does.** Three floating-zone crystals of graded quality; synchrotron XRD, 91Zr NQR, magnetization and specific heat (pp.31-37; ED Figs. 1, 2; ED Tables 1-3). Dielectric data come from the Tθ ∼ −0.4 K grade.

**What standard practice requires.** The same, identified, crystals for measurements that are compared quantitatively.

**Assessment.** Sound for grading the crystals: several probes agree on the ordering #1 > #2 > #3 in anomaly sharpness, and XRD bounds mixing at the percent level. Gap: which crystal piece and how many pieces each probe used is not stated, and the specific heat of #1 is joined from two data sources.

**Claims affected.** A-01 to A-04, B-09, B-10, D-01.

**What would close it.** A table of crystal pieces per figure.

## Topic 2: Magnetization and dilatometry

**What the paper does.** Faraday magnetometry and capacitive dilatometry at 30 mK and above (pp.32-33).

**What standard practice requires.** Calibration and cell background, demagnetization, sweep-rate tests near first-order lines; and a stated account of uncertainties [C-016].

**Assessment.** Sound for the existence and anisotropy of the anomaly: the directional controls (Fig. 2b, ED Fig. 3) and the high-field temperature scans (ED Fig. 7) are good practice. Gap: no sweep or ramp rates, so hysteresis cannot be separated from slow relaxation.

**Claims affected.** B-05, B-06, B-07.

**What would close it.** Hysteresis width against sweep rate at 30 and 50 mK.

## Topic 3: Ultrasound

**What the paper does.** Pulse-echo, (c11−c12)/2, 110 MHz, one frequency (number of crystals not stated); temperature curves offset using a field sweep (pp.34-35).

**What standard practice requires.** A frequency series before a shift is called frequency dependence; independent check of field and thermometry against other probes.

**Assessment.** Sound for the softening, which is large compared with the resolution. Gap: the minimum lies about 0.6 T above the magnetization and striction anomalies and the cause is asserted, not tested. Comparisons with other compounds use different modes.

**Claims affected.** B-09, B-10, C-01, C-05, C-11.

**What would close it.** Several frequencies and a same-crystal magnetization measurement.

## Topic 4: Dielectric measurement

**What the paper does.** 70 Hz capacitance on a lower-quality crystal; bi-Gaussian fits (p.35).

**What standard practice requires.** Cable and stray capacitance treatment, frequency dependence of loss peaks.

**Assessment.** Gap: the loss peak moves strongly with temperature and no frequency series is shown although a range to 20 kHz is mentioned.

**Claims affected.** D-01 to D-04.

**What would close it.** Peak field against frequency.

## Topic 5: Specific heat and nuclear Schottky analysis

**What the paper does.** Subtracts lattice and crystal-field terms, fits f × CSch with a hyperfine splitting; then discusses a T1/τ correction (pp.35-45).

**What standard practice requires.** Data through the Schottky maximum, parameter covariance, and an independent static moment before a reduced splitting is assigned to fluctuations [C-008].

**Assessment.** Partly sound: the fit of amplitude and splitting is a sensible way to count participating sites, and my six-level recomputation gives a maximum of 7.06 J/K mole and, with a hyperfine constant of 0.052 K, peaks near 136 mK (2.5 µB) and 71 mK (1.3 µB), close to the quoted 140 and about 80 mK. That constant agrees with the printed "Ahf = 0.078 T" (p.42), since 0.078 T × µB/kB = 0.078 × 0.6717 K = 0.052 K. Gap: sample 1 data stop above the maximum, and the T1/τ argument applies an amplitude factor to a moment ratio.

**Claims affected.** A-04, C-09, C-10.

**What would close it.** Data to 40 mK and a µSR or neutron static moment.

## Topic 6: Analysis of the transition and derived quantities

**What the paper does.** Lorentzian fits of λ(B), a linear fit of 1/λpeak, Jeff and moment from Bc (Fig. 3b; pp.37, 44).

**What standard practice requires.** Stated fit windows and exponent choice, and a description of how values and uncertainties were obtained [C-016].

**Assessment.** Gap: Tc depends on the assumed exponent (34 to 70 mK over exponents 1 to 1.5 in my refits); the Jeff and µeff expressions are numerically inconsistent. The caption gives error bars as a peak width at 90 percent while Methods speaks of 1σ Lorentzian fits.

**Claims affected.** B-06, B-11, B-12.

**What would close it.** Free-exponent fit with more points; corrected formulae.

## Topic 7: Evidence for low-temperature dynamics

**What the paper does.** Infers dynamics from the absence of order and the size of the softening (pp.9, 12).

**What standard practice requires.** A time-domain probe (ac susceptibility, µSR, inelastic neutrons) and tests against disorder and freezing.

**Assessment.** Gap, and the main one: none of these probes is applied to the new crystals, and freezing reported earlier [C-001, C-002] is not discussed.

**Claims affected.** C-04, C-06, C-12, F-01 to F-05.

**What would close it.** ac susceptibility and µSR on sample 1 below 50 mK; neutron scattering to bound the transverse-field width.

## Topic 8: Theory

**What the paper does.** Symmetry-based Landau-Ginzburg expressions (SI).

**What standard practice requires.** To claim that data are reproduced, computed curves with stated parameters.

**Assessment.** Sound as a symmetry classification of the allowed couplings. Gap: no fit or computed curve.

**Claims affected.** E-01 to E-08.

**What would close it.** Calculated M(B), ∆v/v(B,T) and ∆L(B,T) for one parameter set.

## Topic 9: Availability

**What the paper does.** Source data said to be provided with the paper; other data on request (p.58).

**What standard practice requires.** Deposited data and analysis code [C-007].

**Assessment.** Gap: no source data accompany the arXiv version, and no repository is given.

**Claims affected.** None directly.

**What would close it.** A public deposit of raw sweeps with sweep rates.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Source data available | departs | Topic 9 |
| P-2 | Uncertainties on Bc and Tc | departs | B-06; Topic 6 |
| P-3 | Calibrations described | not enough detail to tell | Topic 2 |
| P-4 | Directional and field controls | complies | B-02, B-08; Topic 2 |
| P-5 | Ordinary alternatives tested | departs | C-04, E-01, F-01; Topic 7 |
| P-6 | Subtractions and fits robust | not enough detail to tell | C-02, B-06; Topics 4-6 |
| P-7 | Tier-3 claims exclude alternatives | departs | F-01 to F-04 |
| P-8 | Independent probes support headlines | departs | B-07, F-02; Topic 7 |
| P-9 | Values consistent across paper | departs | A-03, B-09, B-03 |
| P-10 | Derived numbers recomputable | departs | B-11, C-10 |
| P-11 | Samples per result stated | departs | Topic 1 |
| P-12 | First-order shown at equilibrium | departs | B-05; Topic 2 |
| P-13 | Critical exponent justified | departs | B-06 |
| P-14 | Dynamical probe for dynamics | departs | C-06; Topic 7 |
| P-15 | Like-for-like acoustic mode | departs | C-05; Topic 3 |
| P-16 | Schottky amplitude and splitting separated | not enough detail to tell | A-04, C-09; Topic 5 |

## Effect on verdicts

No verdict changed.
