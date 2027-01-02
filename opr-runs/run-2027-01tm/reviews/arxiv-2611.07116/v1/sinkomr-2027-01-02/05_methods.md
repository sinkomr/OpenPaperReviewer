# Methods deep-dive

## Topic 1: second-harmonic measurement and extraction of gamma

**What the paper does.** Lock-in R1w and R2w, field in plane and perpendicular to the current; gamma from antisymmetrized field slope, R^2 >= 0.99 (pp. 4-5).

**What standard practice requires.** Angle and field-parity checks, current-linearity and heating checks, stated geometry and phase [C-002], [C-001].

**Assessment.** Sound: angle dependence and field-odd linearity are shown for Sample #1 (Figs. 1d, 1e). Gap: no Hall-bar width, current for Figs. 2-4, frequency, current-linearity test or phase check. Figs. 1d, 1e and 1f do not reconcile in magnitude (B-02).

**Claims affected.** B-02, and every absolute gamma.

**What would close it.** Tabulated raw values at stated current and geometry; R2w against I.

## Topic 2: "maximum gamma" as the compared quantity

**What the paper does.** Plots the largest fitted gamma above TBKT (Fig. 4a caption), then multiplies by (T - TBKT)^1.5 (Fig. 4b).

**What standard practice requires.** Since gamma diverges as (T - TBKT)^-1.5 near TBKT [C-004], compare at a common T - TBKT or compare fitted prefactors over a window where the law holds.

**Assessment.** Gap. The maximum depends on signal-to-noise and temperature step. Fig. 4b partly corrects this, but for Sample #3 the law does not hold (flat gamma at 5 to 6.5 K), and in Fig. 1g the data fall below the fit above about 12.3 K.

**Claims affected.** E-01, E-03, F-04.

**What would close it.** Prefactors with uncertainties, fit windows shown.

## Topic 3: BKT and Aslamazov-Larkin fits

**What the paper does.** TBKT from Halperin-Nelson, Tc,m from Aslamazov-Larkin (p. 4).

**What standard practice requires.** Stated windows and uncertainties, ideally a second criterion such as the I-V exponent [C-003].

**Assessment.** Sound for the visual quality of Halperin-Nelson curves in Figs. 1f, 2a, 2c, 2e; gap: no Aslamazov-Larkin fit in the paper, no windows or errors. ΔT is the difference of two model fits, and TBKT of a long-tailed film (Sample #3) is poorly constrained.

**Claims affected.** B-01, B-04, E-01.

**What would close it.** Fit plots and parameter tables for all films.

## Topic 4: literature compilation

**What the paper does.** Adds films from [18], [19], [23] to Fig. 4.

**What standard practice requires.** Same definition, normalisation and selection rule; each point traceable.

**Assessment.** Gap: currents differ (200, 500, 600 uA) [C-001], [C-002], [C-003]; one [19] maximum is absent; a CrTe2-capped structure is labelled ZrTe2/FeTe.

**Claims affected.** D-05, E-02, E-05, G-01.

**What would close it.** A source table for every literature point.

## Topic 5: samples, controls and replication

**What the paper does.** A composition series, three SnTe films of different quality, four FeTe films (pp. 4-8).

**Assessment.** Sound: a broad set of films and a bare-FeTe control compared at similar ΔT. Gap: one film per composition; disorder not measured; flux ratio varies with ΔT; the FeTe control does not isolate inversion breaking.

**Claims affected.** C-03, D-02, F-03.

**What would close it.** Replicates; controlled disorder; a symmetric-structure control.

## Topic 6: model and fit

**What the paper does.** GL model with white-noise disorder; Eq. (4) overlaid (pp. 9-10).

**Assessment.** Gap: derivation unavailable; parameters apparently adjusted without uncertainties or goodness of fit; curve departs from Eq. (4) at large ΔT; units of alpha wrong as printed; curve extends below ΔT_clean.

**Claims affected.** F-01, F-04, F-05.

**What would close it.** Derivation, fit procedure and code.

## Topic 7: availability

**Assessment.** Gap: Supplemental Material is a placeholder and the data DOI is not registered [C-012].

**Claims affected.** A-06 and every Cannot Evaluate claim.

**What would close it.** Publish both.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available with identifier | departs | claim A-06 |
| P-2 | analysis repeatable | not enough detail to tell | Topics 1, 3 |
| P-3 | uncertainties on quantities | departs | claims B-01, B-04 |
| P-4 | uncertainties in model | departs | claim F-04 |
| P-5 | geometry and calibration | departs | Topic 1 |
| P-6 | null control | complies | claims C-01, C-03 |
| P-7 | analysis rule disclosed | departs | claims D-05, E-05 |
| P-8 | alternatives tested | departs | claims E-03, F-03 |
| P-9 | same samples and values | departs | claims D-05, E-05 |
| P-10 | numbers recomputable | departs | claims B-02, F-05 |
| P-11 | figures match text | complies | claim A-05; Topic 1 |
| P-12 | separate data distinct | complies | Figs. 1-3 show distinct curves |
| P-13 | evidence for universality | departs | claim E-04 |
| P-14 | independent disorder evidence | departs | claim F-03 |
| P-15 | conclusions match results | departs | claims G-01, G-02, G-03 |
| P-16 | values beyond limits | not applicable | no established bound identified |
| P-17 | processing and raw data | not enough detail to tell | Topic 1 |
| P-18 | robustness to evaluation choice | departs | Topic 2 |
| P-19 | sample numbers | departs | claim D-02; Topic 5 |
| P-20 | correlation quantified | departs | claim E-01 |
| P-21 | equivalent reduced temperature | departs | Topic 2 |
| P-22 | current dependence and heating | not enough detail to tell | Topic 1 |
| P-23 | literature normalisation | departs | Topic 4 |
| P-24 | second BKT criterion | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
