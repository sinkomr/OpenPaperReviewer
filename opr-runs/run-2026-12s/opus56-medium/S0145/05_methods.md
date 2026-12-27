# Methods deep-dive

## Topic 1: Magnetization by SQUID (Ms)

**What the paper does.** Moment divided by nominal volume, after a substrate subtraction that is not described further (supplement S8). Films for different strains were grown on differently curved molds and flattened (S2 and table of methods).

**What standard practice requires.** For a claim of a strain effect: one film measured in all states, or flat companion films, with thickness and area uncertainty.

**Assessment.** Gap. Strain, growth geometry and film-to-film spread are not separated. Film number and volume uncertainty are absent.

**Claims affected.** C-01, C-02, B-07, D-07, E-01, F-01

**What would close it.** Same-film SQUID at 0, +ε, −ε, 0, plus X-ray reflectivity thickness.

## Topic 2: MOKE loops and domain imaging

**What the paper does.** Loops for two in-plane directions at up to nine non-zero strains, polar coercivity, and domain images, all with post-deposition bending.

**What standard practice requires.** Two field directions, both bending senses, a zero-strain reference; as in [C-001].

**Assessment.** Sound. The easy-axis switching is shown by independent observables. Minor gaps: the ±0.25% hard loops are not saturated, and Fig. 3(b) lacks the 180° symmetry a coercivity must have.

**Claims affected.** B-01 to B-06, B-08, B-09

**What would close it.** Loops to saturation; a note on the polar plot.

## Topic 3: Anisotropy constant and magnetostriction

**What the paper does.** Ku = µ0HsMs/2 with Hs taken from SQUID loops (in-plane and out-of-plane), then λ from a line through three tensile points.

**What standard practice requires.** In-plane anisotropy field against stress, as in [C-001].

**Assessment.** Gap. The Ku values are out-of-plane shape anisotropy; the line slopes the wrong way; the stress axis has no unit and is 12 times below the value from the stated modulus; the field axis in Fig. S8 is off by about 100.

**Claims affected.** C-04, C-06, C-07

**What would close it.** Re-analysis of the existing in-plane loops.

## Topic 4: Composition and structure

**What the paper does.** EDXS for composition; SEM and AFM for morphology.

**What standard practice requires.** Composition free of line overlap; diffraction for an amorphous claim; a local probe for local order.

**Assessment.** Gap. No diffraction or local probe. The Al fraction conflicts with Ms.

**Claims affected.** A-02, A-03, A-04, D-11

**What would close it.** RBS or ICP-MS, X-ray diffraction, EXAFS.

## Topic 5: First-principles model

**What the paper does.** PBE+U on ordered cells, strains of 1 to 5%, site moments, total moments, phonons, DOS.

**What standard practice requires.** Stated space group, strain tensor and magnetic starting states; energies of competing solutions; strains near the experiment.

**Assessment.** Mixed. Functional, cutoff and convergence are stated, and Co2FeAl agrees with independent work [C-003]. Gaps: the cell is L2_1-type and not XA [C-007]; the zero-strain moments disagree; the U test is not shown; strain is called uniaxial in one place and epitaxial in another.

**Claims affected.** D-01, D-02, D-05, D-07, D-09, E-01

**What would close it.** Structure files, energies and totals for both solutions within ±1%.

## Topic 6: Consistency between experiment and model

**What the paper does.** The sign of the Ms change is compared.

**What standard practice requires.** Comparison in the same units, at the same strain and composition.

**Assessment.** Gap. The model gives 4.0 × 10^5 A/m against 10.2 × 10^5 measured. If the film is about 52% Al the measured value is too high; if it is not, the model is of the wrong material.

**Claims affected.** A-03, D-07, D-11, E-01

**What would close it.** Areal atom counts and moment on one film.

## Topic 7: Availability

**What the paper does.** No data or code statement; the supplement is absent from the PDF and reference [27] is empty.

**What standard practice requires.** Data in a repository, or a reason for not sharing.

**Assessment.** Gap. The supplement can be read only in the arXiv source bundle, and it holds the statement that SQUID films were made by a different method.

**Claims affected.** C-01, B-07

**What would close it.** An ancillary file on arXiv and the numerical data behind Figs. 3 to 5.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | C-06; Topic 3 |
| P-3 | Same samples and values | departs | C-01; Topic 1 |
| P-4 | Numbers can be recomputed | departs | C-06, D-05 |
| P-5 | Figures match text | departs | B-02, D-09 |
| P-6 | Separate panels, separate data | complies (repeated 0% panels are shared references) | B-08 |
| P-7 | Control film | departs | C-02, F-01 |
| P-8 | Randomization or blinding | departs (not stated) | Topic 1 |
| P-9 | Alternatives for Ms tested | departs | C-01 |
| P-10 | Evidence matches tier 3 | departs | C-01, E-01, F-01 |
| P-11 | Second measurement of Ms | departs | C-01 |
| P-12 | Abstract matches results | departs | E-01, F-01, F-02 |
| P-13 | Value beyond a limit | departs | A-03 |
| P-14 | Processing described | not enough detail to tell | Topic 1 |
| P-15 | Raw data shown | departs | Topic 1 |
| P-16 | Robust to U and to Hs | departs | D-02 |
| P-17 | Number of films | departs | C-01 |
| P-18 | Effect sizes with uncertainty | departs | B-05, C-01 |
| P-19 | Exclusions disclosed | not enough detail to tell | Topic 2 |
| P-20 | Scatter fits measurement | not enough detail to tell | C-01 |
| P-21 | Uncertainty stated | departs | C-06, C-07 |
| P-22 | Uncertainty carried through | departs | C-01, A-03 |
| P-23 | Calibration described | departs | Topics 1, 3 |
| P-24 | λ from in-plane anisotropy | departs | C-04, C-06 |
| P-25 | Moment below Slater-Pauling maximum | departs | A-03 |
| P-26 | Cell named correctly | departs | D-01 |
| P-27 | Competing solutions compared | departs | D-05, E-06 |
| P-28 | Comparable strain | departs | D-07 |

## Effect on verdicts

No verdict changed in this phase. Later changes, made in verification, are logged in `07_verification.md`.
