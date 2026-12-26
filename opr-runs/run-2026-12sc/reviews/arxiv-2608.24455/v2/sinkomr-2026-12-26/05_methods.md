# Phase 5: Methods deep-dive

## Topic 1: NIS thermometer calibration and its use out of equilibrium

**What the paper does.** R_ZB against T_bath, linear interpolation, applied while the cooler is biased (p. 4, Fig. 1b).
**What standard practice requires.** A calibration with stated resolution, and confidence that the reading follows the electron temperature of the island [C-001].
**Assessment.** Gap. A step between 1.30 and 1.40 K (about 28 kΩ/K against 12 and 8.7 kΩ/K) is unresolved by the grid and unexplained; point-to-point slopes are irregular elsewhere; no uncertainty; no test of dependence on lead temperature. Sound: excitation self-heating is 1.1 pW and the curve is monotonic.
**Claims affected.** B-05, C-02, C-03, C-04.
**What would close it.** Repeated, finer calibration; a check with leads and island at different temperatures; an uncertainty band on T_N.

## Topic 2: Cooling measurement

**What the paper does.** Current-biased SINIS sweeps at 29 bath temperatures (Fig. 2a).
**What standard practice requires.** Repeatability, device count, both bias polarities or a null condition.
**Assessment.** Sound for the existence of cooling: smooth dips at every temperature. Gap: one device, no repeats, no uncertainty; 0.6 and 0.7 K curves clip at the calibration floor. At high bias all curves from T_N(0) ≤ 1.3 K flatten near 1.40–1.50 K, at the calibration step, which the paper does not discuss.
**Claims affected.** C-01 to C-04.
**What would close it.** A second sweep or device; calibration below 0.5 K.

## Topic 3: Junction fits

**What the paper does.** Dynes fits to single-junction IVs at 1.5 K, two temperature treatments (S3, Table S1).
**What standard practice requires.** Fit residuals or parameter uncertainties; a check at more than one temperature.
**Assessment.** The fits describe the IVs (my evaluation of Eq. S3 matches Fig. S3). Gap: one temperature, no uncertainties, and the wiring used to measure one junction alone is not described.
**Claims affected.** A-06, D-07.
**What would close it.** IVs and fits at several temperatures.

## Topic 4: Heat-current model and comparison

**What the paper does.** Eq. (S4), equal temperatures, IV parameters; V_Opt compared (Fig. 3).
**What standard practice requires.** Comparison on an observable the model gets right in sign; if cooling is observed and not predicted, the model is not validated [C-001].
**Assessment.** The calculation is correct as described and was reproduced. Gap: it predicts heating at 19 of 29 temperatures where cooling is measured, so agreement in V_Opt at the others does not validate it. Lowering both γ together to obtain cooling moves V_Opt to about 2 mV, but lowering one alone gives cooling near 1.1–1.3 mV, so V_Opt does not single out the fitted values.
**Claims affected.** D-02 to D-07.
**What would close it.** A model reproducing T_N(V), including electron–phonon load and any electrode overheating.

## Topic 5: Data and code availability

**What the paper does.** Data on reasonable request; no code statement.
**What standard practice requires.** Deposited data for headline results (checklist card C-AVAILABILITY).
**Assessment.** Gap, moderate: the figures are vector graphics, so plotted values could be recovered, but raw R_ZB, V and I are not available.
**Claims affected.** None changed.
**What would close it.** A data deposit with the raw thermometer readings.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 5 |
| P-2 | analysis reproducible | not enough detail to tell | Topic 3; V_Opt finding method unstated |
| P-3 | uncertainties on temperatures | departs | B-05, C-02; Topic 1 |
| P-4 | calibration description | departs | B-05 |
| P-5 | internal agreement | departs | A-03, A-04, B-04 |
| P-6 | derived numbers | departs | A-05, C-03 |
| P-7 | null or reverse control | departs | C-01 (optional there) |
| P-8 | instrumental alternatives | departs | C-04, B-05 |
| P-9 | conclusions match results | departs | D-03, D-05, D-06 |
| P-10 | independent evidence | departs | cooling rests on one thermometer |
| P-11 | interpolation and fit choices | departs | B-05; Topic 1 |
| P-12 | devices and repeats | departs | C-01; Topic 2 |
| P-13 | scatter and precision | departs | B-05 |
| P-14 | reading tracks island | not enough detail to tell | B-05, C-04 |
| P-15 | excitation self-heating | complies | B-03 |
| P-16 | cooling size and leakage | departs | D-05 |
| P-17 | overheating and backflow | not enough detail to tell | D-08; Al trap layer described in S1 |
| P-18 | parameters predict independent data | departs | D-03 |

## Effect on verdicts

No verdict changed.
