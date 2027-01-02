# Phase 5: Methods deep-dive

## Topic 1: Magnetotransport and AHE extraction

**What the paper does.** Rxy(Bz) antisymmetrized, linear high-field background removed, Delta R_AH and Hc read from loops (pp. 7-10; SI p. 4).
**What standard practice requires.** A stated field range for the linear fit, demonstrated saturation, a stated TC criterion (unverified judgement, P-17, P-18).
**Assessment.** Sound: raw loops are shown for all five devices. Gap: TC rule as stated does not reproduce Table 1; the FL 10 K loop is not saturated or closed; uncertainties have no origin; currents per device are not given.
**Claims affected.** B-05, B-08, B-04.
**What would close it.** Per-device fits, high-field sweeps, raw data.

## Topic 2: Samples and controls

**What the paper does.** One device per WTe2 thickness; hBN-capped except FL; anneal 280 C (2L 320 C); pristine-CGT annealing and graphene micromagnetometry controls.
**What standard practice requires.** A control that differs only in the feature claimed to matter (C-CONTROLS 1).
**Assessment.** Sound: micromagnetometry excludes stray fields and shows annealing does not change the coercivity of isolated CGT. Gap: no unannealed CGT/WTe2 device, no annealed CGT/non-WTe2 contacted device, and the only TC outlier differs in encapsulation.
**Claims affected.** C-04, C-06, B-04, E-01.
**What would close it.** Matched annealed and unannealed stacks; a second encapsulated FL device.

## Topic 3: Electron microscopy

**What the paper does.** HAADF, EDS, Atomap column fitting of one bulk-device image (SI pp. 8-12).
**What standard practice requires.** Drift and distortion correction and an uncertainty for sub-per-cent strain (unverified judgement, P-19).
**Assessment.** Sound for layer structure and the absence of gross interdiffusion in three devices. Gap: strain evidence (D-04); WTe2 not imaged in two devices.
**Claims affected.** A-03, A-06, D-04.
**What would close it.** Orthogonal-scan or 4D-STEM strain maps with reference.

## Topic 4: DFT, exchange and atomistic simulation

**What the paper does.** SIESTA PBE+U (1 eV) with SOC, TB2J, Vampire 50×50×1 nm (SI p. 5).
**What standard practice requires.** Supercell, mismatch, twist and constraints stated; consistent series (unverified judgement, P-20, P-21).
**Assessment.** Sound: code, functional, k-mesh, U scan described. Gap: no cell; strain possibly set by commensurability; Fig. S16 disagrees with Table S2; carrier sign ambiguous; U-scan results not shown.
**Claims affected.** D-03, D-05, D-06, D-07, D-08, C-08, E-01.
**What would close it.** Structure files, inputs, and the calculations listed in the synthesis.

## Topic 5: Consistency between techniques

**Assessment.** Strain: 0.8% (STEM) against 3.4% (DFT). TC: 175 K (model) against 93-155 K (transport). Hc: device and reference measured by different methods. Charge transfer: computed only.
**Claims affected.** D-04, D-05, B-06, D-02.
**What would close it.** Quantitative comparison with uncertainties.

## Topic 6: Replication, uncertainty and availability

**Assessment.** Gap: one device per condition, one strain image, one micromagnetometry flake; no data or code statement, though the analysis depends on TC and Hc constructions and unpublished DFT structures.
**Claims affected.** B-03 to B-06, D-03.
**What would close it.** Repeat devices; deposit raw Rxy, Rxx, STEM images and DFT inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | Topic 6 |
| P-2 | same values everywhere | departs | A-03, A-06, B-04, D-05 |
| P-3 | recomputable numbers | departs | B-07, B-09, C-08 |
| P-4 | figures match text | departs | B-05, B-14, D-08 |
| P-5 | separate panels, separate data | complies (no duplication noticed by eye) | Figs. 2, 3, S5, S8 |
| P-6 | controls | departs | C-01 to C-04 |
| P-7 | alternatives tested | departs | C-04, C-06, E-01 |
| P-8 | tier-3 evidence strength | departs | E-01, E-02 |
| P-9 | independent evidence | departs | E-01; A-05 complies |
| P-10 | conclusions match results | departs | B-04, E-02 |
| P-11 | values against benchmarks | departs | F-01, F-02, E-03 |
| P-12 | processing described | departs | B-05, B-15 |
| P-13 | unprocessed data | complies | Figs. 3, S10 |
| P-14 | sample numbers | departs | Topic 6 |
| P-15 | uncertainties | departs | B-05, D-04 |
| P-16 | calibration | not enough detail to tell | Topic 3 |
| P-17 | TC criterion | departs | B-05 |
| P-18 | saturation | departs (FL 10 K) | B-08 |
| P-19 | STEM drift correction | not enough detail to tell | D-04 |
| P-20 | supercell and strain | departs | D-03 |
| P-21 | doping series consistency | departs | C-08, D-06 |

## Effect on verdicts

No verdict changed.
