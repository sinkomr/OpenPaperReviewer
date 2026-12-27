# Phase 5: Methods deep-dive

## Topic 1: Samples and composition

**What the paper does.** Solid-state synthesis at 800 °C (p. 11), PXRD Rietveld (p. 3), STEM-EDX on two crystallites (p. 12).

**What standard practice requires.** Measured composition of the phase studied.

**Assessment.** Gap: Li is not measured, F only by EDX, the furnace atmosphere is not stated. Sound: the impurity is identified and carried into the PDF fits, and a composition sensitivity test is shown.

**Claims affected.** A-01.

**What would close it.** ICP, a quantitative F method, atmosphere.

## Topic 2: Electron diffraction and replication

**What the paper does.** Zone-axis patterns of seven crystallites; static-frame rotation data on two (p. 3, p. 12).

**What standard practice requires.** Thin isolated crystals and a replicate; an estimate of dynamical effects [C-007].

**Assessment.** Sound for replication (Supplementary Fig. 10, two sizes). Gap: no thickness or dynamical-scattering estimate, no energy filter, and the number of crystals screened is not given.

**Claims affected.** B-03, D-02.

**What would close it.** Thickness estimates, a multislice simulation of the model, screening counts.

## Topic 3: Diffuse-scattering processing and integration

**What the paper does.** Seed-skewness punch, symmetrization with outlier rejection, fill, FFT, 7×7×7 box integration (Supplementary Methods 2, Discussion 3).

**What standard practice requires.** Stated parameters, a robustness test, and integrated values with errors [C-006].

**Assessment.** Well described. Gap: no parameter variation; the paper shows integrated values only as colours; null vectors read -0.40 and +0.24 of full scale (Fig. 1f).

**Claims affected.** A-06, B-05, B-06.

**What would close it.** A table of integrated values with uncertainties and a punch-parameter sweep.

## Topic 4: Model selection and comparison

**What the paper does.** J1, J2 grid compared by eye; displacements set by eye from one-parameter sweeps (p. 4, p. 6).

**What standard practice requires.** A numerical residual or a refinement [C-007].

**Assessment.** Gap, and the most consequential one. My pixel averages of Fig. 2b give (100)/(½½0) near -1.1 (experiment) and -0.4 (model). My Monte Carlo of Eq. 1 gives α1 = +0.10, α2 = -0.055 at the chosen point. Sound: the authors state the parameters are not unique.

**Claims affected.** C-02, C-03, C-05, C-07.

**What would close it.** Fit J1, J2 (or α1, α2) and the three magnitudes to the integrated values and diffuse intensity.

## Topic 5: X-ray PDF

**What the paper does.** Synchrotron data, small-box and large-box fits over 1-10.5 Å (p. 6, p. 12).

**What standard practice requires.** Controls that isolate each ingredient [C-004].

**Assessment.** Sound: independent data, displacement magnitudes not fitted to it, clear Rwp gain. Gap: no random-cation-plus-displacement control, parameter counts not stated.

**Claims affected.** D-03, D-05.

**What would close it.** That control fit.

## Topic 6: Monte Carlo statistics and derived network quantities

**What the paper does.** 20 attempted swaps per cation, 100 configurations (p. 11).

**What standard practice requires.** Convergence check; range over admissible parameters; definitions of derived measures [C-001].

**Assessment.** Sound: my independent runs reproduce 0-TM and percolation and show convergence by 5 swaps per site. Gap: tortuosity is undefined in the paper; the quoted errors are configuration scatter only.

**Claims affected.** F-01, F-03, F-04, F-05.

**What would close it.** The tortuosity definition in the paper; a range over fitted parameters.

## Topic 7: Availability

**What the paper does.** Data through a private Zenodo link for editors and reviewers; figure data and scripts on GitHub; diffuse-processing scripts on request (p. 10).

**What standard practice requires.** Public raw data and processing code.

**Assessment.** Gap for readers of the preprint: the raw diffraction data and processing scripts are not public. The GitHub repository the paper cites for figure data and scripts was not used in this review.

**Claims affected.** A-06, B-03.

**What would close it.** Public deposit with identifier.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Measured composition | departs | A-01; Topic 1 |
| P-2 | Uncertainties beyond statistics | departs | A-02, F-01 |
| P-3 | Replicates and controls | complies | A-05; Topic 2 |
| P-4 | Consistent labels and units | departs | A-07 |
| P-5 | Processing described | complies | Topic 3 |
| P-6 | Processing robustness | departs | A-06 |
| P-7 | Errors on integrated values | departs | B-05 |
| P-8 | Numerical model-data agreement | departs | C-03; Topic 4 |
| P-9 | Alternatives tested | departs | C-02, E-05 |
| P-10 | Number and choice of crystals | not enough detail to tell | D-02 |
| P-11 | Isolating controls in PDF | departs | D-05; Topic 5 |
| P-12 | Model dependence stated | departs | F-05; F-01 states it for J |
| P-13 | Data, code, definitions | departs | F-04; Topic 7 |

## Effect on verdicts

No verdict changed.
