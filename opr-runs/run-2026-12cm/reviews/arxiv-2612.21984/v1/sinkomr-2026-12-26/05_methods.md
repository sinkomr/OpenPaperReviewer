# 05 Methods

## Topic 1: Single-dot magneto-photoluminescence

**What the paper does.** µ-PL at 4.2 K to 19 T with a fibre probe, one dot, peak energies from line fits (Sec. II, Fig. 3).

**What standard practice requires.** Stated resolution, peak-position uncertainty and polarization analysis.

**Assessment.** Sound in outline, with gaps: resolution, excitation power, line shape, position uncertainties and the means of separating σ+ and σ- are not given. The raw map is shown, and extracted points lie on ridges in it (checked on the embedded raster). Intensity steps near 9.5 and 15 T are visible in the map and not mentioned; no step in the extracted energies was seen there.

**Claims affected.** A-06.

**What would close it.** A short description of the optics and fitting.

## Topic 2: Line assignment

**What the paper does.** Assigns X and 3X by analogy with earlier work on the same structure.

**What standard practice requires.** Power dependence and photon correlation, as in ref. [21] [C-001].

**Assessment.** Reasonable and disclosed; not demonstrated on this dot.

**Claims affected.** A-04, A-05.

**What would close it.** A power series of this dot.

## Topic 3: Orbital fit

**What the paper does.** Joint fit of Eqs. (3) and (7), five parameters (p. 5).

**What standard practice requires.** State weighting and residuals; show parameter correlation; compare with separate fits.

**Assessment.** Gap. Equations are consistent and the curves follow the data. Weighting is unstated; the quoted values are reproduced only with 3X residuals multiplied by about 0.22. Parameters are correlated at 0.97-1.00, separate fits differ, and the quoted uncertainties are conditional fit errors.

**Claims affected.** C-02, C-03, C-05.

**What would close it.** Data table, weighting, parameter ranges.

## Topic 4: Zeeman analysis

**What the paper does.** Empirical g(B) forms (Eqs. 9-12).

**What standard practice requires.** Residual comparison of candidate forms; mechanism tied to calculation or labelled as hypothesis.

**Assessment.** Sound for the parameters, which reproduce on refit; the rejection of the quadratic form is weakly supported; the mechanism is labelled as interpretation.

**Claims affected.** D-06, D-07, E-04.

**What would close it.** Residual plots; a multiband calculation.

## Topic 5: Sample size and generality

**What the paper does.** One dot, one s-shell and one p-shell line.

**What standard practice requires.** Conclusions worded for one dot, or further dots.

**Assessment.** The dot is stated as single throughout; the closing sentence generalizes.

**Claims affected.** E-07.

**What would close it.** Further dots.

## Topic 6: Data availability

**What the paper does.** No statement; no code.

**What standard practice requires.** Data for the main figures.

**Assessment.** Gap. The plotted points could be recovered from the vector figures, which made the checks in this review possible.

**Claims affected.** C-02, C-03.

**What would close it.** Deposit peak positions and the fit script.

## How the refits were done

Marker centres were read from the vector graphics of Figs. 3-5 (pdftocairo SVG), calibrated on the axis ticks, and fitted by least squares (SciPy). The drawn curves of Figs. 4-5 agree with the paper's quoted parameters after a constant offset of about 0.009 meV in Fig. 4, which indicates the accuracy of the reading. Fig. 3 means and differences agree with Figs. 4-5 to 0.005 meV.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | uncertainties cover analysis choices | departs | C-02, C-03 |
| P-3 | resolution, position uncertainty, calibration | not enough detail to tell | Topic 1 |
| P-4 | fit procedure and weighting | departs | Topic 3 |
| P-5 | robustness to fit choices | departs | C-02, D-07 |
| P-6 | unprocessed spectra shown | complies | B-01, B-02; Topic 1 |
| P-7 | alternatives tested | departs | C-05, E-04 |
| P-8 | comparison case | complies | X against 3X, E-05; no second dot, E-07 |
| P-9 | number of dots | complies | Topic 5 |
| P-10 | numbers follow from data | departs | C-02; B-04, B-05, D-01 comply |
| P-11 | figures match text | departs | D-06 |
| P-12 | evidence matches claims | departs | C-05, E-07 |
| P-13 | assignment established for this dot | departs | A-05, Topic 2 |
| P-14 | parameter identifiability | departs | C-02, C-05 |
| P-15 | Zeeman form checked and tied to mechanism | departs | D-07, E-02 |

## Effect on verdicts

No verdict changed.
