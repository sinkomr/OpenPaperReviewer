# Methods deep-dive

## Topic 1: Dephasing thermometry and the photon-number conversion

**What the paper does.** Γφ = 1/T2 - 1/(2 T1), converted by Eq. (1) with κ = 0.11 MHz and χ = 0.240 MHz (pp. 4, 8-9).

**What standard practice requires.** Angular rates in the formula, and the linear form only for n ≪ 1 [C-002]; otherwise the full thermal expression [C-003], [C-007].

**Assessment.** Gap. My recomputation: (κ² + χ²)/(κχ²) = 11.0 with the printed numbers, which reproduces the paper's floor (1.7e-2 from 1.6e-3) and the Tφ axis of Fig. 3b. With κ = 2π × 0.11 MHz and χ = 2π × 0.240 MHz the linear photon number is 2π smaller. The ratio of the full rate to the linear rate is 0.96 at n = 0.1, 0.74 at n = 1, 0.34 at n = 10 and 0.21 at n = 30. The extraction of Γφ itself is the usual one.

**Claims affected.** C-04, C-05, C-06, C-09, D-03.

**What would close it.** Plot Γφ directly and convert with the full expression and angular rates; calibrate photon number independently from the AC Stark shift [C-007].

## Topic 2: Noise injection

**What the paper does.** 50 MHz noise mixed to the resonator band, gated during free evolution, injected between switch and circulators; linearity checked at room temperature (Fig. 8).

**What standard practice requires.** Broadband noise relative to the resonator, a linear source, and a calibration of photons at the device [C-007].

**Assessment.** Sound in design: the same source serves both modes, gating keeps readout usable, and source linearity is shown. Gap: no device-level photon calibration, and the static dephasing rates rise linearly to values where thermal noise should not. Comparing input powers that give equal Γφ needs neither the calibration nor Eq. (1), and gives 35 to 41 dB.

**Claims affected.** C-06, D-01, D-03, D-04.

**What would close it.** A Stark-shift calibration; an equal-rate analysis in the linear region.

## Topic 3: Switch characterization

**What the paper does.** VNA on/off ratio (0 dBm source, 1 kHz bandwidth), flux map, one time-domain trace (Fig. 1).

**What standard practice requires.** Drive level at the device against the compression point [C-001]; insertion loss and switching time [C-004].

**Assessment.** Sound: the ratio is measured in the assembled chain over 3 to 8 GHz. Gaps: the level at the device is not stated (with 70 dB of input attenuation a 0 dBm source would give about -70 dBm before cable loss, above the -98 dBm compression point reported for this switch type; whether this applies here is my hypothesis, not a measurement); no insertion loss; the time trace cannot resolve 5 ns. The isolating switch also presents a reflecting boundary to the feedline, and the resonator linewidth is not reported for both modes (a hypothesis for part of the D-05 gap).

**Claims affected.** A-05, A-07, A-08, D-05, E-01.

**What would close it.** Power-dependence of the ratio, insertion loss against a through line, and a continuous-probe step response.

## Topic 4: Coherence fitting, delay ranges and echo/Ramsey choice

**What the paper does.** Delay range at least 1.5 times the decay time and never below 10 µs; Ramsey replaces echo at short times; a Monte Carlo estimate of bias is reported (p. 9).

**What standard practice requires.** Sampling that resolves the fitted decay, shown raw data at the extremes, and any simulated bias shown.

**Assessment.** Gap. The largest static rates correspond to Tφ of about 0.08 µs, far below the 10 µs minimum range; the number of delay points is not stated and no trace in this regime is shown. Ramsey and echo differ by up to about 2 (Fig. 9) and Fig. 3b steps where the method changes. The 25% bias is called over- and underestimation and the simulation is not shown.

**Claims affected.** C-06, C-07, D-03, D-06.

**What would close it.** Raw traces with time axes at several static powers, and the simulation.

## Topic 5: Readout and excited-state population

**What the paper does.** Gaussian-overlap fidelity, single-shot populations and e-f Rabi thermometry, static against pulsed (pp. 3, 6-7).

**What standard practice requires.** Uncertainties and repeats for equivalence statements.

**Assessment.** Sound for population: two methods, static mode as reference, uncertainties given. Gap for fidelity: single values, no uncertainty, a fivefold difference in error, and an unexplained difference in Rabi contrast (Fig. 5).

**Claims affected.** B-01, B-02, B-03.

**What would close it.** Interleaved repeated runs with assignment fidelity.

## Topic 6: Scope, statistics and availability

**What the paper does.** One transmon, one switch, one noise frequency; data on request.

**What standard practice requires.** Stated numbers of repeats; deposited data.

**Assessment.** The single-device scope is visible and fits a demonstration. Numbers of repeats behind coherence values are not stated; data are on request only and no code is mentioned.

**Claims affected.** B-07, E-01.

**What would close it.** A data and code deposit with repetition counts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data retrievable | departs | Topic 6 |
| P-2 | analysis repeatable | departs | Topics 1, 4 |
| P-3 | uncertainties and origin | departs | claims B-02, B-07, D-03 |
| P-4 | calibrations | departs | Topics 2, 3 |
| P-5 | controls | complies | claims B-08, D-04 |
| P-6 | alternatives tested | departs | claims A-08, C-06 |
| P-7 | processing robustness | departs | Topic 4 |
| P-8 | evidence in proportion | departs | claims E-01, E-02 |
| P-9 | established limits | departs | Topic 1 |
| P-10 | numbers consistent | departs | claims C-09, D-02, D-05 |
| P-11 | separate data | complies | claims C-03, D-01 |
| P-12 | replication counts | not enough detail to tell | Topic 6 |
| P-13 | scatter against errors | complies | claim C-10 |
| P-14 | photon conversion | departs | Topic 1 |
| P-15 | noise calibration | departs | Topic 2 |
| P-16 | drive level stated | departs | Topic 3 |
| P-17 | insertion loss, speed | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
