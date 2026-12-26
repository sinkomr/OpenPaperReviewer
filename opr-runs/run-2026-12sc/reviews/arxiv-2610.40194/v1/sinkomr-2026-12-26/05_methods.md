# Phase 5: Methods deep-dive

## Topic 1: Spectrum reconstruction and fitting

**What the paper does.** Baseline subtraction with outlier rejection, optimal filter with one median template, linear drift correction on the densest region, multi-Gaussian fit with common spacing and common photon-peak width (pp. 5-6).

**What standard practice requires.** Stated thresholds, event counts and fit degrees of freedom [C-008].

**Assessment.** Sound in outline: the comb is visible in the raw histograms of Fig. 5 before any model is applied, and the fit residuals in probability are small. Gap: rejection rules, event numbers, bin widths, ν, and how the absolute photon index is assigned when the zero peak is absent are not given.

**Claims affected.** A-03, A-04, C-02.

**What would close it.** A parameter table per dataset and released code.

## Topic 2: Energy calibration and linearity

**What the paper does.** Each dataset's axis is set from its own common peak spacing; Fig. 6d plots centroids against N × 3.06 eV (pp. 6, 10).

**What standard practice requires.** A pulse-height-to-energy map determined from free centroids on one scale; the quadratic-fit approach of [C-001] is one example.

**Assessment.** Gap. The constraint and the per-dataset calibration remove the information a linearity test needs. The wavelength of the diode was not measured [C-003 notes this limits line energies].

**Claims affected.** D-04, D-05, D-01, E-04.

**What would close it.** Spacing in raw pulse-height units against N from unconstrained fits; a measured wavelength.

## Topic 3: Photon-flux reference and the efficiency test

**What the paper does.** µ_sent from power-meter readings; one η as a ratio of sums; residuals and fidelity (pp. 8-9).

**What standard practice requires.** An uncertainty budget for the flux reference and a statistic sensitive to the departure of interest [C-008, C-007].

**Assessment.** Sound idea, with gaps. Using an external flux with one efficiency is a real test that the detected mean scales with the sent mean, and it holds to a few per cent over a factor of 96. No uncertainty on µ_sent; two source configurations; fidelity only weakly sensitive at low µ and the 1-2 % departures statistically significant.

**Claims affected.** D-01, D-02, D-03.

**What would close it.** A plot of µ_meas/(η̂µ_sent) with error bars, marked by source configuration.

## Topic 4: Controls for stray light, crosstalk and background

**What the paper does.** Argues from Poisson statistics and literature values; reports three of six biased pixels (pp. 3, 8, 10).

**What standard practice requires.** Records from an unlit pixel and dark triggers; crosstalk and light spread measured [C-002].

**Assessment.** Gap. Light reaches at least three pixels, and Px35 more than the target. The other three biased pixels and dark data are not reported.

**Claims affected.** A-01, B-05, B-06, B-07, C-04.

**What would close it.** µ and baseline width for all six pixels, and a source-off run.

## Topic 5: Resolution and uncertainties

**What the paper does.** ΔE from the common width, uncertainty from the fit covariance (p. 8).

**What standard practice requires.** Baseline width reported and scatter between acquisitions included in uncertainties [C-008].

**Assessment.** Sound conversion formula. Gap: fit-only uncertainties of 0.01 eV sit beside 0.4 eV differences between acquisitions; zero-photon width omitted; Fig. 8a values lack uncertainties.

**Claims affected.** C-01, C-03, C-05, E-05.

**What would close it.** Repeated acquisitions and a tabulated baseline width.

## Topic 6: Availability

**What the paper does.** "Data are available from the corresponding author upon reasonable request." No code.

**What standard practice requires.** A repository with identifier [C-009].

**Assessment.** Gap. The open points above could be checked from the pulse records.

**Claims affected.** D-01, D-04.

**What would close it.** Deposit of pulse-height lists and the analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Analysis repeatable from text | not enough detail to tell | Topic 1 |
| P-3 | Uncertainties on headline quantities | departs | D-01, D-02, E-05 |
| P-4 | Flux and wavelength calibration | departs | D-02, D-05 |
| P-5 | Null comparison | departs | B-05, B-07, Topic 4 |
| P-6 | Alternatives tested by measurement | departs | B-05, E-04 |
| P-7 | Processing steps with parameters | not enough detail to tell | A-04, Topic 1 |
| P-8 | Robustness to processing choices | departs | A-03, D-04 |
| P-9 | Conclusions match results | departs | D-01, D-05 |
| P-10 | Independent lines of evidence | departs | D-04, E-04 |
| P-11 | Values and figures consistent | departs | C-01, E-05, A-01 |
| P-12 | Numbers recomputable | departs | E-03 (B-07 arithmetic agrees) |
| P-13 | Event counts and selection | departs | Topic 1 |
| P-14 | Scatter matches counting statistics | departs | C-02, C-03, D-01 |
| P-15 | Linearity test independent of constraint | departs | D-04, D-05 |
| P-16 | Fidelity discriminates departures | departs | D-01 |
| P-17 | Stray light and crosstalk quantified | departs | A-01, B-05 |

## Effect on verdicts

No verdict changed.
