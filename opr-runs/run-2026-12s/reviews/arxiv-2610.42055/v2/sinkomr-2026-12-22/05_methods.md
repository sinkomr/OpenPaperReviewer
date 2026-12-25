# Methods deep-dive

## Topic 1: prism spectrometer and wavelength scale
**What the paper does.** CaF2 prism, rotating PMT, D2 lamp with a reference spectrometer, 4th-order polynomial (Sec. 2.2-2.3, Fig. 2).
**What standard practice requires.** Calibration points spanning the lines of interest, stated residuals, one dispersion used consistently; index data [C-010].
**Assessment.** Sound for separating harmonic from pump (11° apart) and for detecting a pW line. Gaps: pump end extrapolated, no residuals, Eq. (2) values do not match the index data.
**Claims affected.** A-03, A-04, A-05, B-06.
**What would close it.** Residual table, in-range reference points, corrected dispersion.

## Topic 2: absolute power
**What the paper does.** Line integral from the peak times 12, divided by a product of six nominal efficiencies (Eqs. 4, 5).
**What standard practice requires.** Stated reference plane, measured or sourced factors, uncertainty; other SBO reports do this [C-001, C-002, C-003].
**Assessment.** Gap. εSBO = 0.2 has no source and moves the answer fivefold between "generated" and "at exit"; the 1 mm entrance slit is not in the budget; no uncertainty; 4.8 nW is an extrapolation whose transfer to the power measurement is untested.
**Claims affected.** E-01, E-02, E-03, E-04, E-05.
**What would close it.** Plate transmission, calibrated detector behind the crystal, absolute rate at the optimum temperature.

## Topic 3: nulls and identification
**What the paper does.** Air against vacuum (Fig. 3) and power dependence (Fig. 4).
**What standard practice requires.** A null and a power law.
**Assessment.** Sound. These two together identify the harmonic.
**Claims affected.** A-01, B-01, B-03.
**What would close it.** A fitted exponent would be a useful addition.

## Topic 4: temperature dependence
**What the paper does.** One transient heating and cooling excursion, one spot (Fig. 6).
**What standard practice requires.** Settled set points, heating by pump separated, repeat; [C-001] shows vacuum heating shifts the optimum.
**Assessment.** The multi-peaked structure reproduces between heating and cooling; positions are uncertain by 1 to 3 K and Fig. 6(c) merges the branches. Etalon interference is not excluded.
**Claims affected.** D-01 to D-07, E-03.
**What would close it.** Stepped scans, repeated at several spots, with a wedged or coated plate.

## Topic 5: stability and damage
**What the paper does.** Describes a loss over three scans and shows two photographs (Sec. 3.1, 3.3).
**What standard practice requires.** Output against time at fixed temperature; transmission before and after.
**Assessment.** Gap. Neither is shown; heating, deposits and lighting are alternatives.
**Claims affected.** C-04 to C-07.
**What would close it.** Time series in vacuum and N2, spectrophotometry.

## Topic 6: spatial map
**What the paper does.** Normalized count map of one plate (Fig. 5a).
**What standard practice requires.** Stated pump power, temperature, background, step.
**Assessment.** The strong inhomogeneity is shown; text descriptions of area and contrast do not match the map in detail.
**Claims affected.** C-01 to C-03.
**What would close it.** State conditions and crystal outline on the map.

## Topic 7: availability and statistics
**What the paper does.** Data on request; no code; one crystal plate, single runs, no uncertainties on widths or power.
**What standard practice requires.** Deposited data, repeats, uncertainties.
**Assessment.** Gap.
**Claims affected.** E-02, E-03, C-05, D-01.
**What would close it.** Deposit histograms and time traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Uncertainties | departs | B-06, E-02 |
| P-3 | Calibration described | not enough detail to tell | Topic 1 |
| P-4 | Null measurements | complies | Topic 3 |
| P-5 | Alternatives measured | departs | C-04, D-06 |
| P-6 | Processing stated | departs | E-04, D-03 |
| P-7 | Conclusions match results | departs | E-03, B-06 |
| P-8 | Internal consistency | departs | A-07, B-02, B-03, D-03 |
| P-9 | Independent samples | departs | C-01, D-01 |
| P-10 | Power plane and factors | departs | E-01, E-02 |
| P-11 | Power cross-check | departs | E-01 |
| P-12 | Calibration range and residuals | departs | A-03 |
| P-13 | Dispersion consistent | departs | A-04, B-06 |
| P-14 | Settled temperature | departs | D-01, C-04 |

## Effect on verdicts

No verdict changed.
