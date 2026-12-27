# Phase 5: Methods

## Topic 1: Transflection band-area measurement
**What the paper does.** Two-point baseline, positive area over fixed ranges (Sec. 3.3); relative signals only.
**What standard practice requires.** Transflection absorbance is not linear in loading [C-001, C-008]; linearity over the covered range should be checked or bounded.
**Assessment.** Gap. The simple integration is transparent and the relative-only limit is stated, but no loading or thickness series tests whether area is proportional to uptake. Spot size, particle size and layer thickness are not measured. One alternative integration range is not tried.
**Claims affected.** C-01, C-05, C-08, A-08.
**What would close it.** Loading series; repeat at several spots; show area against TG x directly.

## Topic 2: TG reference on microgram deposits
**What the paper does.** Deposits on the same substrates, Al2O3 counter-pan, internal Δm from dehydration with linear baselines (Secs. 2.3, 3.1).
**What standard practice requires.** Blank correction and an uncertainty when signals are a few µg.
**Assessment.** Sound design choice (Fig. S2 motivates matched geometry). Gap: La's whole signal is about 3 µg, baselines in Fig. 2 slope by about 1 µg/min during ramps, no blank or uncertainty for hydration curves. Long-time flatness in Fig. S4 limits slow drift; it does not bound a switching step.
**Claims affected.** A-07, C-01, C-08.
**What would close it.** Blank-substrate switching run; replicates.

## Topic 3: Comparison metric and replication
**What the paper does.** Visual comparison after matching two points per curve (Fig. 4, Fig. S4).
**What standard practice requires.** A stated metric, independent repeats.
**Assessment.** Gap. One run per condition appears to be shown; no count is given. The time-to-fraction values in this review (C-01, C-08) show agreement in two cases and differences of up to about fourfold in two.
**Claims affected.** C-01, C-02, C-08, C-09.
**What would close it.** Three or more runs; t50, t90 or fitted rate constants with spread.

## Topic 4: Gas delivery and humidity
**What the paper does.** Outlet SHT85 readings, treated as operational indicators (Sec. 2.2).
**What standard practice requires.** Calibrated humidity at or near the sample, or a stated offset.
**Assessment.** Partly sound: logging both instruments is good. Gaps: 40% CaSO4 mismatch; 800/20 reads 0.0010, 0.0014 and 0.0018 atm in different figures. Nominal ideal-mixing values (saturation 0.0121 atm at 10 °C) are 0.0003 (800/20), 0.0015 (700/100), 0.0023 atm (650/150), well below the readings, which the paper acknowledges.
**Claims affected.** C-07, D-03, D-04.
**What would close it.** Sensor calibration and a sensor at the sample position.

## Topic 5: Background and controls
**What the paper does.** Blank-substrate humidity series (Fig. S5).
**Assessment.** Sound. It bounds the gas-phase contribution well below the sample changes. A dry-hold control for FTIR signal drift is missing, although the paper itself raises drift (Fig. S6 caption).
**Claims affected.** B-06, C-09.

## Topic 6: Availability
**What the paper does.** No data or code statement.
**Assessment.** Gap. Time series behind Figs. 4–5 are not deposited; the plateau algorithm is described well (Fig. S4).
**Claims affected.** B-05.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 6 |
| P-2 | analysis repeatable | complies | Topic 3; Fig. S4 |
| P-3 | consistent conditions | departs | C-07, A-06 |
| P-4 | numbers recompute | complies | A-07 |
| P-5 | figures match text | departs | A-02, A-04, C-09 |
| P-6 | separate data distinct | complies | Fig. S6a repeats Fig. 4a without saying |
| P-7 | blank control | complies | Topic 5 |
| P-8 | expectation bias | departs | no statement |
| P-9 | alternatives tested | departs | D-03, D-04 |
| P-10 | independent methods | complies | Topic 3 |
| P-11 | conclusions proportional | departs | C-02, C-08, E-04 |
| P-12 | values within limits | not enough detail to tell | A-07 |
| P-13 | processing described | not enough detail to tell | TG smoothing for plots unstated |
| P-14 | raw data shown | complies | Figs. 2, 3 |
| P-15 | robust to processing | departs | Topic 1 |
| P-16 | sample number | departs | Topic 3 |
| P-17 | effect sizes, uncertainty | departs | Topic 3 |
| P-18 | selection disclosed | departs | 'representative' spectra, no run count |
| P-19 | scatter plausible | complies | Figs. 4, 5 |
| P-20 | uncertainties stated | departs | Topic 2 |
| P-21 | propagation | departs | A-07 |
| P-22 | calibration | departs | Topic 4 |
| P-23 | transflection linearity | departs | Topic 1 |
| P-24 | test beyond rescaling | departs | Topic 3 |
| P-25 | TG drift bounded | not enough detail to tell | Topic 2 |

## Effect on verdicts
No verdict changed.
