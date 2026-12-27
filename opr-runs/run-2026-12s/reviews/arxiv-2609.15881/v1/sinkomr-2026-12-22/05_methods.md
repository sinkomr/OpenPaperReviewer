# Methods deep-dive

## Topic 1: Long-term electrical testing and replication

**What the paper does.** Holds one diode per chip at -0.1 V at 600 C for 800-1800 h with 14 h gas cycles and takes J-V on three diodes per chip (Sec. 2.2).

**What standard practice requires.** Replicate devices for lifetime statements and a stated failure criterion (unverified judgement).

**Assessment.** Sound: long, continuous, automated data with three concentrations and dense sampling; the raw transients are plotted. Gap: one long-term device per architecture; the other diodes' data are not shown although large variance is reported (S2).

**Claims affected.** D-05, D-12, D-13, D-14, F-04, G-01.

**What would close it.** All three diodes per chip, more than one chip, and functional lifetime by a stated criterion.

## Topic 2: Definitions, processing and uncertainty

**What the paper does.** Fits each H2 step to a logistic function (S4), reports "sensor signal" and sensitivity (ΔJ/ΔC).

**What standard practice requires.** Defined figures of merit with uncertainties (C-UNCERTAINTY).

**Assessment.** Gap: "sensor signal" is never defined (the data are consistent with J_H2/J_N2); no uncertainty on any quantity; 500 ppm step not at plateau; concentrations always ascending.

**Claims affected.** B-04, C-06, D-01, D-05.

**What would close it.** Definitions, fit residuals, a reversed-order cycle.

## Topic 3: J-V parameter extraction

**What the paper does.** Differential-evolution fit of a single-diode equation; ΔφB from J0 ratios (Sec. 4.1).

**What standard practice requires.** Full parameter tables; temperature dependence to separate barrier from ideality (unverified judgement).

**Assessment.** Sound: the paper states the parameter-correlation risk and checks against rectification ratios, which recompute (D-20). Gap: the printed equation lacks "-1" and q; J0, n, Rsh not reported; series resistance text disagrees with Fig. 7c.

**Claims affected.** E-01 to E-08, D-16 to D-19.

**What would close it.** Code and a table of all fit parameters.

## Topic 4: Gas delivery and atmosphere

**What the paper does.** Blends 5 % H2/N2 with UHP N2 through two Alicat MFCs.

**Assessment.** Gap: flow rate in the long-term runs, MFC ranges, residual O2/H2O and the intended setpoints (the sentence on p. 4 is incomplete) are not given; no O2 or steam tests.

**Claims affected.** B-01, B-02, G-01.

**What would close it.** Flow and dew-point values; interferent tests.

## Topic 5: Post-mortem analysis and consistency between techniques

**What the paper does.** TOF-SIMS of an N-doped film pair; STEM/EDS of one aged Pt device and one pristine.

**Assessment.** Sound: the two techniques target real failure candidates, with reference samples. Gap: the SIMS reference is a different, thicker growth; no detection limit; no post-mortem of the Mg device; TEM only after failure.

**Claims affected.** F-02 to F-09, E-09.

**What would close it.** Matched as-grown pieces, implant standard, lamellae at intermediate times.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**Assessment.** Gap (C-AVAILABILITY).

**Claims affected.** E-01, E-04.

**What would close it.** Deposit transients, J-V files and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis reproducible | departs | Topic 3 |
| P-3 | Same values everywhere | departs | D-13; Topic 1 |
| P-4 | Numbers recompute | departs | D-16, D-18, E-03; D-20 complies |
| P-5 | Figures match text | departs | D-05, D-07, B-04 |
| P-6 | Separate data differ | complies | Fig. S2 repeats Fig. 3a as a fit illustration |
| P-7 | Control without effect | not enough detail to tell | F-04; Topic 5 |
| P-8 | Alternatives measured | departs | E-05, E-06, F-08 |
| P-9 | Independent evidence | departs | E-09, F-07 |
| P-10 | Conclusions match results | departs | D-12, D-13, G-01 |
| P-11 | Beyond established limits | complies | no exceptional value found |
| P-12 | Processing described | departs | Topics 2, 3 |
| P-13 | Unprocessed data shown | complies | Figs. 4a, 5a, 6a |
| P-14 | Robust to fit choices | not enough detail to tell | C-06, D-17 |
| P-15 | Independent devices stated | departs | Topic 1 |
| P-16 | Effect sizes with uncertainty | departs | Topic 2 |
| P-17 | Selection disclosed | departs | Topic 1 |
| P-18 | Scatter fits measurement | complies | Figs. 4b, 5b, 6b, 7 |
| P-19 | Uncertainty stated | departs | Topic 2 |
| P-20 | Uncertainty propagated | departs | Topic 3 |
| P-21 | Calibration described | departs | Topic 4 |
| P-22 | Recovery, order, interferents | departs | Topic 4; G-01 |
| P-23 | Fit parameters reported | departs | Topic 3 |
| P-24 | Matched SIMS reference | departs | F-02, F-03 |

## Effect on verdicts

No verdict changed.
