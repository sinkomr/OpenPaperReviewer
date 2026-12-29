# Phase 5: Methods deep-dive

## Topic 1: Optical conductivity and fitting

**What the paper does.** Kramers–Kronig analysis from 8.8 meV with in situ gold overcoating; Drude plus five Lorentzians at 10 K (Figs. 2, 7; App. A1).

**What standard practice requires.** Reported fit parameters with low-energy constraints (Dressel and Grüner, not opened: unverified judgement).

**Assessment.** Gap. The reflectivity method and temperature series are sound. Drude parameters are not given, the far-IR oscillator at x = 0.25 is very broad near the data limit, panels (a) and (c) differ for x = 0, and Fig. 2(b) labels a 6 K curve for a sample measured from 10 K (App. B).

**Claims affected.** B-01, B-04, B-06, B-07.

**What would close it.** All fit parameters, fit ranges, and the spectra behind each panel.

## Topic 2: HAXPES analysis

**What the paper does.** Full-multiplet impurity-model fit with In 3p plasmon loss and Shirley background (Figs. 3, 8, 9; App. A2).

**What standard practice requires.** Quantitative plasmon correction, as in [C-005].

**Assessment.** Sound in approach; gap in disclosure. Only one plasmon fit is shown, the plasmon curve differs visibly between x = 0 and 0.25, and how the error bars were obtained is not stated. Agreement with [C-005] at x = 0 is good.

**Claims affected.** C-02, C-04.

**What would close it.** Loss fits for all compositions and a sensitivity analysis of w0.

## Topic 3: ARPES contours, dispersion and carrier counting

**What the paper does.** 122 eV resonant ARPES at x = 0 and 0.25; MDC fit of one band; traced contours; quasi-2D Luttinger count (Fig. 4; App. A3).

**What standard practice requires.** Stated kF extraction with uncertainty and attention to kz resolution [C-016].

**Assessment.** Gap. The kz limitation is stated and relative comparison proposed, which is sound. But the x = 0 total area is mis-summed, the unit conversion is off by ten, the α area conflicts with the rigid shift, and no contour uncertainty or tracing rule is given.

**Claims affected.** D-02 to D-07, D-10.

**What would close it.** Recomputed totals and densities; MDC kF with error bars.

## Topic 4: Transport and the Planckian label

**What the paper does.** Fig. 1(b) and cited work; no scattering-rate analysis; data source and method not stated.

**What standard practice requires.** Comparison of the scattering rate with kBT/ħ [C-014, C-015].

**Assessment.** Gap.

**Claims affected.** A-02, A-04, E-04, E-05.

**What would close it.** Scattering rate per composition and the fitted temperature range.

## Topic 5: Controls and alternatives

**What the paper does.** Compares compositions of one Ni series.

**What standard practice requires.** A test separating hybridization, filling and disorder.

**Assessment.** Gap. Disorder pair breaking is not discussed [C-009]. Three independent spectroscopies on one series is a strength.

**Claims affected.** E-01, E-03, E-06.

**What would close it.** Pressure or co-doping control.

## Topic 6: Samples, replication and availability

**What the paper does.** In-flux crystals, nominal x; no count of samples or cleaves; no data statement.

**What standard practice requires.** Composition analysis, number of independent samples, data access.

**Assessment.** Gap. Measured Ni content is not given here; [C-001] finds x′ = 0.221 for nominal 0.25 in its samples.

**Claims affected.** C-02, D-10.

**What would close it.** Composition table, sample counts, deposited spectra and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | uncertainties and calibration | departs | C-02, D-01, D-10 |
| P-3 | controls and alternatives | departs | Topic 5 |
| P-4 | processing described | not enough detail to tell | Topics 1–3 |
| P-5 | evidence matches claims | departs | E-02, E-06 |
| P-6 | internal consistency | departs | B-01, D-03, D-06 |
| P-7 | sample numbers and scatter | not enough detail to tell | Topic 6 |
| P-8 | optical fit constrained and reported | departs | Topic 1 |
| P-9 | f0 robust to plasmon model | not enough detail to tell | C-02 |
| P-10 | kz and contour extraction | departs | Topic 3 |
| P-11 | scattering rate against kBT/ħ | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
