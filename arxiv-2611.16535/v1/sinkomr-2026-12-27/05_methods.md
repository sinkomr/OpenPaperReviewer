# Phase 5: Methods deep-dive

## Topic 1: Orientation mapping
**What the paper does.** EBSD on vibratory-polished longitudinal sections, stitched, shown as build-direction IPF maps after 10 degree grain averaging (Figs. 2e, 8).
**What standard practice requires.** The full orientation, not one sample direction, and a stated misorientation criterion; boundaries far below 10 degrees are treated as defects in cast CMSX-4 [C-005].
**Assessment.** Gap. Full-height mapping of two 100 mm rods is a real strength and shows the edge grains plainly. One IPF direction cannot distinguish rotations about the build axis; averaging removes sub-10 degree structure; Fig. 8 has no colour key.
**Claims affected.** D-04, D-05, D-06, D-03.
**What would close it.** Unaveraged maps in two directions or pole figures, misorientation from substrate against height, stray-grain area fraction.

## Topic 2: Infrared thermography
**What the paper does.** Optris PI05M, 500-540 nm, 10 Hz; peak temperature, melt-pool depth and gradient against height (Figs. 4, 9). Fig. 7 shows an off-axis FLIR-labelled camera; the Optris unit is not identified there.
**What standard practice requires.** Emissivity treatment and temperature reference; emissivity limits infrared accuracy [C-002]. A surface image gives a depth inside the part only with a stated viewing geometry and a model or calibration.
**Assessment.** Gap. In-situ recording over the whole build is useful for relative comparison; the derivation of depth and gradient is absent.
**Claims affected.** B-01 to B-05, D-01, D-09, D-11.
**What would close it.** Algorithm, calibration, and validation against sectioned melt-pool boundaries.

## Topic 3: Controls, replication and confounding
**What the paper does.** One build per condition; cooled builds use 950-1000 W late in the build, the uncooled comparison ramps to 850 W; a constant 1000 W uncooled build exists and overflows (Fig. 3).
**What standard practice requires.** A comparison differing in one factor, and repeats (judgement).
**Assessment.** Partly sound. Fig. 3 against Fig. 8b is a good one-factor control for shape at equal power. For grain structure, cooling and power change together, and no repeat is reported.
**Claims affected.** A-03, D-07, D-10, D-01.
**What would close it.** Replicates of the cooled 1000 W build; a statement of the uncooled ramps tried.

## Topic 4: Process simulation
**What the paper does.** OpenFOAM thermal model without fluid flow, 8 mm rod, h = 150/270/400 W/m2K, to 22 mm; only h = 270 run from the start.
**What standard practice requires.** h fitted or measured, runs long enough for the claimed steady state, comparison with measurement (judgement).
**Assessment.** Gap. The model is a fair qualitative aid to show sensitivity to heat extraction. It does not reach steadiness in depth and does not represent the gas jets; predicted PDAS is about half the measured value.
**Claims affected.** C-02, C-04, C-05, C-06.
**What would close it.** Longer runs with a fitted, spatially localized h.

## Topic 5: Composition and heat treatment
**What the paper does.** EPMA points (Table I), profiles (Figs. 12, 16), maps (Fig. 17); five heat-treatment samples (Table II).
**What standard practice requires.** Stated standards and totals; agreement with nominal composition [C-007]; incipient-melting check [C-009].
**Assessment.** Gap for absolute composition: Co and Ta differ between Table I, Fig. 16 and Fig. 12; map averages shift on heat treatment. Sound for the qualitative result: the DS control under the same 10 h cycle retains eutectic while the L-DED sample does not. No calorimetry; only one reduced cycle.
**Claims affected.** E-02, E-03, F-04, F-05, F-06, F-07.
**What would close it.** EPMA standards and grid analysis, DSC, a time series.

## Topic 6: Availability
**What the paper does.** Data and codes on request (p.32).
**What standard practice requires.** Deposited data and code (C-AVAILABILITY).
**Assessment.** Gap. EBSD data would settle the central question.
**Claims affected.** D-04, B-01.
**What would close it.** Deposit EBSD, IR frames and extraction scripts.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code deposited | departs | Topic 6 |
| P-2 | Uncertainties with stated basis | departs | B-02, E-05; Topic 2 |
| P-3 | Instrument calibration described | departs | Topics 2, 5 |
| P-4 | Single-factor cooling control | departs | D-07; Topic 3 |
| P-5 | Protection against expectation | not enough detail to tell | Topic 3 |
| P-6 | Processing steps described | departs | B-01 |
| P-7 | Unprocessed maps shown | departs | D-04; Topic 1 |
| P-8 | Number of builds stated | departs | D-07 |
| P-9 | Effects larger than scatter | departs | D-10, C-05 |
| P-10 | Independent lines of evidence | complies | D-04 (macro-etch and EBSD), with limits |
| P-11 | Conclusions match results | departs | D-11, C-04 |
| P-12 | Values against nominal | departs | E-03 |
| P-13 | Consistent samples, recomputable numbers | complies | F-05, G-03 recomputed; E-03 small differences |
| P-14 | Figures match text | departs | B-03, B-04, C-02, D-09 |
| P-15 | Separate panels, separate data | complies | uncooled trace repeated in Figs. 4 and 9 as labelled |
| P-16 | Full orientation shown | departs | Topic 1 |
| P-17 | IR emissivity and depth justified | departs | Topic 2 |
| P-18 | EPMA self-consistent | departs | Topic 5 |
| P-19 | Model domain, calibration, validation | departs | Topic 4 |
| P-20 | Minimum time and incipient melting | departs | Topic 5 |

## Effect on verdicts
No verdict changed in this phase.
