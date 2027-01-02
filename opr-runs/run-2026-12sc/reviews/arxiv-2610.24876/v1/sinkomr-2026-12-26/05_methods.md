# Phase 5: Methods deep-dive

## Topic 1: Uniform-tube and tube-cell thermometry

**What the paper does.** Cernox surface thermometers, arrival at T_w = 4.7 K, venting from 100 kPa (pp. 3-4).

**What standard practice requires.** Repeat runs and a stated experimental uncertainty [C-009]; for arrival times, also the sensor response.

**Assessment.** Gap: one run each, no uncertainty, no thermometer calibration or mounting check. The sharp rise of the traces makes the 4.7 K crossing insensitive to the exact threshold in the uniform tube (Fig. 1c), which is sound practice. Differences of 20-60 ms between neighbouring cell sensors carry the multidimensional reading.

**Claims affected.** B-01, B-03, B-04, B-05.

**What would close it.** Repeat runs, a sensor-swap at the side wall, measured traces overlaid for the tube-cell.

## Topic 2: Model calibration and validation

**What the paper does.** Fits h = 1.3 on the uniform tube, then keeps it for the tube-cell (pp. 3-4). The second step is an out-of-sample test with unchanged h, which is sound.

**What standard practice requires.** Calibration kept apart from validation, quantified comparison, and validation in the regime of use [C-009].

**Assessment.** Gap: the comparison is on arrival times only, in a 25.4 mm single-cell tube at 18 g/s [C-003] and about 0.5 s, against a 70 mm nine-cell cavity at about 44-442 g/s and 12-193 ms (mass flow per bore area overlaps). No shock, pressure or frost observable is compared.

**Claims affected.** A-02, B-02, B-06, D-05, D-07.

**What would close it.** A larger-bore or multicell run with pressure transducers; a stated objective function for h.

## Topic 3: Numerics, boundary conditions and physics choices

**What the paper does.** 2D axisymmetric RANS k-epsilon in Fluent, Hertz-Knudsen wall sink, dt = 1e-6 s, three meshes (pp. 2, 10-11). The energy balances and Eq. (12) check algebraically.

**What standard practice requires.** Grid and time-step convergence for the reported quantities [C-009].

**Assessment.** Gap: only integrated mass flow at two irises is compared, in an unsupplied figure; nothing for t_trav, x_MD or D_MD, whose plotted steps suggest mesh quantisation. Unstated: initial pressure, frost density, beam-tube diameter, inlet shape for L_A < 1. A continuum model for the rarefied precursor is doubtful. The 2.5 mm copper wall conflicts with 1.25 mm for this apparatus [C-004].

**Claims affected.** A-07, A-08, C-04, E-02, E-04.

**What would close it.** Table S1, Fig. S4 extended to the claimed quantities, a mass balance.

## Topic 4: Extraction of front, traversal time and Mach disk

**What the paper does.** Downstream-most crossing of m-dot = 0.001 kg/s every 1 mm; x_MD from the shock on the axis, D_MD from the triple point (p. 11). The definitions are stated clearly, which is sound.

**What standard practice requires.** Show that results survive reasonable changes of threshold.

**Assessment.** Gap: a fixed absolute threshold is a different fraction of inflow for each run; the precursor meets it at the exit near 1 ms and the rule that excludes this is unstated; m-dot has unexplained minima at irises.

**Claims affected.** C-05, D-01, D-05, D-06, E-04.

**What would close it.** Two further thresholds, one proportional to inflow, and the exclusion rule.

## Topic 5: Availability

**What the paper does.** Data and code on request (p. 11); Table S1, Figs. S1-S4 and two videos referred to but not supplied.

**What standard practice requires.** Deposited data and accessible supplement.

**Assessment.** Gap.

**Claims affected.** A-08, C-02.

**What would close it.** Posting the supplement as ancillary files and depositing case files and arrival times.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 5 |
| P-2 | code and model detail | departs | Topics 3, 5 |
| P-3 | uncertainties on values | departs | Topic 1; B-01 |
| P-4 | uncertainty on fit | departs | D-04 |
| P-5 | instrument calibration | not enough detail to tell | Topic 1 |
| P-6 | control where effect absent | departs | D-03, E-03 |
| P-7 | alternatives tested | departs | D-01, D-03, E-05 |
| P-8 | processing steps stated | complies | Topic 4 |
| P-9 | robustness to thresholds | departs | D-05 |
| P-10 | conclusions match results | departs | D-07, F-01 |
| P-11 | values agree everywhere | departs | A-07, B-05, C-01, E-01 |
| P-12 | derived numbers recompute | complies | D-04 (fit); C-04 |
| P-13 | legends identify series | departs | B-05 |
| P-14 | number of runs stated | departs | Topic 1 |
| P-15 | fitting choices disclosed | departs | B-02, D-04 |
| P-16 | calibration against validation | departs | B-02 |
| P-17 | validation covers prediction | departs | A-02 |
| P-18 | grid and time-step error | not enough detail to tell | A-08, E-04 |
| P-19 | mass conservation | not enough detail to tell | C-04, C-05 |
| P-20 | arrival criterion and response | not enough detail to tell | Topic 1 |

## Effect on verdicts

No verdict changed.
