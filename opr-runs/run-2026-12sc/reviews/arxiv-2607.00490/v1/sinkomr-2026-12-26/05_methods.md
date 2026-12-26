# Phase 5: Methods deep-dive

## Topic 1: Completeness and correctness of the model equations
**What the paper does.** Eqs. (1)-(31): conformal-mapping capacitances, a four-port coupled section, two terminations.
**What standard practice requires.** An independent implementation should give the same numbers; CPW formulas should reduce to standard limits [C-004]; coupled lines with unequal mode velocities need both [C-002].
**Assessment.** Gap. Eq. (2) has one electrical length, Eq. (16) lacks (ε_r - 1), Eq. (23) lacks a factor 2, and the port labels conflict. With these four changes the model reproduces the paper.
**Claims affected.** A-01 to A-05.
**What would close it.** Corrected equations and released code.

**Recomputation (standard-library Python written for this review).** ε_r = 11.45, w = 10, g = 9 µm, h_s = 10, h_b = 525 µm, l_c = 400, l_s = 578.5 µm, stubs w = 80, g = 5.5, l = 267 µm; feed line on matrix ports 1 and 4; f_r = minimum of |S'21|, Q from the half-power width (lossless, so Q_l = Q_c).

| Res. | f_r recomputed / Table II (GHz) | Q_c, one θ | Q_c, θ_e and θ_o | Q_c, Table II (×10³) |
|---|---|---|---|---|
| 1 | 7.991 / 8.01 | 9.0 | 17.0 | 17.1 |
| 2 | 7.594 / 7.61 | 15.8 | 30.6 | 30.7 |
| 3 | 7.193 / 7.21 | 25.3 | 50.4 | 50.7 |
| 4 | 6.797 / 6.81 | 38.7 | 79.3 | 79.8 |
| 5 | 6.398 / 6.41 | 57.7 | 121.1 | 122.1 |
| 6 | 6.206 / 6.16 | 14.6 | 29.8 | 30.7 |
| 7 | 5.960 / 5.92 | 25.0 | 52.6 | 54.1 |
| 8 | 5.706 / 5.67 | 39.4 | 84.5 | 86.9 |
| 9 | 5.451 / 5.42 | 59.1 | 129.3 | 132.9 |
| 10 | 5.188 / 5.16 | 86.5 | 192.1 | 197.3 |

The pad-resonator f_r offset (28-46 MHz) is unexplained.

## Topic 2: Comparison with full-wave simulation
**What the paper does.** Q2D for impedances (Fig. 6), HFSS for f_r and Q_c (Fig. 7, Table II).
**What standard practice requires.** Stated mesh, convergence and boundary conditions; stated maxima that match the tables.
**Assessment.** Sound in design: the t = 0 control in Fig. 6(c) isolates thickness. Gap: HFSS settings are not given, and three quoted bounds are exceeded by the plotted or tabulated data.
**Claims affected.** B-02, B-03, C-02, C-04, C-09.
**What would close it.** Tabulated values and HFSS convergence.

## Topic 3: Cryogenic measurement and fit
**What the paper does.** One chip at about 20 mK; complex notch fit with asymmetry phase (Eq. 38).
**What standard practice requires.** Complex coupling Q for asymmetric lines [C-005], [C-006]; uncertainties; raw data.
**Assessment.** The fit form is sound, and raw data with fit are shown for Res. 6 (Fig. 10). Gap: no uncertainties, Q_i or Q_l; one chip; the 7.6 GHz feature is not investigated.
**Claims affected.** D-03, D-05.
**What would close it.** All ten fits with uncertainties, a second cooldown or package.

## Topic 4: Spacing, kinetic inductance and other unmodelled effects
**What the paper does.** Maps h_s from edge SEM (Fig. 12a), sweeps h_s for Res. 6, estimates L_k separately.
**What standard practice requires.** Use measured h_s per resonator and include L_k before comparing with cryogenic data [C-001], [C-003].
**Assessment.** Gap: both are estimated but neither enters Figs. 11 or Table II; the comparison therefore mixes model error with two known systematic effects.
**Claims affected.** D-04, D-07, D-11, D-12.
**What would close it.** Predictions at local h_s with L_k, with residuals per resonator.

## Topic 5: Coverage of the validation
**What the paper does.** Varies d with l_o, and pad presence; l_c and l_s fixed.
**Assessment.** Gap: one stack-up, one coupler length and position; d and l_o confounded in experiment.
**Claims affected.** D-02, E-04, A-07.
**What would close it.** Orthogonal sweeps; one planar and one broadside case.

## Topic 6: Availability
**What the paper does.** No data or code statement. ε_r is taken from [23] [C-011]; the abstract of [23] does not print the value.
**Assessment.** Gap.
**Claims affected.** A-01.
**What would close it.** Code, simulation project files, fitted data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | reimplementable model | departs | A-01; Topic 1 |
| P-3 | uncertainties stated | departs | D-05; Topic 3 |
| P-4 | uncertainties propagated | departs | D-08, D-09; Topic 4 |
| P-5 | isolating model error | complies for FEM, departs for experiment | B-04; Topic 4 |
| P-6 | alternatives tested | departs | C-08, D-11 |
| P-7 | raw data and fit | complies (one resonator) | Topic 3 |
| P-8 | conclusions match results | departs | C-04, E-04 |
| P-9 | independent lines of support | complies | Figs. 6, 7, 11 |
| P-10 | numbers consistent | departs | B-02, B-03, D-06, D-10, D-13 |
| P-11 | number of samples | departs (chips and cooldowns not stated) | Topic 3 |
| P-12 | CPW limit check | departs | A-03, A-04 |
| P-13 | mode velocities | departs | A-02 |
| P-14 | complex coupling Q | complies | Topic 3 |
| P-15 | spacing per resonator | departs | D-11; Topic 4 |
| P-16 | kinetic inductance before comparison | departs | D-07; Topic 4 |

## Effect on verdicts

No verdict changed.
