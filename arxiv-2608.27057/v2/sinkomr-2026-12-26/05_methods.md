# Methods deep-dive

## Topic 1: Resonator thermometry and calibration

**What the paper does.** VNA calibration in 25 mK steps with 15 min waits; fr from the S11 minimum; Lk from Eq. 2 (Figs. 1, 2).

**What standard practice requires.** A calibration curve for every sensor used, with the fit and its range.

**Assessment.** Gap. The calibration for the 0.2 mm device is sound in density and range. Nothing is shown for the other two, the plotted Lk does not match the quoted value, and no fit is shown.

**Claims affected.** A-02, A-03, A-05, C-02.

**What would close it.** Curves, fits and residuals for all three devices.

## Topic 2: Noise and resolution

**What the paper does.** σf from 250 repeats; δT from Eq. 3 with BW about 30 kHz.

**What standard practice requires.** Noise density in K per root hertz, and resolution stated with its bandwidth [C-001].

**Assessment.** The δT values are consistent with σf, dT/df and BW (checked at 100 mK). Gap: the headline reads a density as a temperature resolution; σf(T) structure is unexplained.

**Claims affected.** B-01, B-02, B-03, B-05.

**What would close it.** Units in the text and measured noise at each integration time used.

## Topic 3: Absolute temperature during transients

**What the paper does.** Converts fr(t) to temperature with the equilibrium calibration.

**What standard practice requires.** A stated baseline and base temperature for every trace.

**Assessment.** Gap: about 220 mK difference between Fig. 3 rises and Fig. 4b peaks; TMXC of Fig. 3 missing. A sound element is that the full resonance is reconstructed from a frequency sweep.

**Claims affected.** C-02.

**What would close it.** Baseline temperatures per device and TMXC.

## Topic 4: Exponential fits

**What the paper does.** Single exponential from 26 µs after the pulse, global fit.

**What standard practice requires.** Residuals and a window-sensitivity test; more time constants if needed [C-007].

**Assessment.** Gap. The global, baseline-anchored fit reduces free parameters, but 26 to 61% of the peak rise has decayed before the window.

**Claims affected.** C-03, C-05, C-06, D-05, D-06.

**What would close it.** Two-exponential or thermal-network fits of the whole decay.

## Topic 5: Thermal model and attribution

**What the paper does.** Lumped C/G with power laws (Eqs. 5, 6), argued qualitatively.

**What standard practice requires.** Estimated or fitted conductances; series and parallel elements composed correctly [C-005].

**Assessment.** Gap: series elements are added as parallel; no coefficient is fitted; two T^3 channels cannot trade places; steady-state P/ΔT is not used to measure G.

**Claims affected.** D-01, D-02, D-04, D-08, D-11.

**What would close it.** G(T) from the pulse plateaus and a network fit.

## Topic 6: Time of arrival

**What the paper does.** Linear-plus-exponential onset fit at 40 ns sampling; three distances; loopback and RF-gating control.

**What standard practice requires.** Threshold and power dependence, per-point uncertainties and end-to-end latency calibration [C-002].

**Assessment.** The measurement of a distance-ordered delay is clear and an offset control was made, which is a strength. Gap: onset sits near 3% of maximum, the velocity changes by more than a factor of two with threshold, heater-line latency is not measured, one heater power is shown.

**Claims affected.** E-03, E-05, E-06, E-07.

**What would close it.** Onsets against power and threshold; heater-path latency.

## Topic 7: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for the main results in a repository.

**Assessment.** Gap. The vector figures allow some values to be recovered, but not raw I/Q traces.

**Claims affected.** none in verdict.

**What would close it.** Deposit traces and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 7 |
| P-2 | uncertainties stated with origin | departs | A-05, E-03 |
| P-3 | calibration of each thermometer | departs | A-03, Topic 1 |
| P-4 | null or offset control | not enough detail to tell | E-06, E-07 |
| P-5 | alternatives tested by measurement | departs | D-04, D-09 |
| P-6 | robustness to fit choices | departs | C-03, E-03 |
| P-7 | conclusions match results | departs | B-01, D-04 |
| P-8 | values and equations consistent | departs | A-02, B-03, C-05, D-01, D-02 |
| P-9 | scatter against quoted error | departs | E-03, B-03 |
| P-10 | noise quoted with bandwidth | departs | B-01, B-02 |
| P-11 | single-exponential validity | departs | C-03 |
| P-12 | conductance estimate for bottleneck | departs | D-04, D-08 |
| P-13 | threshold delay separated from flight | departs | E-03, E-07 |

## Effect on verdicts

No verdict changed.
