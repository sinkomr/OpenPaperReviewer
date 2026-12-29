# Phase 5: Methods

## Topic 1: Precision bridge measurements

**What the paper does.** DCC on the three cyclic pairs at two currents, one CCC cross-check, six CCC sets on the 2R_H/3 output against three calibrated 100 Ω standards (Fig. 4, SM Sec. 1).

**What standard practice requires.** Calibrated references, Type A and Type B uncertainties.

**Assessment.** Sound for Type A, calibration route and cross-check. Gap: no Type B budget, no run-selection rule, unequal run numbers per pair, and SM Sec. 1 describes the DCC on the 8.60 kΩ output while Fig. 4(c) shows the 12.9 kΩ pairs.

**Claims affected.** B-05, D-03, D-06.

**What would close it.** A budget table and a run list.

## Topic 2: Longitudinal resistance

**What the paper does.** Nanovoltmeter ρxx of all six elements at 771 µA and 1.157 mA (SM Sec. 7).

**What standard practice requires.** ρxx at the working current, near 10 µΩ for nΩ/Ω work, and the s-parameter [C-002].

**Assessment.** All elements tested, which is thorough for showing no gross breakdown. Gap: other currents and a remounted chip; no s-parameter; no conversion factor stated; element 6 lacks a 9 T point at 771 µA.

**Claims affected.** D-07, A-03, A-04.

**What would close it.** ρxx at 38.7 and 77.5 µA in the same cooldown.

## Topic 3: The statistical criterion

**What the paper does.** Laplace prior on independent arm faults; prior volume within ε (Eqs. 1–8).

**What standard practice requires.** A probability statement about a fault needs a fault-occurrence model and conditioning on the data (unverified judgement, P-18).

**Assessment.** The algebra for square S is sound and the arithmetic reproduces. Gaps: the quantity is not a confidence of no fault; independence and μ are assumed; ε is defined two ways; the bound fails for N > n.

**Claims affected.** B-02 to B-07, C-03, C-04, C-06, D-03, D-08.

**What would close it.** A posterior or a coverage study with injected single and common faults.

## Topic 4: Controls

**What the paper does.** One chip, expected to be healthy.

**What standard practice requires.** A case the test should reject.

**Assessment.** Gap: none.

**Claims affected.** D-08, E-03, E-05.

**What would close it.** Drive one element into dissipation, or add a known series resistance to one arm, and apply the criterion.

## Topic 5: Assumed inputs for the design projections

**What the paper does.** Noise floors of 1, 10 and 100 nΩ/Ω per value range.

**What standard practice requires.** Achieved values for that bridge, resistance and voltage.

**Assessment.** Gap at 1 GΩ and 1 TΩ [C-007], [C-008].

**Claims affected.** C-03, C-04, C-07.

**What would close it.** DSB Allan-deviation data.

## Topic 6: Availability

**What the paper does.** Full worked calculations in the SM; no data statement.

**What standard practice requires.** Data for the plotted points.

**Assessment.** Calculations reproducible; measurement data not offered; Ref. [30] is a placeholder.

**Claims affected.** none.

**What would close it.** A data deposit with the bridge runs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | Φ reproducible | complies | C-02, D-03 |
| P-3 | uncertainties and budget | departs | Topic 1 |
| P-4 | calibrations described | complies | Topic 1 |
| P-5 | a failing case | departs | Topic 4 |
| P-6 | alternatives tested | departs | B-03, A-06 |
| P-7 | processing and exclusions | not enough detail to tell | Topic 1 |
| P-8 | evidence for 5σ | departs | D-08 |
| P-9 | conclusions match results | departs | E-05, D-08 |
| P-10 | text, figures, SM agree | departs | Topic 1; C-08 |
| P-11 | numbers recompute | complies | C-01, C-02; exception B-02 |
| P-12 | unit of replication | departs | one chip, D-08 |
| P-13 | scatter fits error bars | complies | Fig. 4(c,d) |
| P-14 | ρxx at working current | departs | Topic 2 |
| P-15 | s-parameter | departs | A-03 |
| P-16 | independent comparison | not enough detail to tell | D-09 (nominal comparison in Fig. 4(d) only) |
| P-17 | noise floors achieved | departs | C-07 |
| P-18 | conditioning of probability | departs | B-03 |

## Effect on verdicts

No verdict changed by the methods pass (Phase 7 changes are in 07_verification.md).
