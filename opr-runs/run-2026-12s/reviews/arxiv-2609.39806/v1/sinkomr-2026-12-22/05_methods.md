# Phase 5: Methods deep-dive

## Topic 1: Zero-field µSR geometry and spectra

**What the paper does.** ZF spectra on one crystal in two spin orientations with three detector pairs (p. 3).

**What standard practice requires.** Two geometries to resolve field direction; calibrated asymmetries.

**Assessment.** Sound in design: the two orientations give a real test of field direction, and spectra at 10 and 190 K are directly shown. Gap: no weak-transverse-field calibration; half the asymmetry is a background of unstated origin.

**Claims affected.** C-03, C-09, D-07

**What would close it.** wTF calibration of asymmetry and magnetic volume fraction.

## Topic 2: Fitting model

**What the paper does.** Eq. 1 with fixed A1-A3 (Table II); B and λ free.

**What standard practice requires.** Goodness of fit, fixed-versus-free tests, correct units.

**Assessment.** Gap: no χ² or residuals; σ1 units; forward-backward fields scatter beyond errors.

**Claims affected.** D-01, D-02

**What would close it.** Global fit with χ²(T).

## Topic 3: Muon-site and dipole-field simulation

**What the paper does.** DFT sites (muFinder, CASTEP), MuESR dipole fields; damping and background set by hand (p. 4).

**What standard practice requires.** Contact hyperfine field in metals [C-009]; all candidate sites and structures.

**Assessment.** Gap: dipole only; moment rescaled by 4; site 3 and other stackings not simulated. Sound: the site-by-site comparison is shown openly, including unfavourable cases (Figs. 7, 8).

**Claims affected.** C-07, C-08, C-09

**What would close it.** Contact-field DFT and all-site simulation.

## Topic 4: Critical-exponent analysis

**What the paper does.** Power law fitted from 10 K to TC (Eq. 2).

**What standard practice requires.** Asymptotic-region data and window tests; universality values [C-008].

**Assessment.** Gap: full-range fit; reviewer refit gives β from 0.29 (all data) to 0.35 (near TC), with statistical errors of about 0.01-0.02 and a strong dependence on TC.

**Points used in the reviewer refit** (T in K, B in G; SR up-down, n = 29, digitised in Phase 7; marker overlaps read by eye): (10, 1356), (20, 1419), (30, 1350), (40, 1466), (50, 1293), (60, 1295), (70, 1317), (80, 1329), (90, 1167), (100, 1277), (110, 1263), (120, 1237), (130, 1014), (140, 1076), (150, 1117), (155, 1114), (160, 996), (165, 953), (170, 953), (175, 871), (180, 857), (190, 757), (200, 596), (201.5, 582), (203, 550), (206.6, 446), (208.3, 378), (210, 258), (211, 115).

**Claims affected.** D-04, F-02

**What would close it.** Dense data near TC, or modified Arrott analysis.

## Topic 5: Magnetometry

**What the paper does.** One field (100 Oe), ZFCW and FCC.

**What standard practice requires.** Saturation moment, ac susceptibility and derivative when transitions are discussed.

**Assessment.** Gap: no M(H), no ac data, dM/dT not shown. The ZFCW/FCC pair itself is sound and informative.

**Claims affected.** B-01, B-02, C-07, E-05, E-06

**What would close it.** M(H) and ac susceptibility on the same crystal.

## Topic 6: Sample and availability

**What the paper does.** One CVT crystal; data DOI is "XXX".

**What standard practice requires.** Composition check and deposited data.

**Assessment.** Gap: no composition analysis, no replication, no data or code yet.

**Claims affected.** A-01, B-04

**What would close it.** Deposit data; report composition.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data deposited | departs | Topic 6 |
| P-2 | analysis repeatable | departs | Topic 2 |
| P-3 | uncertainties justified | departs | D-02, D-04 |
| P-4 | assumptions propagated | departs | C-07 |
| P-5 | calibration described | departs | Topic 1 |
| P-6 | null or control | not enough detail to tell | Topic 1 |
| P-7 | alternatives measured | departs | E-05 |
| P-8 | processing and raw data | departs | D-01 |
| P-9 | robust to choices | departs | D-04 |
| P-10 | evidence matches claim | departs | F-02 |
| P-11 | independent evidence | complies | D-07 |
| P-12 | values comparable | departs | C-07 |
| P-13 | internal consistency | departs | B-02, C-04, E-03 |
| P-14 | separate data distinct | complies | Fig. 3, Fig. 6 |
| P-15 | samples and choices | departs | Topic 6 |
| P-16 | scatter fits errors | departs | D-02 |
| P-17 | asymptotic fit window | departs | D-04 |
| P-18 | excludes XY, Heisenberg | departs | F-02 |
| P-19 | contact field | departs | C-07 |
| P-20 | all sites and structures | departs | C-08, C-09 |
| P-21 | sample fraction calibrated | departs | Topic 1 |

## Effect on verdicts

No verdict changed.
