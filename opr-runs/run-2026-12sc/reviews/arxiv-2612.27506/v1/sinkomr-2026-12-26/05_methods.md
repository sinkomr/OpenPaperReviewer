# Phase 5: Methods

## Topic 1: τD as a measure of strongly coupled TLS

**What the paper does.** Fits survival against ramp time to an exponential and attributes the rate to strongly coupled TLS (Eqs. 3, 4; Figs. 2b, 3).

**What standard practice requires.** Other loss channels measured or bounded; the Landau-Zener conditions stated, including environment coupling [C-014].

**Assessment.** Gap. The single-TLS test (Fig. 3) is sound and uses independent inputs. Flux-qubit relaxation is neither measured nor modelled, although Ref. [10] reports it as a background to τD [C-007]. Ramp linearity, fit offset and the definition of ΔΦ are unclear.

**Claims affected.** C-04, D-03, D-04, F-05; a caveat on D-02.

**What would close it.** Flux-qubit T1 against flux for these devices and its inclusion in the model.

## Topic 2: Field model and σ extraction

**What the paper does.** FEM fields, Monte Carlo placement, equal dipole moments, d chosen from the fit, σ fitted per split with 32 resamples.

**What standard practice requires.** All lossy regions listed, assumptions propagated, correlated parameters shown.

**Assessment.** Gap. Resampling errors are given, which is sound. Missing: substrate interfaces, uncertainty on d and thickness, d-σ correlation, fits for splits other than BLP, goodness of fit.

**Claims affected.** D-01, D-03, D-04, F-01 to F-07.

**What would close it.** Model code or full specification, a sensitivity study and all fitted distributions.

## Topic 3: Metric and capacitance scaling

**What the paper does.** ζ = 2πτD f0 C/C0, from S ∝ √(f0 C).

**What standard practice requires.** Coupling scaled as √(f/C) for a capacitively shunted junction [C-008].

**Assessment.** Gap: the capacitance factor is inverted; C per design is not given.

**Claims affected.** D-06, D-07, and ζ comparisons between designs of different C.

**What would close it.** Corrected formula, C per split, replotted Fig. 5.

## Topic 4: Fabrication splits, replication and statistics

**What the paper does.** About 1500 qubits, 16 wafers, Kruskal-Wallis and pairwise Wilcoxon on ζ.

**What standard practice requires.** Wafer as the unit for process effects, replicate wafers, multiplicity handled, effect sizes with intervals.

**Assessment.** Large per-qubit samples and box plots with all in-range points are sound. Gap: qubits treated as independent for process comparisons; wafers per split unstated beyond BLP; ranking stronger than the tests; p-values misdefined; 85% does not follow from Fig. 5; 16 points off scale unmentioned.

**Claims affected.** E-02, E-04, E-05, E-09 to E-11, F-05, F-07.

**What would close it.** A wafer/chip/qubit table and a nested analysis.

## Topic 5: Consistency between methods and with earlier values

**What the paper does.** Compares flux-qubit σ with transmon spectroscopy and phase-qubit values.

**What standard practice requires.** Comparison at matched thresholds, with disagreeing values stated [C-007, C-011].

**Assessment.** Gap: BLP σ = 0.97 against transmon 0.70 is moderate agreement; 0.22 (Ref. [10]) and 0.20 (Ref. [15]) are not discussed. The Fig. 1 band is mislabelled.

**Claims affected.** B-03, B-05, D-04, F-09.

**What would close it.** Spectroscopy on the same wafers as the flux qubits.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data and analysis available or described well enough to repeat.

**Assessment.** Gap. Fig. 5 is vector graphics, so its points can be recovered; τD, f0, FEM and Monte Carlo cannot.

**Claims affected.** D-01, D-04.

**What would close it.** Per-qubit table and model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 6 |
| P-2 | code or full description | departs | Topics 2, 6 |
| P-3 | uncertainties stated | departs (33%, 85%, d) | Topic 2 |
| P-4 | model uncertainty carried | departs | D-04 |
| P-5 | calibrations described | not enough detail to tell | Topic 1 |
| P-6 | TLS-free comparison | departs | D-02 |
| P-7 | protection against expectation | not enough detail to tell | F-05 |
| P-8 | alternatives measured | departs | D-02, F-03 to F-06 |
| P-9 | processing described | departs | Topic 1 |
| P-10 | unprocessed data shown | complies (one trace, Fig. 2b) | C-03 |
| P-11 | robust to choices | not enough detail to tell | Topic 2 |
| P-12 | evidence proportionate | departs for some claims | C-08 |
| P-13 | second line of evidence | departs for split σ | D-04 |
| P-14 | conclusions match results | departs in part | D-07, F-05 |
| P-15 | differing values acknowledged | departs | B-05, D-04 |
| P-16 | same samples and values | complies, with 1480 drawn of 1496 | E-01 |
| P-17 | numbers recompute | departs (85%, 95% band) | E-05, B-03 |
| P-18 | figures show what text says | departs (Figs. 1, 4b) | B-03, D-03 |
| P-19 | unit of replication | departs | Topic 4 |
| P-20 | effect sizes | departs | E-02, E-10 |
| P-21 | multiplicity | departs | E-09 |
| P-22 | scatter fits noise | complies | C-06 |
| P-23 | capacitance scaling | departs | D-06 |
| P-24 | background relaxation separated | departs | D-02 |
| P-25 | replicated fabrication effect | departs | F-05 |
| P-26 | electrode comparison conditions | departs | E-04 |
| P-27 | Landau-Zener assumptions | departs in part | C-04 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later moved D-02 and D-05 to Supported (see 07_verification.md).
