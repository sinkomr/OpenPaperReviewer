# Phase 5: Methods

## Topic 1: Pulsed switching and gain
**What the paper does.** Heater pulses from an arbitrary generator, output read through 58 dB of gain, 50 Ω shunt outside the cryostat (p. 3-4; Fig. 2).
**What standard practice requires.** A stated definition of gain, heater-current calibration, cable delays [C-002].
**Assessment.** Sound for showing switching; gap for gain (undefined, evidence in a missing supplement) and timing (delays not given).
**Claims affected.** B-01, B-02, B-03, B-05, B-06.
**What would close it.** Transfer curve against heater amplitude and de-embedded delays.

## Topic 2: Count-rate (VCO) measurement
**What the paper does.** Pulse counter rate against heater current at 14 bias currents (Fig. 3a).
**What standard practice requires.** Voltage traces or spectra to show periodic oscillation [C-001].
**Assessment.** The wide, dense sweep is a strength. Gap: no periodicity, jitter, drift or fit ranges.
**Claims affected.** C-02, C-03, C-04, C-05.
**What would close it.** Traces, spectra, stated fit windows with residuals.

## Topic 3: Spectral weak-signal detection
**What the paper does.** 9993 Hz tone, −60 dB attenuation, 250 s integration, FFT of counts; DC reference (Fig. 3b-c).
**What standard practice requires.** Calibrated amplitude, defined window and normalisation, noise floor read from the spectrum, device-off control [C-004].
**Assessment.** The DC reference and the two amplitudes are good. Gap: noise densities inconsistent with each other and with the spectrum; amplitude nominal; 1.1 µV at the noise level; unexplained side lines; the DC-reference floor is visibly higher than the two driven traces, without comment; the inset time axis (0-5 µs with ≈31 000 counts per bin) cannot be right in those units.
**Claims affected.** D-01, D-02, D-03, D-05.
**What would close it.** Raw count records, FFT parameters, calibration, drive-on/device-off run.

## Topic 4: Mixing measurement
**What the paper does.** Sine on the nanowire, square wave on the heater, scope record and FFT (Fig. 4).
**What standard practice requires.** Stated, preferably incommensurate, drive frequencies; heater-off control [C-001].
**Assessment.** Time-domain gating is clear. Gap: frequency axes of panels b and c disagree by a factor of two; duty cycle differs from the formula's assumption; no control.
**Claims affected.** E-01, E-03, E-04.
**What would close it.** Raw record with settings and a heater-off spectrum.

## Topic 5: Model
**What the paper does.** 0D two-temperature circuit model, one fitted boundary conductance (pp. 4-5).
**What standard practice requires.** Parameters and code supplied.
**Assessment.** Fitting is declared and agreement is claimed only as qualitative. Gap: parameters and code are not available; Fig. 2c uses bias currents unlike the measured ones.
**Claims affected.** B-08, C-06, C-07.
**What would close it.** Supplement with code and parameter table.

## Topic 6: Samples, replication, uncertainty, availability
**What the paper does.** One process flow; data on request (p. 7).
**What standard practice requires.** Device count and dimensions, uncertainties, deposited data.
**Assessment.** Gap: none of device count, dimensions, Tc, Ic, heater resistance or uncertainties on headline numbers is given. The conflicts-of-interest paragraph (p. 7) names a possible financial interest and then states there are no conflicts, which needs reconciling (no claim affected).
**Claims affected.** A-02, C-03, C-04.
**What would close it.** A device table and a data repository.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data in repository | departs | Topic 6 |
| P-2 | code available | departs | Topic 5 |
| P-3 | uncertainties stated | departs | B-05, C-03, C-04, D-02 |
| P-4 | uncertainties propagated | departs | D-01, D-02 |
| P-5 | amplitude calibration | not enough detail to tell | D-01 |
| P-6 | controls for effects | departs | C-02, D-01, E-01 |
| P-7 | alternatives tested | departs | C-02, E-01 |
| P-8 | processing described | departs | D-02, Topic 3 |
| P-9 | robustness to processing | not enough detail to tell | D-03 |
| P-10 | evidence matches conclusions | departs | A-02, D-05 |
| P-11 | established limits | departs | F-01 |
| P-12 | values agree and recompute | departs | D-02, E-04, F-01 |
| P-13 | figures and labels | departs | Topic 3 inset; E-02 |
| P-14 | separate data separate | complies | B-02 |
| P-15 | number of devices | departs | Topic 6 |
| P-16 | selection disclosed | not enough detail to tell | C-03, D-03 |
| P-17 | oscillation shown directly | departs | C-02 |
| P-18 | discriminating mixer frequencies | departs | E-01, E-04 |
| P-19 | sensitivity specification | departs | D-02, D-05 |
| P-20 | cable delays | departs | B-03 |

## Effect on verdicts
No verdict changed.
