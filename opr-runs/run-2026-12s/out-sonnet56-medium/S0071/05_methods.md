# Methods deep-dive

## Topic 1: Transient XUV measurement

**What the paper does.** Broadband HHG probe over both edges, 10 degree grazing reflection, edge-pixel referencing (SI Note 2).

**What standard practice requires.** Stated time resolution, time zero, energy calibration, scan count and noise floor; see the review of the technique [C-014].

**Assessment.** Sound: simultaneous coverage of two elements with referencing, and clear signals of order 1e-4 to 1e-3. Gap: scans, repeats, time zero, instrument response, energy calibration and error bars are not given.

**Claims affected.** A-05, E-01, E-04

**What would close it.** Report scan count, per-pixel noise, cross-correlation and calibration lines.

## Topic 2: Pump fluence, heating and damage

**What the paper does.** About 9 mJ/cm2 at 400 nm, stated 4.1e21 cm-3, 1 kHz (p.4, SI p.16). One fluence.

**What standard practice requires.** Fluence dependence and an estimate of heating; heat-induced shifts are separated from carrier signals in some XUV work [C-014].

**Assessment.** Gap. Estimate (calculation): energy density = 4.1e27 m-3 x 4.97e-19 J = 2.0e9 J/m3. Heat capacity (Dulong-Petit, 16 atoms in 2.97e-28 m3) = 2.2e6 J/m3/K. If only the excess over a 1.58 eV gap (49%) heats the lattice, the rise is about 440 K; if all 3.1 eV does, about 900 K. This assumes the stated density, no transport out of the probed depth and a classical heat capacity; it scales linearly with density. About 1.2 pairs per cluster are excited.

**Claims affected.** A-04, B-01, B-07, B-10, D-03, E-05

**What would close it.** Fluence series, static spectra before and after, lattice-temperature estimate.

## Topic 3: BSE state-filling model

**What the paper does.** OCEAN core-level calculations with cutoffs E_h, E_e; four values each, chosen by eye (SI Note 4).

**What standard practice requires.** Ground-state benchmark, quantitative fit of parameters, stated limits of the model.

**Assessment.** Sound: the paper states that the model ignores carrier density and uses it for peak positions and relative intensities. Gap: the Se ground state disagrees (A-03); excited-state line shapes miss the early Re maximum (B-03); no residuals; lattice and screening changes absent.

**Claims affected.** A-03, B-03, B-05, C-03, C-06

**What would close it.** Residual-based fit with an energy offset, after fixing the ground state.

## Topic 4: SVD decomposition

**What the paper does.** Three components; 1 labelled holes, 2+3 averaged and labelled gap renormalization and electrons (SI Note 3).

**What standard practice requires.** A model that fixes the rotation before components are read as species (C-013, unverified judgement), with residuals and singular values.

**Assessment.** Gap. The components are mathematical; component 1 has a fixed shape and contains both signs. No singular values or residual map. Reconstruction looks offset from the data at late times (B-09).

**Claims affected.** B-08, B-09, B-10, F-01

**What would close it.** Target analysis with a stated kinetic model.

## Topic 5: Kinetic fits and phonon analysis

**What the paper does.** Fits in Figs. 2d, 3d; sine fit and FFT in Fig. 4.

**What standard practice requires.** Stated function, uncertainties, resolution of the transform, noise test.

**Assessment.** Gap. The period in Fig. 4a is about 0.55 ps, not 270 fs. Re-analysis of digitized points: best sine 1.84 THz (R^2 0.56), 3.6 THz R^2 0.04; transform bin width about 0.5 THz. Digitization error is small compared with this factor of two.

**Claims affected.** E-02, E-03, E-04, B-06, C-04

**What would close it.** Release data and code; show repeats.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for main figures in a repository or a statement why not.

**Assessment.** Gap. The questions above could be settled from the arrays.

**Claims affected.** all

**What would close it.** Deposit ΔOD arrays and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis reproducibility | departs | Topic 4, 6 |
| P-3 | stated uncertainties | departs | B-06, Topic 5 |
| P-4 | propagated uncertainty | departs | C-06 |
| P-5 | calibration and time zero | departs | Topic 1 |
| P-6 | null or fluence control | departs | Topic 2 |
| P-7 | alternatives tested | departs | D-03, E-05 |
| P-8 | processing described | departs | Topic 4, 5 |
| P-9 | raw data shown | departs | Topic 4 |
| P-10 | robustness to choices | departs | B-08, C-03 |
| P-11 | strength of evidence | departs | D-01, D-03 |
| P-12 | independent lines | departs | D-01 |
| P-13 | conclusions match results | departs | D-06, E-07 |
| P-14 | values against limits | not enough detail to tell | A-04, Topic 2 |
| P-15 | consistent values | departs | B-04, D-05 |
| P-16 | recomputable numbers | departs | E-02 |
| P-17 | figures match text | departs | A-03, B-03 |
| P-18 | separate panels differ | complies | Figs. 2, 3 show different data |
| P-19 | sample and scan numbers | departs | Topic 1 |
| P-20 | effects against noise | departs | E-01 |
| P-21 | analysis choices disclosed | departs | Topic 5 |
| P-22 | scatter fits noise | not enough detail to tell | E-01 |
| P-23 | spin-orbit partner consistency | departs | C-02 |
| P-24 | ground-state benchmark | departs | A-03 |
| P-25 | heating and damage | departs | Topic 2 |
| P-26 | SVD not species | departs | B-08 |
| P-27 | phonon peak significance | departs | E-01, E-02 |
| P-28 | time-zero and phase | departs | E-04 |

## Effect on verdicts

No verdict changed.
