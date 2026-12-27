# Methods deep-dive

## Topic 1: Growth design and replication
**What the paper does.** 44 T–B conditions, one growth each, plus three 300 min runs (Sec. II A).
**What standard practice requires.** Repeat runs where a window or a dependence is claimed.
**Assessment.** Sound as a dense screening grid with a fixed protocol; gap in replication. Neighbouring nodes differ by up to about twentyfold in A750−835.
**Claims affected.** D-03, D-04, F-02.
**What would close it.** Triplicates at a few nodes.

## Topic 2: Raman sampling and aggregation
**What the paper does.** Nine 7×7 maps per specimen; map median, then mean (Sec. II C, III G).
**What standard practice requires.** Report dispersion with the value and an intensity reference when absolute areas are compared.
**Assessment.** The hierarchical sampling is sound and heterogeneity is reported. Gap: no error bars in Figs. 3–6 and no intensity reference.
**Claims affected.** B-05, C-01, F-02.
**What would close it.** Error bars; a Si or other standard measured in each session; objective and spot size.

## Topic 3: Spectral processing
**What the paper does.** Instrument-software baseline subtraction, manual artefact exclusion, pseudo-Voigt core fit, residual integral.
**What standard practice requires.** State the baseline algorithm and test sensitivity to it; count exclusions.
**Assessment.** Definitions and the residual-window sensitivity test are sound. Gap: the baseline method, which sets both weak integrals, is not given, and no null window is reported.
**Claims affected.** B-02, B-04, C-07.
**What would close it.** Algorithm and parameters, raw spectra, a mirror-window residual.

## Topic 4: Correlation analysis
**What the paper does.** Origin-constrained fit, mean-centred R², Pearson r (Sec. III E).
**What standard practice requires.** Test extensive quantities against common scaling and leverage.
**Assessment.** Sound result. Digitized points reproduce r and R², and the association survives control for total signal (C-05).
**Claims affected.** C-05, C-06.
**What would close it.** Report the partial or ratio correlation.

## Topic 5: Powder XRD
**What the paper does.** Fits hBN(100) and rBN(012) with local backgrounds; Q_XRD for five specimens.
**What standard practice requires.** Exclude overlapping phases and calibrate 2θ [C-004 for a boride (211) line near the fitted position].
**Assessment.** Gap: see E-01. Stating that specimens were chosen by recoverability and that Q is not a phase fraction is sound.
**Claims affected.** E-01, E-02.
**What would close it.** Full-pattern refinement, internal standard, etched BN.

## Topic 6: SHG
**What the paper does.** One product; spectrum and two polarization scans.
**What standard practice requires.** Power law, null sample, calibrated polarization optics (unverified judgement).
**Assessment.** Gap. The restraint in not assigning orientation or phase fraction is sound.
**Claims affected.** E-04.
**What would close it.** The controls listed.

## Topic 7: Availability
**What the paper does.** No data or code statement.
**What standard practice requires.** Deposit or describe.
**Assessment.** Gap: map values, spectra and analysis code are not available, so Sec. III E–G statistics can only be checked by digitizing figures.
**Claims affected.** B-06, C-07.
**What would close it.** A repository with spectra, per-map values and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code access | departs | Topic 7 |
| P-2 | uncertainties on values | departs | Topic 2; B-05 |
| P-3 | intensity referencing | departs | Topic 2 |
| P-4 | controls and references | departs | B-02, E-01, E-04 |
| P-5 | selection bias protection | not enough detail to tell | A-01; Sec. II C |
| P-6 | processing choices tested | departs | Topic 3 |
| P-7 | evidence matches claims | departs | E-01, E-04, F-02 |
| P-8 | internal consistency | departs | A-01, B-01, D-02 |
| P-9 | replication and statistics | departs | Topic 1 |
| P-10 | rBN assignment support | complies | B-03, B-04 |
| P-11 | common-scaling test | departs | Topic 4 (passes when run by this review) |
| P-12 | XRD overlaps and calibration | departs | Topic 5 |
| P-13 | SHG power and symmetry | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
