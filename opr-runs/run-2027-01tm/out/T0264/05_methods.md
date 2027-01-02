# Phase 5: Methods deep-dive

## Topic 1: Magnetization scale and consistency between figures

**What the paper does.** Quotes M in emu/g in Fig. 2 and builds all later analysis on it. No sample mass, uncertainty or demagnetization statement.

**What standard practice requires.** One stated mass normalization, and agreement between M(T) and M(H) at the same field and temperature.

**Assessment.** Gap. Fig. 2(a) at 20 kOe is about four times Fig. 2(b) at 2 T (3.6 against 0.85 emu/g at 2 K; 9.0 against 2.3 near 24 K). Neither matches the single-crystal values of Yan et al. [C-001]. The MnBi4Te7 panels (d) and (e) agree with each other (about 8.5 emu/g at 2 K, 3 T).

**Claims affected.** B-05, F-05, C-05, C-08.

**What would close it.** Raw moments, masses, and one replot of all panels.

## Topic 2: Critical analysis of an antiferromagnet

**What the paper does.** Applies Arrott-Noakes plots to uniform magnetization, and reads Ms and inverse initial susceptibility from high-field extrapolations (sec. 3.2).

**What standard practice requires.** The Arrott-Noakes form needs the field that couples to the order parameter. For an antiferromagnet that is the staggered field; the uniform susceptibility stays finite at TN [C-005]. Neutron order-parameter fits are the usual route [C-001, C-002, C-003].

**Assessment.** Gap. No argument is given for why the method applies. Fit windows in field and reduced temperature, iterations, delta and the Widom check are absent. The exponents of MnBi2Te4 agree with one another across panels to a few percent, which shows internal arithmetic consistency only.

**Claims affected.** C-03, C-05, C-07, C-11, D-01, D-05.

**What would close it.** A stated justification with windows, or a staggered-order measurement.

## Topic 3: Traceability of the plotted analysis

**What the paper does.** Figs. 3(c), 4(b), 5(b), 6(a, b) plot transformed data.

**What standard practice requires.** Each plotted point follows from the isotherms by the stated transformation.

**Assessment.** Gap for Figs. 3(c), 4(b) and 6(a). 3(c) needs M up to 27 emu/g and fields of hundreds of tesla; 4(b) needs M near 40 emu/g at 1 T; 6(a) appears mislabelled by a factor of 10 against 6(b). Fig. 5(b) and Fig. 6(b) pass the same checks.

**Claims affected.** C-04, C-08, D-04.

**What would close it.** Data files and scripts for each figure.

## Topic 4: Magnetocaloric calculation

**What the paper does.** Discrete Maxwell sum (Eq. (15)), then a temperature derivative (Eq. (16)), with spline curves in Fig. 7(b).

**What standard practice requires.** Check the integral identity of Eq. (14) against the isotherms; treat first-order regions with care [C-009]; propagate noise into derivatives.

**Assessment.** Gap for MnBi2Te4 magnitude (four times the bound from Fig. 2(b)) and for both heat-capacity panels. Sound for the signs of the entropy change of both compounds and, to about 20%, for the MnBi4Te7 magnitude up to 30 K.

**Claims affected.** F-01, F-02, F-05, F-06, F-08, F-10, F-11.

**What would close it.** Recalculation from the raw isotherms, including the source of data above 30 K.

## Topic 5: Exchange-range inference

**What the paper does.** Inverts the long-range expansion for gamma (Eq. (12)).

**What standard practice requires.** Show that gamma differs from the short-range value by more than its uncertainty and use an interaction form suited to a layered Ising magnet.

**Assessment.** Gap. The short-range 3D Ising gamma = 1.237 maps to sigma = 1.90, the same as the claimed 1.88 [C-006].

**Claims affected.** E-01 to E-04.

**What would close it.** Exchange constants from inelastic neutron scattering.

## Topic 6: Samples, replication, uncertainty and availability

**What the paper does.** One compound pair; STM described; XRD and EDX stated.

**What standard practice requires.** Number of crystals, composition, uncertainties on headline numbers, data and supplement available.

**Assessment.** STM work is sound. Gaps: no crystal count, composition data, data statement or supplement; uncertainties only on MnBi2Te4 exponents, apparently fit errors.

**Claims affected.** A-01, C-01, C-06, D-02, D-03.

**What would close it.** Supplement, data deposit, composition table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | supplement available | departs | C-01, C-06, D-03 |
| P-3 | values and units agree | departs | B-05, D-06, F-03, F-07 |
| P-4 | derived numbers recompute | departs | C-04, F-05, F-10, F-11 |
| P-5 | figures match text | departs | Topic 3; F-04 |
| P-6 | null or control comparison | not enough detail to tell | Topics 2, 4 |
| P-7 | alternatives tested | departs | D-05, F-09 |
| P-8 | evidence proportionate | departs | C-11, E-04 |
| P-9 | independent lines | departs | Topic 5 |
| P-10 | conclusions match results | departs | E-04, G-02 |
| P-11 | values beyond limits | departs | C-04, C-08 |
| P-12 | processing described | departs | Topics 2, 4 |
| P-13 | raw data shown | complies for M(H); departs for fits | Topic 3 |
| P-14 | robustness to choices | departs | C-03, D-04 |
| P-15 | sample number | not enough detail to tell | Topic 6 |
| P-16 | effects with uncertainty | departs | D-02, E-03 |
| P-17 | analysis choices disclosed | departs | Topic 2 |
| P-18 | scatter fits noise | not enough detail to tell (Fig. 3(c) points lie on lines with no visible scatter) | C-04 |
| P-19 | uncertainties propagated | departs | C-05, C-06 |
| P-20 | calibration and mass | departs | Topic 1 |
| P-21 | order parameter appropriate | departs | Topic 2 |
| P-22 | windows, delta, Widom | departs | C-07 |
| P-23 | long-range vs short-range | departs | Topic 5 |
| P-24 | Maxwell at first order | not enough detail to tell | F-01 |
| P-25 | integral identity | departs for MnBi2Te4; complies for MnBi4Te7 | Topic 4 |

## Effect on verdicts

No verdict changed.
