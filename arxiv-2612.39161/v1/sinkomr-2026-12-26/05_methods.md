# Phase 5: Methods deep-dive

## Topic 1: STEM displacement measurement

**What the paper does.** 2D Gaussian column fits, B offset from the four-Sr centroid, Ti-weighted mistilt correction, detrending, layer referencing, s.e.m. over fields (supplement pp. 8-9).

**What standard practice requires.** Bias tests at the size of the signal (reviewer judgement, no benchmark source opened).

**Assessment.** Sound in several ways: even/odd frame split, per-field statistics that dominate over the 1.9 pm single-site noise, centred-cation multislice, imposed-shift recovery, Ti as internal reference. Gaps: mistilt is corrected empirically (offsets up to 4.7 pm kept, about ten times the signal) but not simulated; the 83 % recovery is not applied; one lamella per sample. The antisymmetric combination is largely immune to uniform mistilt.

**Claims affected.** B-01, B-04, B-05, B-07

**What would close it.** A simulation with mistilt; a second lamella or a [110] cut.

## Topic 2: Tilt proxy and the tilt-shift test

**What the paper does.** Sr staggering S along [100], read as phi proportional to S in the profile fits and as a measure of phi squared in Fig. 4c.

**What standard practice requires.** A calibrated, domain-independent order parameter for a quantitative scaling test (reviewer judgement).

**Assessment.** Gap: the two uses imply different S-to-angle relations, and the visible-domain fraction is unknown per lamella (supplement p. 9).

**Claims affected.** C-03, C-09, E-04, E-05, F-01

**What would close it.** Direct tilt-angle measurement (4D-STEM, iDPC/ABF).

## Topic 3: Data selection and replication

**What the paper does.** Flat-region rule (runs of at least 8 lines) for the layer series; all lines elsewhere; one field excluded for mistilt.

**What standard practice requires.** Selection rules disclosed and their effect shown (card C-STATISTICS).

**Assessment.** The rule and both sets of numbers are disclosed in the supplement, which is good practice. The layer-series difference exists only with the rule, the main text does not say so, and there is one lamella per composition. Field counts cannot be reconciled: 45 fields are stated; 20 (12/13), 16 (15/8), 1 excluded and 14 (second 11/6 region) are listed, but the main 11/6 count is not given.

**Claims affected.** E-01, F-02, F-03

**What would close it.** Threshold scan, all-lines values beside flat-region values in Fig. 4, replicate lamellae.

## Topic 4: Profile fitting

**What the paper does.** Local and broadened flexoelectric and rotopolar forms plus an interface term shaped like the untilted DFT profile.

**What standard practice requires.** Parameters, degrees of freedom and goodness of fit stated (card C-UNCERTAINTY).

**Assessment.** Partly sound: tilt parameters are fixed from S independently of the shift. Gaps: main text says one free amplitude though two are used; local fits are poor for both models; the interface term borrows the DFT no-tilt shape, which itself contains inward displacement.

**Claims affected.** C-04, C-05, C-07, F-01

**What would close it.** A table of all parameters, chi2, degrees of freedom and p.

## Topic 5: First-principles calculations

**What the paper does.** PBEsol, non-spin-polarised, 6/4 abrupt cells with and without tilts; DOS; simulated images.

**What standard practice requires.** Comparison with data in size, profile and on both sublattices (reviewer judgement).

**Assessment.** Sound as a demonstration that tilts change the sign at the first Ru plane and that the cells stay metallic. Gaps: no intermixing, thickness differs from experiment, sizes about ten times larger at plane 1, predicted Ti displacement not observed, zero-temperature tilt. Structures and input files are not provided.

**Claims affected.** D-01 to D-06, F-01

**What would close it.** Intermixed cells at reduced tilt; plane-by-plane table for Ru and Ti.

## Topic 6: Growth, XRD and magnetometry

**What the paper does.** PLD with a different SrTiO3 pressure for 11/6; dynamical XRD and reflectivity fits; SQUID per nominal Ru.

**What standard practice requires.** Same growth conditions across a series meant to test thickness.

**Assessment.** XRD with satellites and coherent strain is sound. Gap: growth pressure confounds 11/6; magnetometry of 15/8 not shown; X-ray periods of 15/8 and 11/6 differ from HAADF counts (stated by the paper, attributed to lateral variation); thickness numbers differ between text and Fig. S13 for 12/13.

**Claims affected.** A-01, A-03, A-04, F-02

**What would close it.** Matched-condition growth; 15/8 curves.

## Topic 7: Availability

**What the paper does.** No data or code statement; reference [28] promises a design rule section that is absent.

**What standard practice requires.** Data and analysis code deposited, or a stated reason (card C-AVAILABILITY).

**Assessment.** Gap: column positions, analysis code and DFT structures are not available.

**Claims affected.** All STEM claims

**What would close it.** Deposit images, fitted positions, code and relaxed structures.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 7 |
| P-2 | code or analysis detail | departs | Topic 7 |
| P-3 | uncertainties stated | complies | B-02, B-03 |
| P-4 | uncertainty propagation | departs | B-04, C-09 |
| P-5 | calibration | departs | Topic 2 |
| P-6 | control where absent | complies | B-07, E-06 |
| P-7 | protection from expectation | not enough detail to tell | E-01 |
| P-8 | alternatives measured | departs | F-01, F-02 |
| P-9 | processing described | complies | Topic 1 |
| P-10 | unprocessed data shown | complies | Fig. S6 |
| P-11 | robust to processing choices | departs | Topic 3 |
| P-12 | independent evidence lines | departs | Topics 1, 6 |
| P-13 | conclusions match results | departs | F-03, F-04 |
| P-14 | consistent numbers | departs | B-04, A-01, C-09 |
| P-15 | figures show text | complies | C-07 marginal |
| P-16 | unit of replication | departs | Topic 3 |
| P-17 | effect sizes and choices | complies | Topic 3 |
| P-18 | scatter fits noise | complies | B-01 |
| P-19 | STEM bias tests | departs | Topic 1 |
| P-20 | tilt calibration | departs | Topic 2 |
| P-21 | calculation vs data | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
