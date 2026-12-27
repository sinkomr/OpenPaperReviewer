# Methods

## Topic 1: Room-temperature wafer screening

**What the paper does.** Automated probing of 28 dies at centre, mid and edge radii (IV-A), with raw curves and box plots (Fig. 2).

**What standard practice requires.** A stated threshold and swing extraction rule applied alike to the compared technologies (unverified judgement).

**Assessment.** Sound in showing raw curves and die-resolved spread for both technologies. Gap: no extraction criterion; FD-SOI VTH in Fig. 2b/c conflicts in ordering with Fig. 2a; about 13 FD-SOI curves are visible for 28 dies.

**Claims affected.** B-03, B-05, B-08, B-11.

**What would close it.** Criterion, device counts, censored points and example curves with extracted values.

## Topic 2: Charge sensing and first-electron identification

**What the paper does.** A facing plunger as SET, tuned around its first Coulomb peak; VQD from -0.25 to 0.25 V; 6 maps per die (IV-B, Figs. 4, 5).

**What standard practice requires.** A margin rule for calling the last transition the first electron, and a success criterion [C-001].

**Assessment.** Sound: a wafer-scale SET/QD protocol in which every plunger serves both roles, with raw diagrams shown for many dies. Gap: no detection rule, margin statistics or tunnel-rate check; back-gate, barrier and access-gate voltages of the single-dot maps are not stated. The first-electron position depends on them, and also on the detector voltage, which is retuned per device, through cross-capacitance. The low-temperature all-gate MOSFET threshold in Fig. 3 (about 0.6 V at BG = 0) against dot loading near 0.02 V suggests the bias conditions differ substantially; it is not explained.

**Claims affected.** C-03, C-06, C-07, C-12.

**What would close it.** All gate voltages, the detection algorithm, margin histogram, sweep-rate check.

## Topic 3: Statistics, selection and normalisation

**What the paper does.** Pools 377 detected positions into one histogram and quotes mean ± spread.

**What standard practice requires.** Separation of random and systematic variation and normalisation by addition voltage or lever arm before comparison [C-001].

**Assessment.** Sound: the histogram is shown and reproduces the quoted numbers. Gap: no matched-pair or per-gate values, no addition-voltage or lever-arm statistics, the 31% failures and SET-rejected dies are not analysed, the number of wafers is implicit, and only the best process split enters.

**Claims affected.** C-07, C-08, C-09, D-02, D-03.

**What would close it.** Per-gate, per-die table; matched-pair σ; ensemble addition voltage.

## Topic 4: Counts and denominators

**What the paper does.** Gives 91 dies, 546 maps, 377 successes, and a map with 4 unmeasured dies.

**What standard practice requires.** Counts that reconcile.

**Assessment.** Gap: the map holds 81 positions.

**Claims affected.** C-02, C-03, C-04.

**What would close it.** A die list per gate pair.

## Topic 5: TCAD comparison

**What the paper does.** Calibrates on micrometre-scale transistors and compares with a 3-gate linear array at 300 K and 10 K (Fig. 3).

**What standard practice requires.** Comparison on the claimed structure and quantities with calibration shown (unverified judgement).

**Assessment.** Sound: independent calibration structures and a two-temperature comparison. Gap: calibration values and residuals not given; bilinear array not simulated.

**Claims affected.** B-16.

**What would close it.** Calibration table and 2x3 comparison.

## Topic 6: Temperature and availability

**What the paper does.** Chuck about 900 mK, wafer estimated at 2 K. No data or code statement.

**What standard practice requires.** Measured electron temperature; data availability.

**Assessment.** Gap.

**Claims affected.** A-03.

**What would close it.** Transition-width thermometry; a data statement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | defined uncertainties | departs | B-11, C-07 |
| P-3 | temperature and lever arm | departs | A-03, Topic 3 |
| P-4 | first-electron validation | departs | C-06 |
| P-5 | processing and extraction described | departs | Topic 1 |
| P-6 | raw data shown | complies | Figs. 2a, 4, 5, 6 |
| P-7 | evidence proportionate | departs | C-08, C-09, D-02 |
| P-8 | conclusions match results | departs | D-03, C-04, B-10 |
| P-9 | counts consistent | departs | C-02 |
| P-10 | figures match text | departs | B-03, C-02 |
| P-11 | sample sizes and wafers | not enough detail to tell | A-02, Topic 3 |
| P-12 | exclusions disclosed | departs | C-03, Topic 3 |
| P-13 | scan margin and tunnel rate | departs | C-06 |
| P-14 | normalised comparison | departs | C-08 |
| P-15 | random against cross-wafer variation | departs | B-13, C-08 (given for threshold only) |
| P-16 | threshold criterion | departs | B-03 |
| P-17 | TCAD on same structure | departs | B-16 |

## Effect on verdicts

No verdict changed.
