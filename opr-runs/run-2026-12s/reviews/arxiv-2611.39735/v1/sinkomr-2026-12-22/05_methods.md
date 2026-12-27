# Phase 5: Methods deep-dive

## Topic 1: Joint IS / IMPS / IMVS acquisition

**What the paper does.** One PAIOS system, 465 nm LED, open circuit, one intensity per device, stated AC amplitudes, LED EL correction (pp. 23-24); Eq. (1) consistency test (Figs 2c, 3d, 4c).

**What standard practice requires.** A stable, linear steady state shared by the spectra, shown by repeats or a Kramers-Kronig consistency test [C-008].

**Assessment.** Sound for Figs 2 and 3: using Eq. (1) as a cross-check is a real strength. Gap: Fig. 4 disagrees at low frequency, and no repeats, sweep order or Voc during measurement are given.

**Claims affected.** B-03, E-05, E-07.

**What would close it.** Repeated sweeps in both directions and the DC Voc logged.

## Topic 2: Equivalent-circuit fitting

**What the paper does.** One global fit per device; parameters with uncertainties (Table S1).

**What standard practice requires.** Stated weighting and software, residuals, and comparison of competing circuits.

**Assessment.** Gap. The fits follow the data well by eye (IMPS high-frequency amplitude about 9-10 % high in Figs 2d, 4d), but none of the above is given.

**Claims affected.** A-04, C-06, F-04, F-05.

**What would close it.** Residual plots, alternative topologies, parameter correlations.

## Topic 3: DC consistency and device state

**What the paper does.** JV of the first two devices at Potsdam under AM1.5G; spectra elsewhere under blue light (pp. 23-24).

**What standard practice requires.** The small-signal DC limit should equal the JV slope for the same state and light (linear response).

**Assessment.** Gap. JV slopes at Voc (about 3, 7, 4 Ω cm²) are below the fitted RS alone (5.5, 17.3, 5.4) and the fitted DC limits (19.5, 56, 10.8). The lower spectroscopy intensity can explain part of the gap (Rrec, perhaps Rtr), not an ohmic RS.

**Claims affected.** D-03, B-03.

**What would close it.** JV under the spectroscopy LED on the same day.

## Topic 4: Comparison across devices

**What the paper does.** Compares Rrec and Rion between devices measured at 14.18, 37.83 and 37.22 mW cm⁻²; one device per type, different areas.

**What standard practice requires.** Matched photocurrent or intensity series; intensity dependence of recombination resistance is a standard analysis [C-007].

**Assessment.** Gap.

**Claims affected.** D-04, E-06, D-05.

**What would close it.** Intensity series on several devices per type.

## Topic 5: Calibration and derived efficiencies

**What the paper does.** aη from the fit; a from UV-vis; ηcol and differential EQE, IQE (Table S1).

**What standard practice requires.** Described photon-flux and absorptance measurements, with uncertainty propagated to derived values [C-009].

**Assessment.** Gap: neither is described.

**Claims affected.** F-01, B-01.

**What would close it.** Calibration description and EQE at the operating point.

## Topic 6: Availability

**What the paper does.** No data or code statement; SI is included.

**What standard practice requires.** Data and analysis available or described [C-010].

**Assessment.** Gap; the spectra would let a reader test other circuits.

**Claims affected.** none.

**What would close it.** Deposit the spectra, JV files and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties and propagation | departs | Topic 5; F-01 |
| P-3 | Calibrations described | departs | Topic 5; B-03 |
| P-4 | Comparison with effect absent | not enough detail to tell | D-04, D-05 |
| P-5 | Alternatives tested by measurement | departs | E-03, C-05 |
| P-6 | Fit procedure described | departs | Topic 2 |
| P-7 | Independent evidence, matched conclusions | departs | E-05, F-05 |
| P-8 | Consistency and recomputation | departs | E-03, F-03; otherwise complies |
| P-9 | Device replication | departs | Topic 4; F-05 |
| P-10 | Stable linear shared steady state | complies | Topic 1 (partly for Fig. 4) |
| P-11 | Circuit uniqueness | departs | Topic 2; A-04 |
| P-12 | Matched photogeneration | departs | Topic 4 |
| P-13 | DC limit against JV slope | departs | Topic 3; D-03 |

## Effect on verdicts

No verdict changed.
