# Phase 5: Methods

## Topic 1: Obtaining the PSF by deconvolution

**What the paper does.** Simulates the dipole flux map with 3D-MLSI, then deconvolves it from the dipole B_z by Landweber iteration (§II C).

**What standard practice requires.** For a thin film the response kernel is the normalised stream function g of the circulating current, which the London solver already computes [C-004, C-005]. An iterative inverse should be tested against it, with the stopping index and iteration-dependence stated.

**Review calculation.** g was solved for the outline drawn in Fig. 2(a) (hole radius 25 nm, cuts 25 nm wide ending 39 nm from the hole, edges |x| + y = 175.6 nm) with the SuperScreen London solver (v0.14.0), λ_L = 100 nm, t = 50 nm, zero-thickness sheet, about 10,000 mesh sites; g = 1 in the hole. The paper takes B_z at distance h, the film's lower face, and the film extends to h + t. With the current spread uniformly over the thickness, the kernel of Eq. 2 is PSF(k) = g(k) (1 − exp(−kt))/(kt), and the flux of a µ_B z-dipole is ∫PSF B_z dA.

| Quantity | Review, thickness-averaged | Variation: w = 50 nm | Zero-thickness g | Paper |
|---|---|---|---|---|
| peak of PSF | 0.587 | 0.591 | 1 | 0.59 |
| PSF FWHM x, y (nm) | 123, 113 | 124, 116 | 101, 94 | 107, ≈ 99 |
| flux, h = 30 nm (nΦ0) | 16.9 | 17.0 | 32.1 | 17.4; ≈ 16.8 (α = 0) |
| flux, h = 5, 20, 50, 100 nm (nΦ0) | 34, 22.5, 10.1, 3.6 | 34, 22.5, 10.2, 3.6 | - | ≈ 36, 23, 9.5, 3.1 |
| flux FWHM_x, same h (nm) | 92, 102, 129, 173 | 93, 104, 129, 172 | 75, 88, 110, 152 | 84, 92, 119, 164 |

d_eff of the solution is 134-144 nm against 118 nm; the outline was read from a figure. For the measured device (approximate outline, dashed overlay of Fig. 7e, 15 nm hole) the thickness-averaged kernel has peak 0.35 and FWHM 68 x 59 nm (paper 0.32, 63 x 58 nm).

**Assessment.** Mostly sound. The paper's peak values, flux scale and widths are reproduced. Gap: the deconvolution is not tested against the kernel the simulation gives directly, and its convolution does not recover the forward model (D-06). Eq. 4 is misprinted.

**Claims affected.** A-07, A-08, A-09, C-05, D-04, D-06, D-07.

**What would close it.** Show the thickness-averaged stream function from the 3D-MLSI run beside the deconvolved map, or use it as the PSF, which removes the iteration.

## Topic 2: Absolute calibration of the simulated flux

**What the paper does.** Quotes flux per µ_B (17.4 nΦ0 at h = 30 nm) and checks d_eff two ways.

**What standard practice requires.** A comparison with a filament-loop or annulus limit [C-001].

**Assessment.** Sound on the review's check: an annulus averaged over z = h to h + t gives 17.4 nΦ0 (A-04). The paper does not say where the film sits relative to h; only the lower-face reading reproduces its values.

**Claims affected.** A-04, C-10, D-08.

**What would close it.** A sentence giving the sheet positions relative to h.

## Topic 3: Simulation convergence and geometry

**What the paper does.** 11 sheets for the main results, two for Figs. 8 and 9; digitised SEM outline for the measured device; λ_L = 100 nm in the text, 108 nm in Fig. 8.

**What standard practice requires.** Convergence in sheets and mesh; one stated parameter set (P-2, P-6).

**Assessment.** Partly sound: the λ_L sweep shows widths do not depend on it, and the d_eff of the digitised device (64 nm) agrees with [30] [C-002]. No convergence data; drawn junction width differs from the caption; the reference plane of h is ambiguous.

**Claims affected.** A-03, C-10, C-11.

**What would close it.** A convergence table and mesh coordinates.

## Topic 4: Skyrmion measurement as a test

**What the paper does.** Compares one measured flux map with two simulations on one y cut (Fig. 7j).

**What standard practice requires.** Stated zero level and filtering, uncertainty from height, residual maps, and a demonstration that the data can tell predictions apart.

**Review calculation.** B_z(r) was read from the colour map of Fig. 7(c) (peak 3.65 mT) and convolved with the thickness-averaged kernel of the approximate device outline (Topic 1): signal 2.34 mΦ0, FWHM_y 144 nm, against the paper's simulation 2.43 mΦ0 and 158 nm and the measurement 2.66 mΦ0 and 172 nm. At h = 60 nm the peak is 1.94 mΦ0. Scaling the kernel laterally by 0.7 or 1.4 gives 1.39 or 3.67 mΦ0 with FWHM_y 135 or 156 nm. So the peak depends on the probe's size more than the width does. The reading and outline are rough (no tilt, d_eff 78 nm against 62 nm measured).

**Assessment.** Partly sound. The forward model agrees with one measured feature to about 10 %; no comparison of probe widths is made, and the PSF-based curve is 29 % low.

**Claims affected.** D-06, D-08, D-09, D-10, E-01, E-02.

**What would close it.** Several skyrmions, two cuts or residual maps, h bounded independently, predictions for several probe widths.

## Topic 5: Data, code and materials

**What the paper does.** Data on request (p. 9); no code statement.

**Assessment.** Gap for checking: neither the simulated maps nor the measured map can be re-analysed without them.

**Claims affected.** D-06, D-08.

**What would close it.** Deposit the mesh, simulated maps, measured map and deconvolution script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code obtainable | departs | Topic 5 |
| P-2 | Uncertainties and calibration | departs | Topics 2, 4 |
| P-3 | Controls, known-answer test | departs | Topic 1; A-09 |
| P-4 | Processing fully stated | departs | Topics 1, 4 |
| P-5 | Claims proportional to evidence | departs | E-02, D-10 |
| P-6 | Internal consistency of values | departs | C-04, C-11, D-02, C-10 |
| P-7 | Number of objects and cuts | departs | D-08; Topic 4 |
| P-8 | PSF against stream function | departs (not shown; review's kernel agrees in peak, widths within 15 %) | Topic 1 |
| P-9 | Absolute flux against analytic | not shown in the paper; passes the review's check | A-04; Topic 2 |
| P-10 | Iteration correct and characterised | departs | A-07; Topic 1 |
| P-11 | Convolution reproduces forward model | departs | D-06 |
| P-12 | Micromagnetic parameters and period | departs | D-02 (units) |
| P-13 | Data discriminate probe widths | not enough detail to tell | Topic 4 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 revised Topics 1, 2 and 4 to include the film thickness; the verdict changes are logged in 07_verification.md.
