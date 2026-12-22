# Phase 5: Methods deep-dive

## Topic 1: Automated preparation and dataset

**What the paper does.** A pipetting robot mixes seven liquids to 270 uL and casts each of 96 mixtures at four process settings; 30 substrates give 11,520 spots (Sec. 2.1, 4.4, 4.5).

**What standard practice requires.** Stated parameter ranges, sampling rule, and replicate recipes to measure repeatability.

**Assessment.** Sound for throughput and scale. Gap: ranges and units of DV and DS, and the sampling distribution under the sum and minimum-volume constraints, are not given; no replicate recipes are reported.

**Claims affected.** C-06, E-03, E-06.

**What would close it.** A table of ranges and sampling rule, and repeated casts of a subset of recipes.

## Topic 2: Optical measurement

**What the paper does.** Specular transflection over an Al film (IR) and a tilted coaxial probe against BaSO4 (VIS) (Sec. 4.4).

**What standard practice requires.** Absorptance from reflectance that includes scattered light, over the solar and thermal ranges [C-007].

**Assessment.** Sound as a fast, repeatable screening signal with stated references. Gap: the readings are not hemispherical absorptance, VIS values go below zero, and 0.9 to 2.5 um is not measured.

**Claims affected.** B-02, B-05, D-08.

**What would close it.** Integrating-sphere measurements on a representative subset, with correlation to the screening signal.

## Topic 3: Spectrum processing

**What the paper does.** AsLS baseline below 6.5 um, constant offset above; VIS uncorrected (Sec. 4.6).

**What standard practice requires.** Parameters stated, raw data shown, and results tested against the choices.

**Assessment.** Gap. The method is named and the equation given, but not its smoothing and asymmetry parameters; no raw spectrum is shown; the target below 6 um is largely met by the correction itself, which the paper partly acknowledges (Sec. 2.5, 2.6).

**Claims affected.** B-05, D-01, D-02, E-04.

**What would close it.** Parameters, raw spectra, and Fig. 4 and Fig. 5 recomputed with and without correction.

## Topic 4: Learning-curve analysis

**What the paper does.** Trains three models at four sizes and fits MAE = a D^b (Fig. 4).

**What standard practice requires.** A fixed held-out set, repeated training draws, a trivial baseline, and attention to small-data and error-floor regions [C-005].

**Assessment.** Gap: none of the test set, repeats or baseline is reported. A mixture-grouped split matters because four spots share each composition. The monotonic fall of MAE is shown.

**Claims affected.** C-02, C-04, C-05, C-06, C-08.

**What would close it.** Grouped held-out set, at least five draws per size, half-decade sizes, constant and nearest-neighbour baselines.

## Topic 5: Inverse-design validation

**What the paper does.** Casts the Inverse NN recipe (one per size) and ten DM recipes per size, and scores them by Eq. (1) (Sec. 2.5).

**What standard practice requires.** Stated selection rule and candidate numbers, replicates, baselines.

**Assessment.** Sound in that designs were actually made and measured, and compared with the best existing sample. Gap: no replicates, selection details unstated, Fig. 5e components do not add to the total at D = 10,000.

**Claims affected.** D-02, D-03, D-04, E-02.

**What would close it.** Replicated casts, random and nearest-neighbour baselines, stated filtering.

## Topic 6: Availability

**What the paper does.** No data or code statement; no supplement.

**What standard practice requires.** Data and code, or a reason they cannot be shared.

**Assessment.** Gap: none of the fits, splits or SHAP results can be checked.

**Claims affected.** A-04, C-02.

**What would close it.** Deposit of spectra (raw and processed), recipes, splits and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Code and analysis detail | departs | Topic 6 |
| P-3 | Uncertainty on headline quantities | departs | C-02, C-04; Topic 4 |
| P-4 | Uncertainty carried into estimates | departs | C-08 |
| P-5 | Calibration described | not enough detail to tell | B-02; Topic 2 |
| P-6 | Baseline or null comparison | departs | C-02, D-04 |
| P-7 | Test data fixed independently | not enough detail to tell | C-02; Topic 4 |
| P-8 | Alternatives tested | departs | C-05, E-03 |
| P-9 | Processing steps with parameters | departs | Topic 3 |
| P-10 | Raw spectra shown | departs | Topic 3 |
| P-11 | Robustness to processing | departs | B-05; Topic 3 |
| P-12 | Evidence in proportion | departs | C-05, D-08 |
| P-13 | Conclusions match results | departs | D-03, E-02 |
| P-14 | Consistency of values | departs | C-07, D-02, E-06 |
| P-15 | Derived numbers recompute | complies | A-01, D-07, C-04 |
| P-16 | Figures match text, with units | departs | C-07, E-06 |
| P-17 | Unit of replication and n | not enough detail to tell | A-02, D-02 |
| P-18 | Exclusions disclosed | not enough detail to tell | A-03, E-02 |
| P-19 | Held-out set, repeats, regimes | departs | Topic 4 |
| P-20 | Exponent uncertainty across methods | departs | C-04, C-05 |
| P-21 | Radiative-cooling metrics | departs | D-08; Topic 2 |
| P-22 | Band assignments and artefacts | departs | B-03, B-04 |

## Effect on verdicts

No verdict changed.
