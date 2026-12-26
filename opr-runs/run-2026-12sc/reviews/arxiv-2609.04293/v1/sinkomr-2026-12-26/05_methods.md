# Methods deep-dive

## Topic 1: RF–DC calorimetry and its noise floor

**What the paper does.** Holds the sample temperature with a heater and reads the RF loss as the drop in heater power (pp. 6, 13–14). The noise floor is computed from a 0.1 mK readout step and a 10 µA current step.

**What standard practice requires.** A resolution tied to the measured stability of the system; at HZB it was set by bath-temperature fluctuations [C-006].

**Assessment.** The method and the Rs expression are standard and clearly given. Gap: no measured heater or temperature noise, and the 95% definition (Eqs. 30–31) is not what FIG 20 plots.

**Claims affected.** E-07, E-04, E-02.

**What would close it.** RF-off time series of PDC at 2, 2.5 and 4 K, and FIG 20 recomputed with Eq. 24 including correlation between the two DC readings.

## Topic 2: Calibration of Qk and Bpk

**What the paper does.** Decay measurement, closed-form Qk (Eqs. 9–15, B1–B4), propagation to Bpk.

**What standard practice requires.** Power-meter, cable and reflection terms, as in [C-005].

**Assessment.** Sound algebra; Eqs. 12, 14 and 15 and Appendix B were re-derived and agree. The coupler adjustment addresses the large mode-2 term. Gaps: c2 and the gap inference carry no uncertainty; which coupler setting each dataset used is not stated.

**Claims affected.** E-01, E-02, E-06.

**What would close it.** A per-dataset table of β*, Qk, u(Qk), and a c1, c2 sensitivity to gap.

## Topic 3: Uncertainty budget and plotted error bars

**What the paper does.** Independent-input propagation (Sec. IV); Type A term defined in Eq. 8.

**What standard practice requires.** All terms that enter the result, correlations where readings share an instrument, and measured repeatability.

**Assessment.** Gap. The Type A term is never quantified; model terms and bias are absent [C-007]; plotted P1 bars are far smaller at low signal than Eq. 24 gives.

**Claims affected.** E-02, E-03, E-07, F-02.

**What would close it.** The formula used for each figure's bars, and repeated cooldowns.

## Topic 4: Validation, controls and reproducibility

**What the paper does.** Two samples; comparison of fitted gaps with different samples in other cavities.

**What standard practice requires.** A surface of known Rs, or the same surface measured twice or by two systems.

**Assessment.** Gap. FIG 13 and FIG 14 give P1 values 20–50% apart at about 10 mT. A gap comparison cannot test absolute calibration.

**Claims affected.** C-01, D-08, D-09, F-02.

**What would close it.** A repeat of P1 and a reference sample.

## Topic 5: Energy-gap fitting

**What the paper does.** Fits R0 with Eq. 6, fixes it, then fits Y against 1/T (pp. 8–9).

**What standard practice requires.** R0, fit ranges, data and covariance stated.

**Assessment.** Gap. R0 and ranges are not given; FIG 15b contains temperatures not in FIG 14. A free-R0 refit reproduces the Nb values and leaves the P1 ones much less constrained.

**Claims affected.** D-02, D-04, D-06, D-07, D-09.

**What would close it.** A table of the fitted points and parameters.

## Topic 6: Electromagnetic design

**What the paper does.** CST scans of eight dimensions against stated requirements (Sec. II).

**What standard practice requires.** Simulated mode frequencies checked on the built cavity.

**Assessment.** Sound as a design study; the requirements and results are tabulated. Gaps: no measured spectrum, and Δf differs from the earlier 8.5 MHz [C-001].

**Claims affected.** A-02, A-05.

**What would close it.** A measured transmission spectrum around each quadrupole mode.

## Topic 7: Availability

**What the paper does.** Data on request (p. 17).

**Assessment.** Gap: no deposited data, fit code or field maps.

**Claims affected.** D-04, D-07.

**What would close it.** Deposit the FIG 11–14 points with their settings.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 7 |
| P-2 | uncertainties with components | departs | E-06, D-07 |
| P-3 | model terms propagated | departs | Topic 3 |
| P-4 | calibrations described | not enough detail to tell | Topic 2, B-03 |
| P-5 | reference or cross-check | departs | Topic 4 |
| P-6 | fit choices stated | departs | Topic 5 |
| P-7 | conclusions match results | departs | C-07, F-02 |
| P-8 | numbers agree | departs | C-04, B-02, E-03 |
| P-9 | datasets consistent | departs | C-01 |
| P-10 | repeatability | departs | Topic 4 |
| P-11 | resolution from measured noise | departs | Topic 1 |
| P-12 | parasitic bias addressed | departs | Topic 3 |
| P-13 | decay-time uncertainty | complies | B-04, C-005 |
| P-14 | R0 reported and propagated | departs | Topic 5 |
| P-15 | measured mode spectrum | not enough detail to tell | Topic 6 |

## Effect on verdicts

No verdict changed.
