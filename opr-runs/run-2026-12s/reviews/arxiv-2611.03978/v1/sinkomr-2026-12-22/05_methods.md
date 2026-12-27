# Phase 5: Methods deep-dive

## Topic 1: decay-rate extraction

**What the paper does.** dI/dV spectra at 0.3 K over a 140 pm approach (Fig. 2a), exponential fit at each bias, normalisation at -25 mV (p.5–6, Fig. 2b).

**What standard practice requires.** Stated heights, fit window, noise floor and error estimate; comparable work reports these, e.g. a Bayesian polynomial fit with error band in [C-007].

**Assessment.** Gap. The design (height dependence at many biases) is a real strength and the κ curve shows a clear rise near zero bias. The main text gives no z values, no fit window, no noise floor, no absolute κN, and does not define the faint error bars. My digitised re-fit (B-07) shows that with equal steps assumed the near-zero value moves between about 1.5 and 2.2 with the window, and six of 13 spectra are at the zero line near zero bias.

**Claims affected.** B-01, B-05, B-06, B-07, B-08.

**What would close it.** Publish z, I-V-z data, the noise floor, fit residuals and κN with uncertainty.

## Topic 2: junction regime and pairing symmetry

**What the paper does.** Reads κ≈2 as lowest-order Andreev in the weak-transmission limit (p.6).

**What standard practice requires.** State GN/G0; check higher-order and symmetry effects [C-006, C-007, C-008].

**Assessment.** Gap. Calculation: GN ≈ 26 µS / 77.5 µS ≈ 0.34 at the closest height (bias 20–25 mV). Single-channel s-wave expectation for in-gap conductance, 2G0τ²/(2−τ)² [C-010], is ≈6.5 µS; measured ≈0.21 µS. The estimate assumes one channel and isotropic s-wave at T=0; with N equal channels it falls roughly as 1/N. Also, integrating the top curve gives a current near 0.4 µA at +25 mV; heating or tip-force effects at this current are not discussed (speculation that they matter; no evidence either way).

**Claims affected.** B-07, B-08, C-02, C-03.

**What would close it.** Model the spectra with gap symmetry and coupling; restrict the fit to weak coupling and show κ is unchanged.

## Topic 3: from κ to a gap interval

**What the paper does.** Places 6 and 13 meV by dashed lines (Figs. 2, 3d).

**What standard practice requires.** A criterion or model with uncertainties.

**Assessment.** Gap. The lines in Fig. 2 sit at ±13.9 mV while the text says 13. No feature of κ at 6 or 13 mV is quantified; the upper bound cannot follow from κ≈1 alone.

**Claims affected.** C-03, C-04, E-01.

**What would close it.** Joint G(V), κ(V) fit with candidate gap functions.

## Topic 4: maps and correlation

**What the paper does.** dI/dV maps (50 µV modulation), Pearson C between bias slices (Fig. 3).

**What standard practice requires.** State stabilisation; guard against set-point normalisation [C-009].

**Assessment.** Sound: maps show defect-localised low-energy conductance directly, and C is defined. Gap: map stabilisation, pixel count, acquisition mode and an open-loop or normalised check are not stated; C carries no uncertainty.

**Claims affected.** D-04, D-05, D-06.

**What would close it.** Set-point variation or normalised maps.

## Topic 5: temperature, noise and reproducibility

**What the paper does.** Temperature series with thermal convolution, Pb electron-temperature calibration, Au noise check, other locations (Figs. S3–S8).

**What standard practice requires.** The data shown.

**Assessment.** The design is sound; the data are not available. Number of films, tips and locations is not stated.

**Claims affected.** A-07, B-10, A-03.

**What would close it.** Post the Supporting Information.

## Topic 6: availability

**What the paper does.** No data or code statement; the Supporting Information is mentioned (p.12) but not supplied.

**What standard practice requires.** Data and analysis available.

**Assessment.** Gap.

**Claims affected.** A-03, A-07, B-01, B-10.

**What would close it.** Deposit raw spectra, maps and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on reported quantities | departs | Topic 1; B-08, C-04 |
| P-3 | z, bias, temperature calibration | not enough detail to tell | Topic 5 |
| P-4 | Null control for Andreev | departs | B-07 |
| P-5 | Alternatives tested by measurement | departs | D-05, C-03 |
| P-6 | Fitting and stabilisation described | departs | Topics 1, 4 |
| P-7 | Robustness to fit range, location | not enough detail to tell | B-10 |
| P-8 | Conclusions match results | departs | C-03, E-01 |
| P-9 | Independent evidence for gap bounds | departs | C-02, C-03 |
| P-10 | Figures show what text says | departs | B-05, B-06, A-05 |
| P-11 | Numbers consistent | departs | A-01 |
| P-12 | Replication counts | departs | Topic 5 |
| P-13 | Heights, window, noise floor | departs | Topic 1 |
| P-14 | GN/G0 and weak-transmission validity | departs | Topic 2 |
| P-15 | Pairing symmetry and higher orders | departs | Topic 2 |
| P-16 | Set-point protection for correlations | not enough detail to tell | Topic 4 |

## Effect on verdicts

No verdict changed.
