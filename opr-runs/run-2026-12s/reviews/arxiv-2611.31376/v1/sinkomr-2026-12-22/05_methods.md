# Methods

## Topic 1: scanning SET compressibility

**What the paper does.** AC lock-in ratio of back-gate and sample-voltage responses, PID-held SET current, ~300 mK, two single-gated devices (p. 7).

**What standard practice requires.** A ratio measurement normalised by the gate capacitance, with its uncertainty [C-009].

**Assessment.** Sound in design: the maps are sharp and two devices agree. Gap: Cb, its error and any line cuts with a zero level are not given; with a single gate D/eps0 = -en/(2 eps0) varies across each map, which is not discussed.

**Claims affected.** C-01, D-03, D-07, F-02.

**What would close it.** State Cb and D(n); show line cuts.

## Topic 2: Hall-resistance hysteresis

**What the paper does.** Up and down field sweeps at 10 mK on one dual-gated device; difference maps at two D (Fig. 3).

**What standard practice requires.** Rate, temperature and relaxation tests to separate equilibrium first-order switching from long-lived induced currents [C-010], as temperature dependence was used in [C-002].

**Assessment.** Sound: large loops with sharp steps that depend systematically on density. Gap: none of sweep rate, settling time, repeats, temperature or remanence is given; colour scales saturate; traces are offset by unstated amounts.

**Claims affected.** D-01, D-02, D-03, D-04, E-04.

**What would close it.** Sweeps at several rates, relaxation at fixed field, temperature series, loop repeats and symmetrised contact configurations.

## Topic 3: processing of compressibility data

**What the paper does.** Integrates dmu/dn to mu, shifts traces with negative regions, zeroes negative dn/dmu (p. 7; Fig. 1f).

**What standard practice requires.** Unprocessed data beside processed, and a calculated spectrum for assignments [C-005].

**Assessment.** The steps are disclosed, which is sound. The energy axis is not quantitative and the d.c. comparison is not shown.

**Claims affected.** B-04, B-05.

**What would close it.** Plot unshifted mu(n, B) and overlay a calculated spectrum.

## Topic 4: modelling

**What the paper does.** Ten-band Hartree model at B = 0; three-manifold mean field at finite B (pp. 7-8).

**What standard practice requires.** Equations that reproduce the plots, stated fitting and sensitivity; [C-007] and [C-001] as comparators.

**Assessment.** Sound: parameters are listed and Hartree screening clearly improves on a linear potential. Gaps: the interaction sum as written cannot give negative compressibility at J = 0; the dmu/dn prefactor has an extra h/eB; parameter values differ from the cited source; no sensitivity scan; Fig. 2b colour scale hides the sign.

**Claims affected.** A-04, A-05, A-07, C-03, C-04, C-05, C-06.

**What would close it.** Correct equations, released code, parameter scan.

## Topic 5: consistency between the two experiments

**What the paper does.** Uses SET-derived level diagrams to read transport maps (pp. 4-5).

**What standard practice requires.** Comparison at matched conditions, shown on common axes.

**Assessment.** Gap: different devices, temperatures (300 against 10 mK) and D (about +8 to -65 mV/nm across the four 5.5 T transitions in the SET device against 0), and no overlay. A lower temperature alone should not remove a first-order transition seen at 300 mK, but the D mismatch can move levels.

**Claims affected.** D-03, D-07, E-05, F-02.

**What would close it.** A dual-gated compressibility or capacitance device, or transport on D1, and an overlay.

## Topic 6: replication and availability

**What the paper does.** Two compressibility devices, one transport device; data and code on request (pp. 6-7).

**What standard practice requires.** Public data and code for the main results.

**Assessment.** Compressibility replication is a strength. Transport is a single device; nothing is deposited.

**Claims affected.** E-04, F-01.

**What would close it.** A repository and a second transport device.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Code and analysis detail | departs | Topic 6; C-05 |
| P-3 | Consistent samples and values | complies | A-02, E-06 |
| P-4 | Recomputable numbers | departs | A-08, C-05 |
| P-5 | Figures match text | departs | C-04, C-06 |
| P-6 | Separate data for separate measurements | complies | A-03 (repeat is stated) |
| P-7 | Control with no effect | departs | D-04 |
| P-8 | Protection against expectation | not enough detail to tell | B-05, D-08 |
| P-9 | Alternatives tested | departs | C-03, D-04 |
| P-10 | Evidence for tier-3 claim | departs | F-01 |
| P-11 | Independent measurements | departs | D-03 |
| P-12 | Conclusions match results | departs | E-05, F-04 |
| P-13 | Values beyond limits | complies | none found |
| P-14 | Processing described | complies | Topic 3 |
| P-15 | Unprocessed data shown | departs | B-04 |
| P-16 | Robust to processing | not enough detail to tell | B-05 |
| P-17 | Devices and repeats stated | departs | Topic 6 |
| P-18 | Effect sizes with uncertainty | departs | D-02, E-04 |
| P-19 | Analysis choices disclosed | departs | E-01 |
| P-20 | Scatter fits measurement | complies | D-01 |
| P-21 | Uncertainties stated | departs | A-05 |
| P-22 | Uncertainties propagated | departs | B-04 |
| P-23 | Calibration described | departs | Topic 1 |
| P-24 | Compressibility made quantitative | not enough detail to tell | Topic 1 |
| P-25 | Line cuts with zero | departs | C-01 |
| P-26 | Sweep-rate or relaxation test | departs | D-04 |
| P-27 | Temperature dependence | departs | D-04 |
| P-28 | Matched conditions | departs | Topic 5 |
| P-29 | Model equations and sensitivity | departs | C-05 |
| P-30 | Source and fitting of parameters | departs | A-05, A-07 |

## Effect on verdicts

No verdict changed.
