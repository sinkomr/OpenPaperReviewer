# Phase 5: Methods deep-dive

## Topic 1: Normalization by the high-field spectrum

**What the paper does.** Divides the 0 T spectrum by the 9 T spectrum at the same temperature (App. A, Fig. 5). Shows one raw pair, and zero-bias field dependence for one sample in two orientations (Fig. 6).

**What standard practice requires.** The two assumptions stated and checked: no superconducting gap left at the reference field, and a normal-state background that hardly depends on field [C-001].

**Assessment.** Gap, with sound elements. Showing raw data and both field orientations is good practice, and zero-bias saturation between 5 and 9 T in perpendicular field supports the reference. But the 9 T curve itself drops about 4.8-fold between 15 mV and zero, so the "gap" is a small correction on a large dip of unexplained origin, and field independence over bias is not shown for the other samples. Percent-level statements about high bias (E-01, E-02) depend on it most.

**Claims affected.** A-05, B-02, B-05, D-02, E-01, E-02.

**What would close it.** Raw spectra at several fields up to 9 T, full bias range, for the least and most disordered states.

## Topic 2: Gap extraction

**What the paper does.** Fits spectra to the fluctuation model of ref. [40] and plots Delta0 (Fig. 1b).

**What standard practice requires.** Fits overlaid on data, every parameter and its uncertainty, and the sensitivity to the fit function; the source paper compares several correlators [C-005].

**Assessment.** Gap. None of this is shown. Where coherence peaks are absent, Delta0 and the damping parameters are expected to be correlated (review judgement).

**Claims affected.** B-02, B-03, B-05, D-01.

**What would close it.** The missing supplement, plus a model-free width (bias at half depth) against R as a second estimator.

## Topic 3: Junctions, temperature range and sample record

**What the paper does.** InO/AlO/Al junctions up to 100 MOhm, a 100-fold resistance criterion, lock-in at 0.1 mV, 1.5 to 10 K (pp.2, 7).

**What standard practice requires.** Junction and film resistances, electrode thickness and Tc [C-001].

**Assessment.** Gap. The approach (a fixed barrier where a tip cannot be stabilized) is sound, and the amplifier is named. Resistances, film thickness and Al parameters are not given; the sample count is given as nine films and as four; most spectra are not tied to a sample. At 1.5 K, 0.1 mV excitation is comparable to kT (0.13 meV) and small against the features (calculation of the review).

**Claims affected.** A-01, A-02, A-04, B-06, D-02.

**What would close it.** A sample table: film, anneal stage, thickness, R at 10 K and at lowest T, junction resistance, which figures use it.

## Topic 4: Quantum Monte Carlo and analytic continuation

**What the paper does.** DQMC on L = 8 to 16, 20 disorder realizations, maximum entropy (App. B); spectra in Figs. 1c, 2b, 3, 8.

**What standard practice requires.** Filling and U stated per figure, a gap definition that matches the plotted values, error bars over disorder, and checks of the continuation (test spectra, moment sum rules, direct imaginary-time gap estimate) [C-003].

**Assessment.** Gap. The method is a suitable one and includes fluctuations. Filling is not stated; U is missing for Figs. 2b and 3; no error bars or continuation checks are shown; App. B defines the gap as peak-to-peak while Fig. 1d is about half the peak position of Fig. 8a and nearer an edge value; Fig. 1d disagrees with the cited work [C-003, C-004]. Eq. B2 carries a minus sign that does not match the sign convention of Eq. B1.

**Claims affected.** C-02, C-03, D-04, E-04, E-05.

**What would close it.** Parameters for every panel, gaps from imaginary-time decay, and a reproduction of a published point.

## Topic 5: Matching model to experiment

**What the paper does.** Compares trends by eye and overlays low-energy weight against temperature (Fig. 2c).

**What standard practice requires.** A stated energy unit and parameter mapping fixed independently of the quantity compared (review judgement).

**Assessment.** Gap. The implied t of 0.215 meV is inconsistent with the measured gap scale given the model gaps in Figs. 1d and 2b; disorder axes are not related.

**Claims affected.** D-05, E-03, F-01, F-02.

**What would close it.** One mapping (t, U, filling, V for each film) applied to every comparison.

## Topic 6: Statistics, uncertainty and availability

**What the paper does.** No error bars, no replicate statement, no data or code statement; "successful" samples shown in Fig. 7 without an exclusion rule.

**What standard practice requires.** Uncertainties on fitted values, the number of films and junctions, exclusion rules, and access to data.

**Assessment.** Gap.

**Claims affected.** A-04, B-02, B-05.

**What would close it.** Uncertainties, counts and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | analysis repeatable | departs | B-03; Topic 2 |
| P-3 | uncertainties stated | departs | B-02; Topic 6 |
| P-4 | model dependence carried | departs | B-02, B-05; Topic 2 |
| P-5 | calibration described | not enough detail to tell | A-01; Topic 3 |
| P-6 | control without effect | not enough detail to tell | D-03, F-03 |
| P-7 | protection from expectation | not enough detail to tell | Topic 2 |
| P-8 | alternatives tested | departs | B-05, D-05, F-06 |
| P-9 | processing described | departs | A-05; Topic 1 |
| P-10 | raw data shown | complies | Fig. 5, one sample; A-05 |
| P-11 | robust to processing | not enough detail to tell | E-01 |
| P-12 | evidence proportionate | departs | B-05, F-02, F-03 |
| P-13 | second line of evidence | departs | F-02 |
| P-14 | conclusions match results | departs | F-01, F-03, F-04 |
| P-15 | values beyond earlier results | departs | B-05, C-02 |
| P-16 | same samples everywhere | departs | A-04, B-06 |
| P-17 | derived numbers recompute | complies | B-02 (ratio 3.3 from Fig. 1b) |
| P-18 | figures show the text | departs | B-06, E-02, E-04 |
| P-19 | separate data separate | not enough detail to tell | no duplicated trace seen; samples unidentified, Topic 3 |
| P-20 | replication unit stated | departs | A-04 |
| P-21 | effect sizes with uncertainty | departs | B-02 |
| P-22 | exclusions disclosed | departs | Topic 6 |
| P-23 | scatter fits measurement | not enough detail to tell | B-02, D-05 |
| P-24 | reference field adequate | not enough detail to tell | A-05; Topic 1 |
| P-25 | junction verified | departs | A-02; Topic 3 |
| P-26 | fits shown | departs | B-03 |
| P-27 | continuation checked | departs | E-05; Topic 4 |
| P-28 | simulation benchmarked | departs | C-02, C-03 |

## Effect on verdicts

No verdict changed.
