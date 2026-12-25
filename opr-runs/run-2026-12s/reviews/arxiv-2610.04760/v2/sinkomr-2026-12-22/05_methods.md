# Phase 5: Methods

## Topic 1: STEM-EELS acquisition and processing
**What the paper does.** Monochromated 60 kV, α 30 and β 66 mrad; power-law background; post-edge normalisation to unity (SI p. 2).
**What standard practice requires.** A calibrated loss axis, stated resolution, acquisition parameters and repeats; graphene π* lies near 285.5 eV [C-006].
**Assessment.** Gap. Layer-resolved contrast is clear and repeated in two plotted pairs. No energy calibration, zero-loss width, dose, region count or noise band; energies are about 2 eV high.
**Claims affected.** A-01, B-02, B-08.
**What would close it.** Calibration, acquisition table, difference spectra over several regions.

## Topic 2: Separating the buffer layer from its neighbours
**What the paper does.** Sums spectrum-image rows for each layer (Fig. 1).
**What standard practice requires.** A test of signal mixing from adjacent carbon (SiC, graphene), from probe tails, roughness and channeling. Unverified judgement.
**Assessment.** Gap. No reference SiC spectrum or mixing fit; an earlier linear-combination analysis is criticised but not tried on these data.
**Claims affected.** B-01, B-08, D-06, D-09.
**What would close it.** Multiple linear least squares with SiC and graphene references; show the residual.

## Topic 3: ELNES simulation and weighting
**What the paper does.** FDMNES, dipole, core hole, Ecut 2.5 eV, 0.16 eV Lorentzian; 0.44/0.56 weighting [C-013].
**What standard practice requires.** Channels consistent with dipole selection [C-001]; stated alignment; convergence.
**Assessment.** Weights recompute correctly. Gaps: the qoop channel of the flat layer carries a sharp σ*-energy peak not matched by its pz pDOS; the |q| argument is wrong (D-14); energy alignment with data is by an unexplained offset of about 1 eV; no convergence test for cluster radius.
**Claims affected.** C-01, C-02, D-06, D-14.
**What would close it.** State polarisation axes; test free-standing graphene; show convergence.

## Topic 4: What constrains the structural decomposition
**What the paper does.** Fixes 25:75 from the structure and compares by eye.
**What standard practice requires.** Variation of the ratio and of alternative models. Unverified judgement.
**Assessment.** Gap. The data are not shown to prefer this ratio. The bonded fraction itself agrees with independent work [C-007] [C-008].
**Claims affected.** D-10, D-11, D-12.
**What would close it.** Ratio scan with residuals; flat-buffer and disordered controls.

## Topic 5: Orbital-resolved analysis
**What the paper does.** Core-hole pDOS at single CB and CNB sites (Figs. 3d,e, S9-S11).
**What standard practice requires.** Ensemble statistics in a bond-aligned frame and ground-state pDOS for ground-state conclusions. Unverified judgement.
**Assessment.** Local geometry is well documented (Fig. 3c). Gaps: one site each, small splitting, final-state pDOS used for gap arguments.
**Claims affected.** E-02 to E-07, F-02, F-04, F-06.
**What would close it.** Site statistics; ground-state band structure.

## Topic 6: Availability
**What the paper does.** No data or code statement.
**Assessment.** Gap: spectrum images, structures and inputs are not available.
**Claims affected.** none directly.
**What would close it.** Deposit data, structures, FDMNES inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis detail | departs | Topic 1; A-01 |
| P-3 | Same samples and values | departs | A-02; Fig. S10 caption |
| P-4 | Recomputable numbers | departs | D-02, D-14 |
| P-5 | Figures match text | departs | B-07, D-04 |
| P-6 | Separate data | complies | B-06 (Fig. 1d and S1b differ) |
| P-7 | Controls | not enough detail to tell | D-08 |
| P-8 | Alternatives tested | departs | Topic 2 |
| P-9 | Independent evidence | departs | F-04, F-06 |
| P-10 | Conclusions matched | departs | D-12, F-07 |
| P-11 | Tier-3 evidence | departs | F-07 |
| P-12 | Values beyond benchmarks | departs | B-02 |
| P-13 | Processing described | not enough detail to tell | Topic 1 |
| P-14 | Robust to processing | not enough detail to tell | B-08 |
| P-15 | Number of spectra | departs | B-01 |
| P-16 | Scatter | not enough detail to tell | B-08 |
| P-17 | Uncertainties | departs | D-11, E-02 |
| P-18 | Energy calibration | departs | B-02 |
| P-19 | Dipole selection | departs | C-02 |
| P-20 | Ratio varied | departs | D-10 |
| P-21 | Signal mixing | departs | Topic 2 |
| P-22 | Ensemble average | departs | E-02, F-06 |

## Effect on verdicts

No verdict changed.
