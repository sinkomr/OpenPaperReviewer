# Phase 5: Methods

## Topic 1: Time-of-flight momentum imaging and release field

**What the paper does.** Releases from all traps, expands for 7 ms (up to 3 ms for Bragg), ramping to 800 G about 3 ms into the flight (Fig. 7a, Fig. 8).

**What standard practice requires.** For strongly interacting pairs, suppress collisions during expansion, for example by a fast field ramp to weak interaction [C-002], and state the position-to-momentum calibration.

**Assessment.** Gap. Imaging every condition at one field is sound. The release field still differs, and the flight starts at it. The 7 ms scale (172 um per hbar kL) is 0.79 of free flight (218 um), which points to an unstated potential during flight (reviewer inference; a term of about 27 Hz along z would also fit the 3 ms Bragg data).

**Claims affected.** A-09, E-07, E-08.

**What would close it.** Fast ramp at release at 750 and 800 G; a statement of the momentum calibration.

## Topic 2: Field-ramp sequences and the heating control

**What the paper does.** Ramps 650 G to 700/750/800 G in 1.0/3.2/5.3 ms within t_shk (Fig. 7); separately shakes 0.4 ms at 800 G and compares holding with a round trip to 650 G (Fig. 8).

**What standard practice requires.** A control that reproduces the sequence under test with one factor changed, with temperature and number measured.

**Assessment.** Gap. The Fig. 8 round trip is a sound idea, since it tests reversibility. It is applied to a different sequence, times after shaking are not given, and temperature rests on one y width per case. Molecule number against field is not reported although the signal falls.

**Claims affected.** E-05, E-06.

**What would close it.** The round trip applied to the Fig. 7 sequence with matched total time; number and width against B.

## Topic 3: Shaking-frequency spectroscopy

**What the paper does.** A 0.1 ms pulse at 84–144 kHz after 4.9 ms of shaking; difference images; calculated crossings overlaid (Figs. 3, 4).

**What standard practice requires.** Resolution and line strengths accounted for before populations are quoted [C-007].

**Assessment.** Sound for locating population in quasimomentum: the ridge follows the computed lines, which this review reproduced (110.9 and 124.7 kHz at the zone edge). Gap for band fractions: none are fitted and the pulse width (about 9 kHz) is close to the 14 kHz separation. The horizontal axis of Fig. 4 is abs(p) − 2 hbar kL of the outcoupled signal; above 1 it corresponds to quasimomentum 2 − x in band 0 transferred to band 3, not to a quasimomentum above hbar kL, which the paper does not explain.

**Claims affected.** C-01, C-02, C-05, C-06, C-07.

**What would close it.** Computed transition strengths and lineshape; a fit at the zone edge.

## Topic 4: Bragg differential imaging and trajectory fits

**What the paper does.** Transfers part of each cluster by a moving lattice, subtracts opposite directions, fits zeroth- and first-order peaks against TOF >= 1 ms with jackknife errors (Figs. 5, 6).

**What standard practice requires.** Stated fit model, pulse parameters and an error estimate.

**Assessment.** Largely sound: a differential measurement with a common trajectory model, uncertainties on d and p0, and a single-stage case as a control. Gaps: pulse duration and depth, the fit model and the number of images are not given; the errors do not cover model choice. The comparison of overlap between sequences is not supported by the fitted magnitudes.

**Claims affected.** D-01, D-06.

**What would close it.** Model and pulse parameters; d against t_shk.

## Topic 5: Controls for the loading and confinement effects

**What the paper does.** Compares two trap settings (Figs. 2, 4) and single- and two-stage shaking at different times (Fig. 6).

**What standard practice requires.** One factor changed at a time.

**Assessment.** Gap. The trap power changes z, x, density and depth together. No single- versus two-stage comparison at matched times. The differences from the earlier apparatus go beyond the two named changes.

**Claims affected.** A-04, A-05, A-08, B-03.

**What would close it.** Matched ablations.

## Topic 6: Statistics, processing and availability

**What the paper does.** Shows single images (Figs. 2, 7, 8) and maps (Fig. 4); no repeat numbers; no data or code statement.

**What standard practice requires.** Repeat numbers, selection rule, profiles with uncertainties, a data statement.

**Assessment.** Gap. The zone-edge and field-dependence claims are visual readings of single images.

**Claims affected.** B-02, E-02, E-04.

**What would close it.** Repeat-averaged profiles with errors; data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis description | departs | Topic 4 |
| P-3 | Uncertainties stated | departs | A-02, Topic 6 |
| P-4 | Uncertainty propagation | not enough detail to tell | Topic 4 |
| P-5 | Calibrations described | departs | A-09, Topic 1 |
| P-6 | Controls present | departs | Topics 2, 5 |
| P-7 | Randomisation or blinding | not enough detail to tell | Topic 6 |
| P-8 | Alternatives measured | departs | E-06, E-07 |
| P-9 | Independent lines | departs | B-06, E-08; complies for C-01 |
| P-10 | Conclusions match results | departs | C-02, D-06, F-02 |
| P-11 | Values beyond limits | complies | no such value found |
| P-12 | Processing described | complies | Figs. 3, 5, 6 captions; fit model not given |
| P-13 | Unprocessed data shown | complies | Figs. 3, 5 show raw and difference |
| P-14 | Robust to processing | not enough detail to tell | B-02, E-02 |
| P-15 | Repeats stated | departs | Topic 6 |
| P-16 | Effect sizes with errors | departs | D-06, E-04 |
| P-17 | Selection rules | departs | Topic 6 |
| P-18 | Scatter fits noise | complies | Fig. 6 residuals |
| P-19 | Consistent values and labels | departs | Fig. 8 caption names the x axis, the imaging direction; Fig. 6 uses x for the lattice axis z |
| P-20 | Numbers recompute | complies | C-04, E-01, E-09; A-09 scale noted |
| P-21 | Figures match text | departs | B-02, C-05, E-02 |
| P-22 | Separate data in panels | complies | no duplication seen |
| P-23 | Collisions during expansion | departs | E-07, Topic 1 |
| P-24 | Momentum calibration | departs | A-09 |
| P-25 | Band fractions from spectroscopy | departs | C-02 |
| P-26 | Meaning of counterdiabatic | departs | A-04 |
| P-27 | Scattering length and size source | complies | E-01, E-09 |

## Effect on verdicts

No verdict changed.
