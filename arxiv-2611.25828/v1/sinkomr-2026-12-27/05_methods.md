# Phase 5: Methods deep-dive

## Topic 1: DPC and 4D STEM centre-of-mass imaging

**What the paper does.** Segmented-detector DPC (Talos, 200 kV) and nanobeam 4D STEM (ARM200F, 3 mrad), p.9; vector maps in Figs. 1, 2a, 3, 4, S4.1.

**What standard practice requires.** A stated scan–detector rotation calibration, treatment of descan, tilt and thickness, and a reference region (logic: each of these moves or rotates the centre of mass).

**Assessment.** Sound: two instruments, two apertures. Gap: no rotation calibration, no reference region, no collection angles.

**Claims affected.** A-05, B-01, D-01.

**What would close it.** Report the calibration and show the same identified region at several scan rotations.

## Topic 2: Multislice ptychography and displacement analysis

**What the paper does.** 300 kV, 20.2 mrad, 0.4 nm slices, five probe modes, PtyRAD, Atomap, mean shift removed (p.9).

**What standard practice requires.** A stated depth resolution and a simulated control with known structure [C-003], [C-004].

**Assessment.** Sound: acquisition and reconstruction settings are given; the profile is consistent on both sides. Gap: depth resolution not stated or tested; displacements are fitted where two lattices are superposed; one dataset, twist angle not given.

**Claims affected.** C-01, C-02, C-03.

**What would close it.** Abrupt-boundary and relaxed-model simulations through the same pipeline.

## Topic 3: Image-contrast modelling

**What the paper does.** Tight-binding transport with Hairy Probes (S8).

**What standard practice requires.** Fast-electron wave propagation with the experimental parameters [C-004].

**Assessment.** Gap: the model is for a different physical process.

**Claims affected.** B-05, B-06.

**What would close it.** Multislice DPC and 4D STEM simulation reproducing sense, period and BF/DF reversal.

## Topic 4: CD-SHG

**What the paper does.** 800 nm, NA 0.85, back reflection, ellipticity above 0.95, two sample azimuths (p.9–10, S10).

**What standard practice requires.** Symmetry: a chiral response of one spot is invariant under rotation about the beam (argument in D-04).

**Assessment.** Sound: a rotation control was done and ellipticity is reported. Gap: the control shows a sign reversal, read as support; no bulk or untwisted reference, same-spot registration or tilt tolerance.

**Claims affected.** D-04, D-05, D-06, D-07, D-08.

**What would close it.** Azimuth series on one marked spot with tilt control and reference samples.

## Topic 5: Elasticity and polarisation modelling

**What the paper does.** Harmonic ansatz, anisotropic finite elements, piezoelectric and isotropic flexoelectric terms (S6, S9).

**What standard practice requires.** Stated inputs, and sensitivity to unmeasured coefficients.

**Assessment.** Sound: inputs are listed, amplitude arithmetic reproduces, the flexoelectric tensor is declared unknown. Gap: the isotropic flexoelectric term vanishes for the dominant mode; no sensitivity range; the FEM box (9×8×5 nm) has no stated condition on the far face.

**Claims affected.** E-02, E-03.

**What would close it.** A sensitivity study of μ and depth-resolved polarisation plots.

## Topic 6: Strain mapping and map registration

**What the paper does.** Strain and rotation maps in Figs. 2a and S5.1; no method is described.

**What standard practice requires.** Method, reference lattice, precision and registration.

**Assessment.** Gap.

**Claims affected.** B-03, B-04.

**What would close it.** A methods paragraph and a registered overlay with the dislocation network.

## Topic 7: Samples, replication and availability

**What the paper does.** Several interfaces (56°, 21°, about 58°); polarity stated for Figs. 1 and S9; data said to be deposited.

**What standard practice requires.** A sample table with twist, polarity and number of regions per figure; a dataset identifier.

**Assessment.** Gap: twist angle missing for Figs. 1, 2, 3, S3–S5, S7, S10; no counts; no identifier. Fig. 1 has a period near 8 nm, matching neither quoted angle.

**Claims affected.** A-04, D-01, D-03, G-04.

**What would close it.** The table and the DOI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | G-04 |
| P-2 | samples named per result | departs | Topic 7 |
| P-3 | control where effect absent | departs | A-05, D-04 |
| P-4 | uncertainties and recomputation | departs | F-01 (presentation note), B-04 |
| P-5 | figures match text | departs | B-03, F-01 |
| P-6 | replication and selection | not enough detail to tell | Topic 7 |
| P-7 | instrumental alternatives measured | departs | D-01 |
| P-8 | DPC rotation and geometry | not enough detail to tell | Topic 1 |
| P-9 | Burgers vector analysis | complies | A-02 |
| P-10 | ptychography depth control | departs | C-01 |
| P-11 | strain method and registration | departs | B-03, Topic 6 |
| P-12 | contrast simulation | departs | B-05 |
| P-13 | SHG references and depth response | departs | D-05, D-06 |
| P-14 | chirality symmetry test | departs | D-04 |
| P-15 | modelled polarisation follows | departs | E-02, E-03 |
| P-16 | agreement with other systems | departs | F-05, G-01 |

## Effect on verdicts

No verdict changed.
