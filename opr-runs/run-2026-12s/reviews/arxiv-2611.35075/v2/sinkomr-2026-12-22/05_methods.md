# Phase 5: Methods

## Topic 1: Samples

**What the paper does.** CVT powder for in-house and APS work, solid-state powder for ORNL, a single crystal for Raman of unstated origin (Sec. II).
**What standard practice requires.** The same characterisation of each batch, including its transition temperature.
**Assessment.** Gap: whether the neutron batch has the 93 K transition is not shown; Fig. 2c's two samples are not tied to a route.
**Claims affected.** C-01, D-01, D-08, D-11.
**What would close it.** Heat capacity and lattice parameter for each batch.

## Topic 2: Average-structure diffraction

**What the paper does.** 11-BM and POWGEN Rietveld fits (Fig. 3).
**What standard practice requires.** Stated temperatures, R factors, refined parameters, zoomed residuals.
**Assessment.** High-resolution instruments are a sound choice; legends conflict with captions on temperature and no numbers are reported.
**Claims affected.** B-02, B-03.
**What would close it.** A refinement table and 11-BM data far below Tc.

## Topic 3: PDF and model comparison

**What the paper does.** G(r) at 10 and 140 K; hand-displaced trial structures (Figs. 4, 6).
**What standard practice requires.** Fitted models with goodness of fit, Qmax tests, temperature series.
**Assessment.** The high-Qmax neutron data are a strength; the comparison is visual and two other temperatures are unused.
**Claims affected.** C-01, C-02, C-03, D-01.
**What would close it.** Small-box refinements at all four temperatures.

## Topic 4: RMC and state classification

**What the paper does.** 15³ RMC boxes, ten per temperature, scripted classification (Figs. 7, 8).
**What standard practice requires.** Tests of non-uniqueness and recovery of known order [C-003].
**Assessment.** Gap: count and cutoff inconsistencies, no null test, misfit at low r. Comparing with a random null and simulating AF order are sound ideas.
**Claims affected.** C-05, D-02, D-04.
**What would close it.** Code release and a synthetic-data test.

## Topic 5: Heat capacity and entropy

**What the paper does.** Semi-adiabatic C on two samples; Re4Te4S4 as lattice reference.
**What standard practice requires.** Stated reference data source, scaling, integration limits and uncertainty.
**Assessment.** Two samples is a strength. The reference crosses the data (sample below reference at low T), so S depends on the choice; S already equals 0.37 J mol⁻¹ K⁻¹ at 87 K and keeps rising above 105 K. No uncertainty. Units printed as J mol⁻¹ T⁻².
**Claims affected.** A-01, D-08.
**What would close it.** Full subtraction shown, with alternative backgrounds.

## Topic 6: Raman and electronic-structure calculations

**What the paper does.** Temperature-dependent spectra with one laser line; Elk and GAMESS calculations.
**What standard practice requires.** Polarisation and wavelength dependence; calculations on measured coordinates.
**Assessment.** Stating the laser-heating offset is sound. Assignments are not tested; calculation structure is theoretical; "DFT at the RHF level" is unclear.
**Claims affected.** E-02 to E-07, E-09.
**What would close it.** Orbital-resolved bands, coordinates, a second laser line.

## Topic 7: Availability

**What the paper does.** No data or code statement; SI referenced but not supplied.
**What standard practice requires.** Deposited data and code.
**Assessment.** Gap.
**Claims affected.** C-04, D-02, E-01, E-08.
**What would close it.** Deposit and supply the SI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Consistent samples and values | departs | B-02; Topic 2 |
| P-2 | Recomputable numbers | departs | D-02 |
| P-3 | Figures match text | departs | A-03, E-02 |
| P-4 | Control above Tc | departs | D-01, E-07 |
| P-5 | Alternatives tested | departs | C-03, D-08 |
| P-6 | Evidence matches claim size | departs | D-08, D-09 |
| P-7 | Independent lines of evidence | departs | E-05 |
| P-8 | Conclusions match results | departs | E-07 |
| P-9 | Established limits addressed | departs | D-05, D-08 |
| P-10 | Processing described | not enough detail to tell | Topics 4, 5 |
| P-11 | Robust to processing | departs | C-01 |
| P-12 | Uncertainties stated | departs | C-02, C-03 |
| P-13 | Calibration described | not enough detail to tell | Topic 6 |
| P-14 | Data and code available | departs | Topic 7 |
| P-15 | Replication stated | complies | A-01; Fig. 8 caption |
| P-16 | RMC non-uniqueness tested | departs | D-02 |
| P-17 | Qmax ripple test | departs | C-01 |
| P-18 | Entropy against R ln q | departs | D-08 |
| P-19 | Sideband thermal population | departs | E-04 |
| P-20 | Transition present in calculation | departs | E-03 |

## Effect on verdicts

No verdict changed.
