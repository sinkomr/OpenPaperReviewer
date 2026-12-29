# Phase 5: Methods deep-dive

Requirements stated below without a citation id are the reviewer's judgement, not a verified standard.

## Topic 1: Growth and sample selection

**What the paper does.** UHV sputtering at 650 °C, in situ anneal at 1000 °C; anneal times 0-25 h; the two films reported are those that showed a single variant (Sec. II A).

**What standard practice requires.** Show the series, or state its size and outcomes.

**Assessment.** Sound description of growth conditions and base pressure. Gap: selection on the outcome, one film per orientation, anneal time differs between orientations.

**Claims affected.** F-01, F-02

**What would close it.** Pole figures for every film in the series and a repeat growth.

## Topic 2: Pole figures

**What the paper does.** Pole figures of one film and one substrate reflection, plotted as linear colour maps with floors of 50 and 100 CPS (Figs. 3a, 4a).

**What standard practice requires.** φ scans or pole figures with stated counting time and background, on a scale that shows the noise, with a minority-variant limit; [C-001] used φ scans and a {110} pole figure.

**Assessment.** Sound: substrate poles recorded on the same mount give an internal azimuth reference. Gap: film spots are near the floor, no limit, no centre pole, one unexplained spot.

**Claims affected.** B-01, B-04, C-02

**What would close it.** Logarithmic φ scans with a quoted twin or variant fraction limit.

## Topic 3: X-ray reflectivity

**What the paper does.** Three-layer fit with vendor software; thickness, density, roughness tabulated (Fig. 5).

**What standard practice requires.** Optical constants, fit range, residuals and parameter correlations; densities consistent with other knowledge.

**Assessment.** Gap: densities are inconsistent with the lattice parameters and with the plotted data (figures/xrr_density_check.png; calculation uses an estimated Ta δ of 3.94e-5 at 16.6 g/cm3, not tabulated constants). The thicknesses agree with the fringes.

**Claims affected.** D-01, D-02

**What would close it.** Refit with verified constants; independent areal density (RBS).

![Reflectivity data against two calculations](figures/xrr_density_check.png)

*Black: data digitized from Fig. 5 of Price et al., arXiv:2612.04013v1, scaled to the plateau. Red: a Parratt calculation by this review with the paper's tabulated parameters. Blue dashed: the same with bulk Ta density.*

## Topic 4: Rocking curves

**What the paper does.** As-measured ω widths; (110) decomposed into Voigt, Lorentzian-squared and satellite components (Sec. II B).

**What standard practice requires.** Show the fit and residuals; give uncertainties; show the substrate curve used as control.

**Assessment.** Sound: line shape is visible directly; resolution bound is stated. Gap: resolution unit missing, fit not shown, ratio sensitive to model, substrate curve not shown.

**Claims affected.** C-03, C-05, C-06

**What would close it.** Fit overlay with parameters and the Al2O3 11-20 curve.

## Topic 5: DFT interface models

**What the paper does.** Six 1×1 (111) models with 16 Ta layers; one (110) model with 3 Ta layers; formation energy by Eqs. (1)-(3).

**What standard practice requires.** An interface energy independent of how much bulk film is in the cell; models with the measured registry; convergence tests; structure files.

**Assessment.** Sound: (111) set compares three placements and two terminations consistently. Gap: the μTa term, the unequal cells, the rotated (110) model, no convergence tests or files.

**Claims affected.** E-02, E-03, E-05, E-09

**What would close it.** Recalculate as described in E-02 and E-05.

![Model M orientation against the measured registry](figures/model_m_orientation.png)

*Directions of the Ta net relative to Al2O3 [0001], drawn by this review from atom positions read off Fig. 8a of Price et al., arXiv:2612.04013v1; left, the registry the paper measures.*

## Topic 6: Lattice parameters, strain and consistency between techniques

**What the paper does.** d-spacings from coupled scans, RSMs and asymmetric reflections.

**What standard practice requires.** Alignment referenced to substrate peaks; asymmetric RSM for in-plane strain.

**Assessment.** Sound: XRD, RSM, Laue fringes and XRR thickness agree (47 nm). Gap: in-plane strain not determined; XRR density disagrees with XRD.

**Claims affected.** C-08, F-05

**What would close it.** Asymmetric RSMs.

## Topic 7: AFM

**What the paper does.** Contact-mode topographs and line profiles (Fig. 6).

**What standard practice requires.** State calibration and levelling; identify steps from terraces.

**Assessment.** Sound for (110) terraces. Gap: (111) steps and islands are over-read.

**Claims affected.** D-03, D-04, D-05

**What would close it.** Higher-resolution (111) images; step histogram.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Data on request only; no structure files; Topic 6 |
| P-2 | recomputation of quoted numbers | complies | A-03, B-05, C-08; exceptions in D-02, E-03; Topics 3, 5 |
| P-3 | number of films per result | departs | One film per orientation; series not shown; Topic 1; F-01, F-02 |
| P-4 | same samples and values | complies | Two films throughout; arXiv listing abstract is reworded; 00_extraction |
| P-5 | figures match text | departs | No central pole; no (111) terraces; B-04, D-04 |
| P-6 | independent lines of evidence | departs | Interface claims rest on XRR fit and DFT only; D-01, E-05 |
| P-7 | alternatives tested | departs | Minority variants below floor; chemistry untested; B-01, C-02, F-03 |
| P-8 | variant counting method | departs | Linear scale, film spots near floor; Topic 2 |
| P-9 | variant detection limit | departs | None given; Topic 2 |
| P-10 | control measurements | departs | Substrate rocking curve and controls not shown; C-06, F-03 |
| P-11 | selection of reported films | departs | Films chosen for single variant; others not shown; Topic 1 |
| P-12 | uncertainties stated and carried | departs | Widths and ratio lack uncertainty; XRR errors are fit errors; Topics 3, 4 |
| P-13 | conclusions matched to results | departs | 'Structurally specified interfaces' exceeds results; F-01 |
| P-14 | rocking curve fit shown | departs | No fit curve drawn; Topic 4 |
| P-15 | XRR model selection | departs | No residuals or two-layer comparison; Topic 3 |
| P-16 | XRR density consistency | departs | 12 versus 16.4-16.6 g/cm3; Topic 3; D-02 |
| P-17 | implausible values explained | departs | Deficit only compared with own earlier work; D-02 |
| P-18 | AFM calibration and steps | departs | Neither calibration nor levelling stated; Topic 7 |
| P-19 | DFT convergence and structures | not enough detail to tell | Cutoff and k-mesh given; no tests or files; Topic 5 |
| P-20 | interface energy definition | departs | Slope in μTa set by Ta atom count; Topic 5; E-02 |
| P-21 | like-for-like comparison | departs | 3 vs 16 Ta layers; different sapphire faces; E-03 |
| P-22 | model matches measured registry | departs | Model M rotated; E-05 |
| P-23 | bonding analysis depth | not enough detail to tell | ELF only; E-06 |
| P-24 | oxygen migration sampling | departs | Two configurations, no barriers; E-07, E-08 |
| P-25 | direct interface chemistry | departs | No EELS, XPS or SIMS; D-01, F-01 |
| P-26 | processing steps described | departs | Fit ranges, backgrounds, step sizes missing; Topics 2-4, 7 |
| P-27 | raw data shown | departs | Pole figures shown only as thresholded maps; Topic 2 |
| P-28 | robustness to processing | departs | Ratio depends on tail model and weighting; C-05 |
| P-29 | instrument calibration | not enough detail to tell | Alignment by substrate peaks only; Topics 6, 7 |
| P-30 | strength against claim size | not applicable | No claim rated tier 3; 02_claims_registry |
| P-31 | duplicated panels | complies | No duplication seen; - |
| P-32 | scatter fits measurement | complies | Data show counting noise; fits are labelled; - |

## Effect on verdicts

No verdict changed.
