# Phase 5: Methods deep-dive

## Topic 1: Charge control, readout and device

**What the paper does.** Layered virtual gates (Methods C, SI 1); vertical PSB on D4-D4L with four-state histograms and ramp maps (SI 4).

**What standard practice requires.** A shown parity mapping and a readout quality figure.

**Assessment.** Sound for parity mapping at (1,1). Gap: no SPAM number (stated), and four-state test only at (1,1). One device; no replication statement (P-16).

**Claims affected.** B-04.

**What would close it.** Four-state histograms at (3,1) and (5,1).

## Topic 2: Shuttling and exchange

**What the paper does.** Ramsey and EDSR across each transfer, spectator-spin controls, ramp-time calibrations, decoupled controlled-Z.

**What standard practice requires.** A check that the charge moved, and a null where no coupling is expected.

**Assessment.** Sound, with controls stronger than the claims strictly need (spectator spin, inter-layer null with bound). Gaps: inter-layer transfer fraction and fidelity not quantified; no test of independent exchange tuning.

**Claims affected.** C-05.

**What would close it.** Shuttle fidelity versus ramp time; exchange of both layers along one sweep.

## Topic 3: Randomized benchmarking and operating points

**What the paper does.** 10 sequences × 400 shots at 20 mT, θ = 90.75°, ϕ = -30°, ten to 1024 Cliffords (SI 5.4).

**What standard practice requires.** Matching, stated conditions across sites and a gate count consistent with the compiled gate set [C-003].

**Assessment.** Gap. Three sites' deposited files agree with the description in field, sequence count and shots, as far as the files record them (December RB files hold no magnet reading). The D4L file differs in date, magnet setting, DC gate voltages, drive frequency and pulse, sequence count and shots [C-001]. The stated gate set does not give 1.875; the compiled set gives 2 X pulses per Clifford, so the quoted per-gate fidelities are not overstated by this. Published values were not regenerated with the authors' package; the reviewer read the files and refit the stored fractions (stored-threshold fits differ slightly from published values for D3, D4, D3L, consistent with re-thresholding, which was not reproduced).

**Claims affected.** E-01, E-02, E-03, E-05.

**What would close it.** D4L benchmarking at the stated setting, and the exact compiled gate set.

## Topic 4: g-tensor reconstruction

**What the paper does.** Six-component G fit to four field sweeps per dot; uncertainties from fit covariance; occupancy and neighbour series.

**What standard practice requires.** Stated field calibration, uncertainties that include reproducibility across retunings.

**Assessment.** Sound arithmetic: Table S4 reproduces Fig. 3e. Gap: fit uncertainties of 0.1-0.5° are far smaller than the change of Δϕ between settings at the same occupancy (D4 single hole 90.4, 114.0, 164°; five holes 96.3 and 53.7°). Sweeps are spread across retunings (SI 1.1).

**Claims affected.** D-02, F-05, F-06.

**What would close it.** Repeat tensors at fixed occupancy and several voltage points, quoted as a systematic spread.

## Topic 5: Modelling

**What the paper does.** Four-band Luttinger-Kohn single-particle model, fits for D3/D3L (14 parameters, 9 quantities) and for D4 occupancy (8 parameters, 9 quantities).

**What standard practice requires.** More data than free parameters, or a held-out prediction.

**Assessment.** Gap: the fits show compatibility, not identification; the SI says so. The attribution of the layer difference to confinement is not isolated by any single-variable run.

**Claims affected.** D-04, D-05, D-07, F-02, F-03.

**What would close it.** Single-variable width and gate-distance runs; a held-out dot.

## Topic 6: Data and code availability

**What the paper does.** Zenodo record 10.5281/zenodo.24971196 (data and code) [C-001].

**What standard practice requires.** Public raw data with identifiers.

**Assessment.** Sound: the record exists and the raw files carry instrument snapshots and compiled sequences, which made the checks in Topic 3 possible. The authors' package was not installed or run in this review.

**Claims affected.** none.

**What would close it.** nothing required.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data in repository | complies | Topic 6 |
| P-2 | Analysis repeatable | complies (not run here) | Topic 6 |
| P-3 | Same conditions everywhere | departs | E-02 |
| P-4 | Derived numbers recompute | departs | E-05, D-03 |
| P-5 | Figures match text | departs | D-03 |
| P-6 | Separate panels, separate data | complies for panels inspected | Fig. 2, 3 |
| P-7 | Control comparison | complies | C-01, C-03, F-04 |
| P-8 | Alternatives measured | departs | D-04, F-02 |
| P-9 | Evidence matches tier-3 claims | departs | G-01, F-06 |
| P-10 | Independent evidence lines | complies | B-01, C-01 |
| P-11 | Conclusions match results | departs | F-07, F-06 |
| P-12 | Values beyond limits | complies | E-01 |
| P-13 | Processing described | not enough detail to tell (RB thresholds) | Topic 3 |
| P-14 | Raw data available | complies | Topic 6 |
| P-15 | Robust to processing | not enough detail to tell | Topic 3 |
| P-16 | Device and repeat numbers | departs (one device, not framed as such) | Topic 1 |
| P-17 | Effect sizes with uncertainty | complies | D-01, C-03 |
| P-18 | Selection disclosed | departs for Fig. 3i | E-01 |
| P-19 | Scatter fits measurement | complies | Fig. 3, S9-S13 |
| P-20 | Uncertainty on values | departs (exchange slopes) | C-04 |
| P-21 | Uncertainty carried through | departs | Topic 4 |
| P-22 | Calibration described | complies | SI 1, 6 |
| P-23 | RB gate count consistent | departs | E-05 |
| P-24 | RB shares operating point | departs | E-02 |
| P-25 | Hopping shown where claimed | departs | F-07, F-05 |
| P-26 | Independent tuning shown | departs | C-05 |
| P-27 | Occupancy separated from voltage | departs | F-06 |
| P-28 | Model constrained by data | departs | D-04, D-05, F-03 |

## Effect on verdicts

No verdict changed.
