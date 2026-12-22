# Phase 5: Methods

## Topic 1: Hall measurement and density calibration

**What the paper does.** AC Hall at VDS = 0.1 V; linear fit of 6 K ns above 2.0 V gives Cox; extrapolation to VMIT (S4).

**What standard practice requires.** Stated field range, Hall-slope uncertainties and a criterion for reliability; percolation studies have used Hall-calibrated densities near threshold with free fits [C-003].

**Assessment.** Sound: the on-state linearity of ns(Vg) and the 8 % agreement with geometric capacitance. Gap: field, error bars, reliability criterion and contact layout are not stated; no density is measured near onset.

**Claims affected.** B-02, B-08, E-02.

**What would close it.** Hall data with uncertainties and field range; capacitance-voltage through the onset.

## Topic 2: Activation-energy analysis

**What the paper does.** Linear ln σ versus 1/T over 135-285 K, Vg 0.8-1.4 V (S3).

**What standard practice requires.** A window where Ea exceeds kT and a comparison with other temperature laws (unverified judgement, P-19).

**Assessment.** Gap: Ea is at or below kT, ln σ changes by less than 1, a common dip near 190 K is not explained, and data below 135 K are excluded. The window is stated openly.

**Claims affected.** C-02, C-03, C-04, E-04.

**What would close it.** Window-dependence of Ea(Vg) and of its zero; alternative forms; full-range data.

## Topic 3: Percolation scaling

**What the paper does.** nc scanned between 0.90 ns,min and 0.99 ns,max, maximizing R^2, window ns - nc < 10^13 cm^-2 (S5).

**What standard practice requires.** Near-threshold fit, threshold and exponent free with uncertainties [C-001]; comparison with t = 1.310 [C-002].

**Assessment.** The reported 1.31 agrees with that value, but it follows the scan floor. Gap. Sound: the scan procedure and window are disclosed, and the numbers reproduce from the plotted data. The fitted nc is the scan floor. Refit of the Fig. 4(b) points (window ns - nc < 10^13 cm^-2):

| nc (10^12 cm^-2) | t | R^2 |
|---|---|---|
| 3.90 | 2.15 | 0.995 |
| 4.33 | 1.94 | 0.997 |
| 4.95 | 1.63 | 0.998 |
| 5.57 (reported) | 1.31 | 0.992 |
| 5.94 | 1.05 | 0.966 |
| 6.12 | 0.83 | 0.903 |

The R^2 maximum is near nc = 4.8 x 10^12, t about 1.7. The points are vector marker centres from the PDF; reading error is negligible compared with these differences.

**Claims affected.** D-01 to D-07, E-01.

**What would close it.** Unconstrained near-threshold fits with covariance.

## Topic 4: Threshold-voltage definitions

**What the paper does.** Constant current (1 nA) and linear extrapolation, both shown (S1).

**What standard practice requires.** Conclusions checked against each definition.

**Assessment.** Sound: both are shown. Gap: the extrapolated values exceed VMIT, which the text does not note.

**Claims affected.** A-05, A-06, E-06.

**What would close it.** Restate the hierarchy with its definition.

## Topic 5: Controls, alternatives and devices

**What the paper does.** One main device and three others (S6); no control expected to lack percolation, no dielectric or channel variation.

**What standard practice requires.** A comparison that separates the claimed cause from others (checklist card C-CONTROLS).

**Assessment.** Gap for the mechanism and dielectric claims. Sound: replication of the two main trends on further devices is shown.

**Claims affected.** E-01, E-03, F-01, F-02, F-03.

**What would close it.** Dielectric and channel-quality series; data for the tabulated barriers.

## Topic 6: Availability and reporting

**What the paper does.** No data or code statement; no methods section on fabrication, magnet, geometry or gate sweep protocol.

**What standard practice requires.** Enough detail to repeat (checklist card C-AVAILABILITY).

**Assessment.** Gap: hysteresis and sweep protocol matter for a paper attributing shifts to trapping.

**Claims affected.** A-01, A-04.

**What would close it.** A methods section and deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | analysis repeatable | complies | Topic 3 |
| P-3 | uncertainties on headline values | departs | B-08, D-01 |
| P-4 | Hall and capacitance calibration | not enough detail to tell | Topic 1 |
| P-5 | control without percolation | departs | Topic 5 |
| P-6 | alternatives tested | departs | E-01, B-04 |
| P-7 | processing described | complies | Topics 2, 3 |
| P-8 | robust to analysis choices | departs | Topics 3, 4 |
| P-9 | evidence proportionate | departs | E-01, E-02 |
| P-10 | independent lines of evidence | departs | D-03, E-01 |
| P-11 | consistent values | departs | F-02; R^2 0.993 vs 0.992 |
| P-12 | numbers recomputable | complies | B-08, D-01 |
| P-13 | figures match text | departs | B-02, F-03 |
| P-14 | separate data | complies | Fig. S5(a) replots Fig. 4(b), as its labels indicate |
| P-15 | device numbers shown | departs | F-03 |
| P-16 | choices disclosed, scatter | departs | D-04 |
| P-17 | free fit, no bound | departs | D-04 |
| P-18 | correct exponent | departs | D-02 |
| P-19 | activated law testable | departs | C-04 |
| P-20 | Hall near transition | departs | E-02 |

## Effect on verdicts

No verdict changed.
