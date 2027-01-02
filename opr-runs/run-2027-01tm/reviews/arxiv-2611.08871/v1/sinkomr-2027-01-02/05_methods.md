# Phase 5: Methods deep-dive

## Topic 1: Pulsed-field magnetometry and its scale

**What the paper does.** Compensated-coil extraction magnetometry to 60 T, M by integrating dM/dt with an empty-coil subtraction (p. 3).

**What standard practice requires.** A stated route to absolute units and a statement of which field branch is shown (unverified judgement).

**Assessment.** Sound for positions and shapes of transitions. Gap for absolute values: no calibration is described, and Fig. 7c differs from Fig. 1b by about a factor of two.

**Claims affected.** B-14, B-13, C-01.

**What would close it.** State the calibration and correct the scale.

## Topic 2: Locating the critical end point

**What the paper does.** Follows the dM/dH peak height with temperature (Fig. 1e-f) and draws the endpoint on the contour (Fig. 2a).

**What standard practice requires.** A criterion, an uncertainty, hysteresis or ΔM(T) extrapolation, and control of the sample temperature in pulsed fields (unverified judgement).

**Assessment.** Gap. Fields near 45 to 50 T are reached in an almost adiabatic pulse, so magnetocaloric and eddy-current temperature changes matter; neither is discussed. The trend of the peak is sound.

**Claims affected.** B-03, B-04, B-06, B-07, B-10.

**What would close it.** Up and down sweeps, ΔM(T), a bound on the temperature change, and the field endpoint with error bars.

## Topic 3: FIB transport devices

**What the paper does.** Spring-suspended FIB lamella, AC lock-in at about 65 kHz, 500 µA (p. 3-5).

**What standard practice requires.** Device count, contact geometry, field-reversal antisymmetrization of ρxy (unverified judgement).

**Assessment.** Sound in that transition fields agree with the bulk magnetometry. Gap: one device pictured, number not stated; antisymmetrization not mentioned.

**Claims affected.** A-02, D-01, E-01.

**What would close it.** State the device count and Hall processing.

## Topic 4: Hall decomposition

**What the paper does.** ρ^A from an H = 0 intercept (high T) or a step height (low T); σxy from Eq. 9 (Fig. 8).

**What standard practice requires.** Analysis of the anomaly in conductivity, or scaling against ρxx, as in the prior work on this compound [C-003].

**Assessment.** Gap at high field: the ρxy step is called anomalous without showing that the ordinary term is unchanged; σxy is plotted only on a coarse scale. The high-temperature intercept is conventional and sound.

**Claims affected.** E-05, E-06, E-07, E-09.

**What would close it.** Ordinary and anomalous terms separated on both sides of the transition, with uncertainties.

## Topic 5: Quantum-oscillation analysis

**What the paper does.** Polynomial background, FFT in two windows, fan fit, LK mass (p. 7-9).

**What standard practice requires.** Stated background order and windows; consistent figure and text; justified index convention and spin factor [C-008, C-009].

**Assessment.** Sound for the 4 % frequency drop and the masses. Gaps: Fig. 6b does not match the quoted frequencies, Onsager areas are wrong by 20 %, intercept errors are too small, and the Berry-phase reading is not determined.

**Claims affected.** F-01 to F-07.

**What would close it.** Republish the spectra and fit covariance; band calculations.

## Topic 6: Power-law fits

**What the paper does.** ρ0 + κT^ξ over constant-field cuts (Fig. 3c); T^-3.5 for dM/dH height (Fig. 1f).

**What standard practice requires.** A stated range, residuals and a test of range dependence (unverified judgement).

**Assessment.** Gap: neither fit states a range or uncertainty; one cannot test low-temperature behaviour, the other holds over a narrow interval.

**Claims affected.** B-07, D-06, D-07, D-08.

**What would close it.** Local-exponent maps and stated ranges.

## Topic 7: Samples, uncertainty and availability

**What the paper does.** Flux-grown crystals, identified by EDS and PXRD (no data shown). No data or code availability statement.

**What standard practice requires.** Sample count, uncertainties on headline values, and access to data.

**Assessment.** Gap: endpoint, MR and ρ^A carry no uncertainties; no availability statement; residual resistivity ratio not quoted (about 50 from Fig. 3c).

**Claims affected.** A-03, B-04, D-01, E-05.

**What would close it.** Uncertainties, a sample list and deposited raw traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 7 |
| P-2 | Uncertainties on headline values | departs | B-04, D-01, F-04 |
| P-3 | Calibration of M, ρ, T | departs | Topic 1, B-14 |
| P-4 | Controls and alternatives | departs | E-05, D-06 |
| P-5 | Processing described and robust | not enough detail to tell | Topics 5, 6 |
| P-6 | Evidence for tier-3 claims | departs | C-03, D-06, F-06 |
| P-7 | Internal consistency of values | departs | B-05, B-14, D-03, D-04, F-01 |
| P-8 | Derived numbers follow | departs | F-02, F-04, F-07, D-04 |
| P-9 | Sample and device count | departs | Topics 3, 7 |
| P-10 | Boundary criterion and hysteresis | departs | B-03, B-04 |
| P-11 | Sample temperature in pulse | departs | Topic 2 |
| P-12 | Hall anomaly in conductivity | partly | E-05, E-07 |
| P-13 | Berry-phase conventions justified | departs | F-06 |
| P-14 | Fermi-liquid fit window | departs | D-06 |

## Effect on verdicts

No verdict changed.
