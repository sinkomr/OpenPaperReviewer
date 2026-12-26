# Phase 5: Methods deep-dive

## Topic 1: Plan-view strain mapping of stacked crystals

**What the paper does.** E_xy from HAADF images, referenced to a boxed region (Fig. 1); method in fig. S2 and the supplement.

**What standard practice requires.** The same pipeline applied to a simulated rigid bilayer, unclipped scales, stated mapping window.

**Assessment.** Gap: no null is shown and two scales saturate. Sound: four twist angles give periods matching geometry.

**Claims affected.** A-04, A-06, C-09.

**What would close it.** Rigid-bilayer image simulation through the identical analysis.

## Topic 2: Through-focal depth sectioning

**What the paper does.** Fig. 3A-F at 2.8 nm focal steps from +7 to -7 nm.

**What standard practice requires.** A stated depth resolution and focus zero; through-focal HAADF has limited depth resolution at twisted oxide interfaces [C-006].

**Assessment.** Gap. The end positions lie outside a specimen about 11 nm thick. Sound: opposite strain sign on the two sides is visible and matches the model.

**Claims affected.** C-01, C-02, C-03, C-06.

**What would close it.** Depth-resolved strain from ptychographic slices with a simulated point-spread test.

## Topic 3: Ptychographic polar mapping

**What the paper does.** In-plane displacement fields from multislice ptychography at two planes (Fig. 4A-D), folded and averaged in at least some panels.

**What standard practice requires.** Reconstruction of a simulated rigid, non-polar bilayer as a null [C-002]; unaveraged maps; displacement uncertainty.

**Assessment.** Gap in the main text. Sound: ptychography resolves depth better than HAADF, and the two planes show opposite circulation, which argues against one fixed instrumental pattern.

**Claims affected.** D-01, D-02, D-04.

**What would close it.** Null reconstruction and unfolded maps with noise level.

## Topic 4: Atomistic model and out-of-plane proxy

**What the paper does.** Orb-v3 potential, 300 K average, u_z from Nb relative to Na sheets.

**What standard practice requires.** A first-principles check of the potential for the property used, and robustness of derived topology to the polarization definition.

**Assessment.** Gap in the main text (the supplement may contain checks). Sound: the model reproduces the in-plane period and rotation reversal.

**Claims affected.** E-02, E-03, E-04, E-07.

**What would close it.** DFT comparison; Q with Born effective charges.

## Topic 5: Topological analysis

**What the paper does.** Q over a Voronoi basin of each core (p. 6).

**What standard practice requires.** Integration over a full periodic cell, with all in-plane singular points classified; merons and antimerons considered [C-008].

**Assessment.** Gap: the plotted fields give |Q| = 1 per cell, not 2, and the value depends on the u_z zero (E-04). Reviewer's digitization: Fig. 4G-H colours mapped to the colour bar, sampled in 17 x 17 pixel windows (60th percentile, to reduce the effect of black arrows) at centres located from vorticity extrema in Fig. 4E-F; 4-9 sites per type per plane.

**Claims affected.** E-03, E-04, E-05, E-07.

**What would close it.** Release of the polar field and basin masks.

## Topic 6: Diffraction

**What the paper does.** Compares experimental SAED with a rigid-model simulation (Fig. 2C-D).

**What standard practice requires.** Inclusion of multiple scattering between the layers [C-007].

**Assessment.** Gap.

**Claims affected.** B-01.

**What would close it.** Multislice simulation of rigid and relaxed stacks.

## Topic 7: Replication, uncertainty and availability

**What the paper does.** One twist angle for depth, polar and topology work; no uncertainties; data said to be in the text or supplement; code on request.

**What standard practice requires.** Numbers of samples and regions; uncertainties; deposited data and code.

**Assessment.** Gap.

**Claims affected.** A-04, F-07.

**What would close it.** Deposit of image stacks, reconstructions, model coordinates and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | analysis reproducible | not enough detail to tell | Topic 7; C-07 |
| P-3 | same samples and values | complies | 00 section 4 |
| P-4 | numbers recompute | departs | A-01, A-05, E-04 |
| P-5 | figures match text | departs | C-03, D-03 |
| P-6 | separate panels distinct | complies | no duplicate seen by eye |
| P-7 | null control | departs | C-09, D-01 |
| P-8 | protection against expectation | not enough detail to tell | Topic 7 |
| P-9 | alternatives measured | departs | B-01, C-09, E-05 |
| P-10 | tier-3 evidence strength | departs | E-05 |
| P-11 | independent evidence | departs | E-05, E-01 |
| P-12 | conclusions match results | departs | F-07, E-08 |
| P-13 | values beyond limits | complies | strain and u_z are not anomalous |
| P-14 | processing described | not enough detail to tell | Topics 1, 3 |
| P-15 | unprocessed data | departs | D-04 |
| P-16 | robust to choices | departs | E-02, E-04 |
| P-17 | number of samples | departs | Topic 7 |
| P-18 | choices disclosed | not enough detail to tell | Topic 7 |
| P-19 | scatter fits method | not enough detail to tell | model panels are smooth as expected; experimental folding unclear |
| P-20 | uncertainties stated | departs | Topic 7 |
| P-21 | uncertainties propagated | departs | E-07 |
| P-22 | calibration | not enough detail to tell | C-05 |
| P-23 | depth resolution | departs | Topic 2 |
| P-24 | rigid-bilayer null | departs | Topic 3 |
| P-25 | double diffraction | departs | Topic 6 |
| P-26 | whole-cell topology | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
