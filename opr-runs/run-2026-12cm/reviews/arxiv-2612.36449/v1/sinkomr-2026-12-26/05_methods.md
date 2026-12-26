# Phase 5: Methods deep-dive

## Topic 1: Loading, controls and sampling

**What the paper does.** One powder; a W-gasketed DAC with silicone oil against a Cu-gasketed RDAC without medium; compression to P4, rotations at P5 and P7; radial scans (Secs. II, III.1).

**What standard practice requires.** A comparison that changes one thing at a time, with repeats [C-004].

**Assessment.** Sound: the same powder and three probes under both conditions, with radial mapping. Gap: medium, gasket and anvils change together, the onset is reached without rotation, one loading is reported, and EXAFS and Raman states are not tied to named load states.

**Claims affected.** B-03, B-04, B-06, B-08.

**What would close it.** A compression-only and a torsion run in one gasket, repeated, with a table of states.

## Topic 2: Phase fractions and pressures from XRD

**What the paper does.** Lattice-parameter pressures, fractions from refinements, c threshold 0.01 (Sec. III.1.2).

**What standard practice requires.** Stated refinement method, uncertainties and detection limit [C-004].

**Assessment.** Gap. Fig. 2b at 3.1 GPa, Fig. 4 and the text's P5 values disagree; no uncertainty or detection limit is given.

**Claims affected.** B-03, B-06, B-10, D-02.

**What would close it.** One table of c, pressure in each phase and uncertainty per state and radius, with fits.

## Topic 3: Lattice-strain stress analysis

**What the paper does.** Singh analysis of Ge-I at the culet centre (Eqs. 1-12, Fig. 5).

**What standard practice requires.** State the stress weight and constants [C-008] [C-009].

**Assessment.** The method is standard and the linear fits of Fig. 5a are good. Gap: the plotted values are half of what Eq. 12 gives.

**Claims affected.** C-01, F-04, G-03, G-04.

**What would close it.** Restate alpha and constants and recompute.

## Topic 4: Line-profile analysis

**What the paper does.** Modified Williamson-Hall fits (Eqs. 13-18, Fig. 6).

**What standard practice requires.** Instrumental correction, consistent units, stated contrast factors [C-010].

**Assessment.** Gap: axis units conflict with Fig. 2b peak widths; intercepts do not give the plotted domain sizes; instrumental function, C and q are not reported.

**Claims affected.** C-04, C-05, C-06.

**What would close it.** Published widths, instrumental standard and fit parameters.

## Topic 5: Kinetics

**What the paper does.** One-parameter fit to four centre points (Fig. 9).

**What standard practice requires.** Several p-q paths [C-004].

**Assessment.** Gap: path independence untested; B, w and q0 unreported.

**Claims affected.** D-01 to D-04.

**What would close it.** Kinetics on two or more distinct paths.

## Topic 6: Raman inversion and EXAFS fitting

**What the paper does.** A lognormal grain-stress line-shape model (Fig. 11); two-structure EXAFS fits with fixed coordination, S0^2 and Delta E0 (Figs. 12, 13); seven-angle glitch removal.

**What standard practice requires.** Validation of an inversion on a known case; fit statistics and correlations.

**Assessment.** Sound: the angle-series glitch removal and fixing S0^2 and Delta E0 at ambient are reasonable. Gap: the Raman model gives up to 5 GPa under silicone oil where XRD gives 0.1 GPa, and no parameters or uncertainties are given; EXAFS reports no R-factors, fractions or correlations.

**Claims affected.** F-02, F-03, G-01 to G-05.

**What would close it.** Model validation, parameter tables, fit statistics.

## Topic 7: Texture and OR

**What the paper does.** E-WIMV textures from 2D XRD; correlation search between orientation distributions (Figs. 7, 8, Eqs. 19-20).

**What standard practice requires.** Grain-resolved orientations, or a null test for a statistical OR (unverified judgement).

**Assessment.** The textures are shown clearly. Gap: no score, alternative maxima or null.

**Claims affected.** E-03, E-04.

**What would close it.** Randomized-texture control; grain-pair measurements.

## Topic 8: Availability and reporting

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for the main results in a repository.

**Assessment.** Gap: none of the fits can be repeated.

**Claims affected.** All fitted quantities.

**What would close it.** Deposit integrated patterns, spectra and fit files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 8 |
| P-2 | Uncertainties and calibration | departs | B-10, D-03; Topic 2 |
| P-3 | Controls and alternatives | departs | D-02, F-02; Topic 1 |
| P-4 | Processing described and robust | not enough detail to tell | Topics 4, 6 |
| P-5 | Evidence matches claim size | departs | F-03, G-04, H-02 |
| P-6 | Internal agreement and recomputation | departs | B-10, C-01, C-05, F-04 |
| P-7 | Number of independent loadings | not enough detail to tell | Topic 1 |
| P-8 | Stress follows stated equation | departs | C-01; Topic 3 |
| P-9 | Line-width units and correction | departs | C-04, C-05; Topic 4 |
| P-10 | Kinetics over distinct paths | departs | D-02; Topic 5 |
| P-11 | OR grain-level or null-tested | departs | E-04; Topic 7 |
| P-12 | Raman inversion validated | departs | F-03; Topic 6 |
| P-13 | EXAFS constrained and consistent | not enough detail to tell | G-01, G-02; Topic 6 |

## Effect on verdicts

No verdict changed.
