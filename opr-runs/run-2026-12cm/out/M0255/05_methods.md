# Methods deep-dive

## Topic 1: Specimen preparation

**What the paper does.** Formalin fixation, ethanol storage, hypochlorite extraction, air drying (Sup. 1.1); BCDI temperature and atmosphere not stated.

**What standard practice requires.** A strain measurement at the 0.1 % level needs the preparation to be excluded as its source; no outside source is needed for this.

**Assessment.** Gap. No native, hydrated or differently prepared reference; protein integrity after preparation and dose is not shown for the BCDI spicule.

**Claims affected.** A-06, C-01, C-06, F-02.

**What would close it.** BCDI or XRD on spicules not bleached or dried, and protein characterisation of the measured specimen.

## Topic 2: Twist and lattice measurement

**What the paper does.** Scanning XRD with 200 nm beam, 6 deg rotation, Gaussian fit of the (100) peak angle per height (Sup. Sec. 2).

**What standard practice requires.** Stated numbers of specimens and a sign convention.

**Assessment.** Sound for the existence and size of twist: the data are linear (R2 > 0.997), and for five species. Gap: spicules per species (given only for S. ponderosus), convention for handedness.

**Claims affected.** A-03, A-04.

**What would close it.** A table of specimens with individual twist rates.

## Topic 3: BCDI reconstruction

**What the paper does.** 2D phase retrieval of detector-summed rocking curves; 800 HIO + 800 RAAR, shrink-wrap, partial coherence, 3 of 40 solutions, apodisation; two scans summed (Sup. 1.4, 4).

**What standard practice requires.** A resolution estimate, spread over solutions and a strain uncertainty (unverified judgement of this review). The 2D geometry assumes invariance over the beam height [method as described in the paper].

**Assessment.** Partly sound: independent scans of one section agree, patterns evolve smoothly over 33 sections, raw data are deposited. Gaps: no resolution or uncertainty; twist of 0.17 deg across the 1.4 um beam is about half the rocking-fringe period (claim C-08); apodisation and kernel not given.

**Claims affected.** C-01, C-05, C-08.

**What would close it.** PRTF, difference maps, spread over the 40 solutions, and a forward simulation of a twisted strain-free prism through the pipeline.

## Topic 4: Completion of the strain tensor

**What the paper does.** Builds u_y from u_x at rotated positions (Sup. Eqs. 3-9) and tests with S3 (Eqs. 10-11).

**What standard practice requires.** Each component constrained by a measured projection.

**Assessment.** Gap. The construction returns a field for any u_x; S3 is blind to u_y (counterexample in C-04). Only eps_xx and du_x/dy are measurements.

**Claims affected.** C-01, C-03, C-04, D-07, D-08.

**What would close it.** A second non-collinear reflection.

## Topic 5: Elastic control calculations

**What the paper does.** Lattice, diagonal-spring, finite-element (St. Venant-Kirchhoff), Frank and quadratic-coupling models (Sup. 7-10).

**What standard practice requires.** Controls that bound the elastic response, with verification.

**Assessment.** Sound and thorough for twist-induced elastic responses: estimates agree with this review's (2.4e-7), continuum checks are reported. They do not cover twist-independent sources.

**Claims affected.** D-01, D-03, D-04.

**What would close it.** An eigenstrain model (drying or condensation) on the measured outlines.

## Topic 6: Tilt-stretch and growth model

**What the paper does.** Axisymmetric chiral target strain (Eq. 44) with chosen A = (1, -1); grand potential with chemical potential set from one measured section and k_diag/k_NN = 0.05 (Sup. 13).

**What standard practice requires.** A coupling consistent with material symmetry; parameters fixed independently of the comparison.

**Assessment.** Gap for the constitutive form (not a linear tensor law of the 321 type, which is also allowed in achiral trigonal classes) and for the free stiffness that sets the length scale. Sound in documentation: Sup. 13 gives numerical checks, error propagation, parameter scans and states the mismatches openly, which the main text does not carry over.

**Claims affected.** D-06, D-08, E-02, E-04, E-07.

**What would close it.** The symmetry-allowed tensor, measured stiffness, and a main-text comparison of s(z), A(z).

## Topic 7: Availability

**What the paper does.** Raw BCDI and holotomography deposited with DOIs; XRD and nanoptychography on request; no code.

**What standard practice requires.** Data and code available or described well enough to repeat.

**Assessment.** Partly sound. Gap: model and symmetrisation code.

**Claims affected.** none.

**What would close it.** Deposit code and XRD data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Raw data and code | departs | Topic 7 |
| P-2 | Uncertainties and calibration | departs | Topic 3; B-03 |
| P-3 | Twist control | departs | C-06; D-04 |
| P-4 | Alternatives tested by measurement | departs | C-06; A-06 |
| P-5 | Processing described and robust | departs | Topic 3; Topic 4 |
| P-6 | Evidence in proportion | departs | C-01; F-01 |
| P-7 | Conclusions matched to results | departs | D-08; E-07 |
| P-8 | Internal consistency | departs | synthesis section 4 |
| P-9 | Number of independent samples | departs | Topic 2; C-01 |
| P-10 | Resolution and reproducibility | departs | Topic 3 |
| P-11 | Measured reflection per component | departs | Topic 4 |
| P-12 | 2D geometry under twist | not enough detail to tell | C-08 |
| P-13 | Damage tested on the protein | departs | C-07 |
| P-14 | Constants independent and symmetry-allowed | departs | Topic 6 |
| P-15 | Quantitative model-data comparison | departs | D-07 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later changed A-06, C-04, D-06 and the severity of E-04 (see 07_verification.md).
