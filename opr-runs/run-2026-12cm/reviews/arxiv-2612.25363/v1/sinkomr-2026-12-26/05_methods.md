# Phase 5: Methods deep-dive

## Topic 1: lineshape fitting

**What the paper does.** Elliott lineshapes with two doublets, fixed ∆X and σ, Lorentzian convolution, shared T and ΓL per spectrum (Sec. IV).

**What standard practice requires.** A model complete enough for the quantities taken from it; residuals and parameter correlations shown [C-007] [C-008] [C-010].

**Assessment.** Sound in outline: one ΓL and T across replicas, good fits over three decades, and a useful TO/TA temperature test (Fig. 3). Gaps: no residuals; no ΓL uncertainties in Figs. 4 and 6; no forbidden TO term; parabolic bands; no detector response calibration described.

**Claims affected.** B-03, B-04, B-05, B-07, B-09, B-12.

**What would close it.** Residual plots, a correlation matrix for T and ΓL, and refits with a forbidden TO term and nonparabolicity.

## Topic 2: excitation conditions along the power series

**What the paper does.** Quotes total power; argues diffusion fixes the carrier distribution (Sec. III).

**What standard practice requires.** For density scaling, a measured or bounded emitting volume and the temperature at each power [C-009].

**Assessment.** Gap. Neither is given. The area test is not shown. PL counts excitons, not their density.

**Claims affected.** B-02, C-01, C-03, C-09.

**What would close it.** PL imaging against power; T(P) from the fits already made.

## Topic 3: power-law analysis

**What the paper does.** Fits single exponents (Figs. 4, 6).

**What standard practice requires.** Stated fit range, weights, and all points.

**Assessment.** The Fig. 4 exponent recomputes (0.534 ± 0.008). The Fig. 6 exponent depends on range (1.3 to 2.25) and weighting (1.7 to 2.2 over all points), 12 of 49 nonlinear points are absent, and the linear regime departs from IPL ∝ ΓL² below 0.8 mW.

**Claims affected.** C-01, C-02, C-04, C-05.

**What would close it.** Fits with stated ranges and residuals.

## Topic 4: collision theory

**What the paper does.** Impact theory with power-law potentials (Sec. II); densities from measured widths (Sec. VII).

**What standard practice requires.** Validity bounds and both channels evaluated [C-011].

**Assessment.** The algebra and coefficients are correct. The relative size of the two channels in Ge is not evaluated (about 1.3-1.7 by my estimate) and the impact limit fails over more of the range than stated.

**Claims affected.** A-03, A-04, E-05.

**What would close it.** Cross sections for both channels in Ge.

## Topic 5: thermal-dissociation fit

**What the paper does.** Fits six ΓL(T) points with a Saha model (Fig. 7).

**What standard practice requires.** All parameters stated, identifiability checked.

**Assessment.** Gap. The total density is an undisclosed shape parameter; the data constrain Ex and N only jointly; the excitation power is not given.

**Claims affected.** D-02, D-03, D-04, D-06.

**What would close it.** Data below 6.9 K and an independent density.

## Topic 6: samples, calibration, availability

**What the paper does.** Hall data, Ne-line calibration, stated resolution; data on request.

**What standard practice requires.** Deposited data for the plotted points.

**Assessment.** Calibration and resolution are stated adequately. The number of samples and spectra is not given except 18 in the ∆X fit. No data repository or code.

**Claims affected.** none.

**What would close it.** A repository with spectra and fit parameters.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 6 |
| P-2 | Uncertainties propagated | departs | A-03, D-04, E-03 |
| P-3 | Calibration and resolution | complies | B-08, Topic 6 |
| P-4 | Same data across paper | departs | E-02 |
| P-5 | Numbers recomputable | departs | C-02, C-05, E-02 |
| P-6 | Figures match text | departs | C-01, E-06 |
| P-7 | Alternatives tested by measurement | departs | C-03, E-01 |
| P-8 | Fit choices and robustness | departs | Topics 1, 3 |
| P-9 | Sample numbers and selection | departs | C-05, C-08 |
| P-10 | Independent lines of evidence | departs | E-01, C-09 |
| P-11 | Conclusions match results | departs | E-07, E-08, E-09 |
| P-12 | Temperature and volume along sweep | departs | Topic 2 |
| P-13 | Lineshape completeness | departs | B-04, B-07 |
| P-14 | Collision-theory validity | departs | E-05, Topic 4 |
| P-15 | All thermal-fit parameters | departs | D-02 |

## Effect on verdicts

No verdict changed.
