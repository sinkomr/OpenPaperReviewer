# Phase 5: Methods

## Topic 1: Growth and in-vacuum transfer

**What the paper does.** MBE Bi2Se3 on sapphire with two recipes, transfer under UHV, room-temperature sputtering (Sec. II).
**What standard practice requires.** Stated growth conditions and structural checks.
**Assessment.** Sound: recipes, AFM statistics and XRD are shown. Gap: one wafer per condition apparently; sputter rates and thickness calibration are not given.
**Claims affected.** A-01, A-02, A-12.
**What would close it.** Rates, calibration films, number of growths.

## Topic 2: X-ray reflectometry and diffraction

**What the paper does.** Low-angle XRR fits on Bi2Se3; θ-2θ XRD (Fig. 3).
**What standard practice requires.** Fit of the superlattice peak with uncertainties; spurious source lines excluded [C-001].
**Assessment.** Gap: the Bragg peak is outside the Bi2Se3 fits, and the 39.88° feature is consistent with W Lα1 from the substrate, with Lα2 and Cu Kβ companions, and inconsistent with a sub-20 nm film by its width. Sound: Laue fringes and the Si reference fit.
**Claims affected.** A-04, A-05, A-07, A-08, B-10.
**What would close it.** Monochromated or offset scans; full-range fits with posteriors.

## Topic 3: STEM

**What the paper does.** One FIB lamella with and one without buffer; line profiles at and away from an edge.
**What standard practice requires.** Several edges, known viewing geometry, chemical mapping.
**Assessment.** Sound: layers are directly visible. Gap: projection through an inclined step and a difference in edge slope are not addressed.
**Claims affected.** A-09, A-10, A-11.
**What would close it.** EDS/EELS on several edges.

## Topic 4: Magnetometry and derived quantities

**What the paper does.** Buffer thickness series with Si reference and a trilayer moment calibration (Fig. 5).
**What standard practice requires.** Stated Ms, areas and uncertainties; derived values that follow from them.
**Assessment.** Sound: the series design with a no-buffer point and a Si reference is informative. Gap: Keff is 2-3 times too large for the stated HK and Ms; the Bi2Se3/Ta moment deficit is not discussed; the origin of error bars and sample numbers is not stated; the plotted loops imply HK 2.4-3 times below the Fig. 5b values (B-08).
**Claims affected.** B-01 to B-11.
**What would close it.** Recomputed Keff, a table of areas and moments, repeats.

## Topic 5: PNR modelling

**What the paper does.** Co-fit of XRR and PNR with six Langevin layers and a top-layer loss parameter (Sec. IV.B, S Sec. 2).
**What standard practice requires.** Model comparison, posteriors, resolution statement, consistency with magnetometry [C-010].
**Assessment.** Sound: an unbuffered control, corner plots, and a χ² model comparison are supplied, and the conversion factor agrees with the literature. Gap: data resolve the 1.9 nm period weakly; Mo posteriors conflict with Fig. 7h and with SQUID at intermediate fields; the unbuffered third layer is not discussed; the Langevin form is phenomenological and its conversion to HK is not specified.
**Claims affected.** C-01 to C-09.
**What would close it.** Layer-parameter tables, an → HK rule, constrained refits.

## Topic 6: Domain imaging and analysis

**What the paper does.** One XMCD-PEEM image for each of three samples, radial FFT with log-normal fit, polar MOKE loops (Fig. 8).
**What standard practice requires.** Calibrated scale, several fields, stated demagnetization, one variable at a time.
**Assessment.** Sound: maze domains are clear. Gap: scale bar and FFT axis disagree by about 3; buffer and terrace width are changed together; no topography registration.
**Claims affected.** D-01 to D-07, E-01, E-02.
**What would close it.** Calibrated field of view and a 2×2 sample set.

## Topic 7: Micromagnetics

**What the paper does.** MuMax3 on six 0.6 nm layers (S Sec. 3).
**What standard practice requires.** Measured parameters and length scales matching experiment.
**Assessment.** Gap: wrong KU, DMI forced, domains more than ten times too small.
**Claims affected.** D-08.
**What would close it.** Rerun with corrected inputs.

## Topic 8: Consistency between techniques

**Assessment.** SQUID and PNR agree for Ta, not for Mo at intermediate fields; Si reference domain width differs between main text (400 ± 100 nm) and supplement (about 600 nm); Fig. 7c,d moment units and the text's references to Fig. 5(f), Fig. 3(d), Fig. 1(b) and Fig. 4(f) are wrong.
**Claims affected.** C-06, D-07.
**What would close it.** Correct labels; one value per quantity.

## Topic 9: Availability

**Assessment.** ISIS raw-data DOIs are given; the processed-data and model repository is "TBD". The Co XAS spectrum is supplied (S Fig. 2).
**Claims affected.** E-06.
**What would close it.** The repository DOI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Sample numbers and error bars | departs | Topic 4; B-09 |
| P-2 | No-buffer and Si controls | complies | C-03; Topic 4 |
| P-3 | One variable at a time | departs | D-06 |
| P-4 | All fitted layers reported | departs | C-09, C-02 |
| P-5 | PNR resolution and consistency | departs | Topic 5 |
| P-6 | Spurious XRD lines | departs | A-07 |
| P-7 | Moment against calibration | departs | B-01 |
| P-8 | Derived values recomputable | departs | B-08, D-08 |
| P-9 | XRR covers superlattice peak | departs | A-04 |
| P-10 | STEM projection and mapping | departs | A-10 |
| P-11 | Demagnetization, fields, topography | not enough detail to tell | Topic 6 |
| P-12 | Scale bar against FFT axis | departs | D-03 |
| P-13 | Simulation inputs and scale | departs | D-08 |
| P-14 | Torque or transport data | departs | E-01, E-03 |
| P-15 | Data and supplement available | departs | E-06 |
| P-16 | Citations say what is claimed | departs | F-01, F-02 |

## Effect on verdicts

No verdict changed.
