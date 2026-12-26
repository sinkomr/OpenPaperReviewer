# Methods deep-dive

## Topic 1: Voltage comparison

**What the paper does.** Differential comparison at ±2 V with an SRI-6000 PJVS, 34420A nanovoltmeter, polarity reversal, ten trials (pp. 6, 10; ED Fig. 4).

**What standard practice requires.** A direct comparison with an independent array is the usual test; numbers of readings, operating margins and the conditions of each run are reported (unverified judgement).

**Assessment.** Sound in design. The ten trials are shown, the mean (-0.7 nV) and the standard error (2.5 nV) follow from them, and the budget uses the standard error. Gaps: the 2.5 nV is called a standard deviation; scatter between trials (7.9 nV) exceeds the plotted bars (about 3-5 nV, undefined); readings per trial and magnet state are not stated; no flat-spot data.

**Claims affected.** C-03, C-04, C-05, C-02.

**What would close it.** Magnet and QHR state per trial, definition of the bars, flat-spot curves.

## Topic 2: Resistance comparison

**What the paper does.** Indirect comparison with the national standard through a 100 Ω resistor and CCC at about 6 T, 3.8 K, microwaves on (pp. 6, 10-11; Table 2).

**What standard practice requires.** Longitudinal voltage on both sides, contact resistances and measurement current are checked and reported [C-006]; graphene-specific guidance covers contacts and conditions of quantization [C-007].

**Assessment.** The comparison itself is a strong end-to-end test at 1.4×10⁻⁸. Gap: none of the device checks is shown; no R_xy or R_xx data.

**Claims affected.** D-01, D-02, D-03.

**What would close it.** R_xy(B), R_xx on both sides at the working current, contact resistances, number of ratio readings.

## Topic 3: Current generation

**What the paper does.** PJVS across the QHR through CCC windings, 1:1 secondary read on a 10 kΩ resistor with a 3458A (pp. 7, 11; Table 3).

**What standard practice requires.** The generated current is compared with its calculated value and the deviation reported with its uncertainty [C-002].

**Assessment.** Gap. No measured value or deviation; the CCC is not described. The budget itself recombines to 6.5×10⁻⁸.

**Claims affected.** E-01, E-02, E-03, E-04.

**What would close it.** ΔI/I at one or more currents, CCC windings and location.

## Topic 4: Magnetic shielding

**What the paper does.** Four passive layers; static finite-element model; SQUID reading of the change on energizing (pp. 5-6, 9, ED Fig. 1).

**What standard practice requires.** A measured field at the protected position, or a functional test with the magnet off and on (unverified judgement).

**Assessment.** The design and simulation are clearly shown and the PJVS evidently worked. Gap: absolute field not measured, SQUID data not shown, material parameters not given, no off/on functional test.

**Claims affected.** B-02, B-03, B-04, F-03.

**What would close it.** Absolute field map, SQUID record, margins with magnet off and on.

## Topic 5: Cross-coupling controls

**What the paper does.** Operates both standards and reports agreement; reports a bias-margin loss; simulates microwave leakage (p. 5, ED Fig. 3).

**What standard practice requires.** Paired measurements with the suspected source off and on; a related system found microwave coupling into its resistance standard [C-001].

**Assessment.** Gap. No paired run for magnet, microwaves or heat. The resistance comparison was made with microwaves on (p. 6), which bounds their effect on R_xy at about its uncertainty.

**Claims affected.** B-05, B-06, B-07, F-02, F-03, F-04.

**What would close it.** A matrix of off/on measurements in one cooldown with a timeline.

## Topic 6: Availability and statistics

**What the paper does.** No data or code statement; combined uncertainties in quadrature.

**What standard practice requires.** Data behind headline numbers available; numbers of readings stated.

**Assessment.** Gap. Only the ten voltage points can be recovered, from a figure. Quadrature sums recompute to within rounding (2.59, 14.1, 6.54).

**Claims affected.** C-05, D-03, E-03.

**What would close it.** Deposit of the ratio, current and voltage readings.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 3, 6 |
| P-3 | Uncertainties with components | complies | Tables 1-3; C-05, D-03 |
| P-4 | Calibrations carried through | complies | Topics 1-3 |
| P-5 | Off/on controls | departs | Topic 5; F-02 |
| P-6 | Alternatives tested | departs | B-02, B-07 |
| P-7 | Processing described | complies | B-05 (smoothing stated) |
| P-8 | Evidence matches statements | departs | F-04, E-04 |
| P-9 | Internal agreement | departs | B-06, B-02 |
| P-10 | Numbers recompute | departs | B-04, C-04; budgets agree to rounding |
| P-11 | Numbers of readings | departs | Topics 1, 2 |
| P-12 | Scatter and error bars | not enough detail to tell | C-04 |
| P-13 | Flat spots shown | departs | C-02 |
| P-14 | QHR device checks | departs | D-01, D-02 |
| P-15 | Current against calculated value | departs | E-03 |
| P-16 | Microwave off/on on QHR | departs | B-05 |
| P-17 | Absolute field measured | departs | B-02 |

## Effect on verdicts

No verdict changed.
