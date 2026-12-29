# Phase 5: Methods

## Topic 1: Junction preparation and characterisation
**What the paper does.** Shadow evaporation with SiO2 and two O2 exposures; EDS, XPS (on films), DC transport (pp.2, 11, 15–17).
**What standard practice requires.** A chemical profile of the finished barrier; transport consistent with tunnelling through the stated thickness; barrier thickness compared with AlOx values [C-009].
**Assessment.** Gap. No depth-resolved bonding analysis; 1.1 nm Al oxide is found on the film; thickness dependence is far weaker than WKB; R0 scales as A^-1.4.
**Claims affected.** A-01, A-07, A-09, A-11.
**What would close it.** EELS across the barrier; junctions without the O2 steps; area-fixed thickness series.

## Topic 2: Resonator loss extraction
**What the paper does.** 14 resonators, power and temperature sweeps, three-term loss model, participation from 2D simulation with permittivity 10 (pp.12–14). Sound practice: several participation ratios and two resonator types; fit errors tabulated.
**What standard practice requires.** Participation and permittivity matched to the film and all inputs stated [C-010].
**Assessment.** Gap: SiO2 participation ratios and the AlOx value are absent; permittivity 10 is applied to SiO2.
**Claims affected.** A-02, A-03, A-04, A-06.
**What would close it.** Publish inputs; repeat with permittivity near 3.9; show sensitivity.

## Topic 3: Qubit lifetime statistics
**What the paper does.** Twelve qubits, at least 24 h each; per-qubit averages, maxima and spreads (Table 1). This is good practice.
**What standard practice requires.** Stated estimators; chip and run identity; matched controls.
**Assessment.** Gap: the average T1 does not follow from Table 1; SiO2 thickness and chip per qubit are absent.
**Claims affected.** B-04, D-01, D-03, D-05.
**What would close it.** A per-qubit table with chip, run, SiO2 thickness and number of traces.

## Topic 4: TLS spectroscopy and processing
**What the paper does.** Maximum-likelihood Lorentzian fits with BIC, flux-pulse predistortion, voltage normalisation, common height cutoff, bootstrap and leave-one-out (pp.18–25). This is thorough, and the cutoff and boundary-fit sensitivity are shown.
**What standard practice requires.** Normalisation for field and junction area [C-006]; independent chips per arm.
**Assessment.** Sound processing; gap in design: two Al2O3 qubits on one chip, junction areas not stated.
**Claims affected.** C-01, C-04, C-05.
**What would close it.** Interleaved fabrication runs; areas; blind fitting.

## Topic 5: Controls and confounding
**What the paper does.** Compares with Al2O3 qubits from [8] and with reduced-AlOx qubits from [11].
**What standard practice requires.** Controls differing only in the variable under test.
**Assessment.** Gap. Capacitor cleaning, liftoff and junction vacuum mix differ [C-001]; the reduced-AlOx set nearly matches SiO2 in the low-Q tail.
**Claims affected.** D-01, D-05, C-01.
**What would close it.** Contemporaneous split-wafer controls.

## Topic 6: Availability
**What the paper does.** Data and code on request (p.6).
**What standard practice requires.** A deposited archive.
**Assessment.** Gap: the pooled CDF and TLS fits cannot be rechecked.
**Claims affected.** none.
**What would close it.** Deposit T1 time series and spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties on headline values | departs | A-02, C-05 |
| P-3 | Uncertainty on derived ratios | departs | A-02; collision ratios comply (C-10) |
| P-4 | Matched controls | departs | C-01, D-01; Topic 5 |
| P-5 | Alternatives tested | departs | A-01, A-09, D-01 |
| P-6 | Processing described and robust | complies | Topic 4; C-09 |
| P-7 | Independent lines of evidence | departs | A-07, B-11 |
| P-8 | Conclusions match results | departs | D-01, D-06, B-10 |
| P-9 | Same values everywhere | departs | B-04, C-08, A-04 |
| P-10 | Recomputable numbers | departs | A-06, B-04; Table 5 and 6 numbers recompute |
| P-11 | Independent units stated | departs | C-01, A-13 |
| P-12 | Representative data disclosed | complies | Fig. 4a identifies Q1; Fig. 3a example qubit identified in Tables 4 and 5 by band |
| P-13 | Participation and permittivity | departs | Topic 2 |
| P-14 | Like-for-like loss literature | departs | A-02, A-16 |
| P-15 | Tunnelling scaling | departs | A-11, A-12; Topic 1 |
| P-16 | Area and field normalisation | not enough detail to tell | C-01 |

## Effect on verdicts
No verdict changed.
