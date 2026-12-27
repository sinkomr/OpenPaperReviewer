# Phase 5: Methods

## Topic 1: Structure and strain

**What the paper does.** XRD theta-2theta and phi scans; c(t) fitted with a two-length profile (pp.4, 10).

**What standard practice requires.** A strain statement needs in-plane and out-of-plane constants, usually from reciprocal-space maps; [C-002] infers the in-plane value under a stated assumption.

**Assessment.** Sound for epitaxy and c. Gap: no in-plane constant, no depth resolution, so "strain" and the profile c(z) are inferred.

**Claims affected.** A-02, A-08, B-02, F-01, F-06.

**What would close it.** Reciprocal-space maps per thickness; depth-resolved diffraction or TEM strain analysis.

## Topic 2: Switching

**What the paper does.** 50 us pulses, Rxy read-out, fields of both signs (p.5).

**What standard practice requires.** Field-sign reversal as a check; device count and definitions of SR and Jc.

**Assessment.** Sound for the polarity observation: the loops reverse with Hx and nearly vanish at zero field. Gap: one film per thickness, SR and Jc undefined, 6 nm SR disagrees with its loop.

**Claims affected.** B-01, B-02, B-03.

**What would close it.** Definitions, replicate devices.

## Topic 3: Harmonic Hall analysis

**What the paper does.** Eq. (1), Eq. (2), linear fits through the origin (pp.6-7).

**What standard practice requires.** Planar Hall correction when the planar Hall ratio is not negligible [C-001]; check of thermal signals; uncertainties.

**Assessment.** Sound: the sign change agrees with switching. Gap: no planar Hall or thermal treatment, no FL values, no uncertainties in text, V2w offsets not discussed, KU implied by the V1w curvature not reconciled with VSM.

**Claims affected.** A-07, C-01 to C-05.

**What would close it.** Planar Hall measurement, table of H_DL, H_FL, xi and uncertainties.

## Topic 4: Controls for the origin of the torque

**What the paper does.** Argues against DMI, out-of-plane spin, composition gradient (p.8, S3-S5).

**What standard practice requires.** Controls that vary one asymmetry at a time, including the interfaces.

**Assessment.** Gap: controls are in an unavailable supplement; interfaces (GaAs below, Al cap above) are not varied; no composition depth profile.

**Claims affected.** D-02 to D-06, F-05.

**What would close it.** Cap and buffer variation at fixed thickness; SIMS or STEM-EDS profiles.

## Topic 5: Gradient model

**What the paper does.** Eq. (3)-(5), sign of dc/dz used as sign of the torque (p.11).

**What standard practice requires.** The net torque from a depth-dependent spin Hall source follows from the whole profile and its boundaries, as in the boundary-difference form of [C-002].

**Assessment.** Gap, decisive: the derivative changes sign at z = 5.3 nm, but c(t) - c(0) is positive for all t and the top-bottom asymmetry flips only between 10 and 20 nm. Eq. (3)-(4) are themselves algebraically correct and the fit reproduces; Eq. (5) prints t where z is meant in one exponent.

**Claims affected.** F-02, F-03, F-05, F-07.

**What would close it.** Drift-diffusion solution with sigma_SH(c(z)) and interface boundary conditions for each thickness.

## Topic 6: First-principles calculation

**What the paper does.** FPLO, Wannier linear response; c varied at fixed a (pp.3, 9).

**What standard practice requires.** Stated disorder model, lattice constraint, k-mesh convergence, tensor component (unverified judgement).

**Assessment.** Trend shown; details are in missing S6 and S7; volume and tetragonality change together.

**Claims affected.** E-04, E-05, F-04.

**What would close it.** S6, S7; constant-volume check.

## Topic 7: Availability

**What the paper does.** No data or code statement; seven supplementary items not provided.

**What standard practice requires.** Deposited data and supplement.

**Assessment.** Gap.

**Claims affected.** A-07, D-03, D-04, D-06, E-05.

**What would close it.** Post the supplement and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Analysis described to repeat | departs | B-03, C-01; Topic 3 |
| P-3 | Uncertainties on headline values | departs | C-04, F-01 |
| P-4 | Calibration and geometry | not enough detail to tell | Topic 3 |
| P-5 | Control without the effect | not enough detail to tell | D-02, D-06 |
| P-6 | Alternatives tested by measurement | departs | Topic 4 |
| P-7 | Conclusions match results | departs | F-06, F-07, D-08 |
| P-8 | Independent lines of evidence | complies for polarity; departs for mechanism | C-03, F-05 |
| P-9 | Values consistent across paper | departs | C-05, B-03, A-07, D-08 |
| P-10 | Number of films or devices | departs | Topic 2 |
| P-11 | Fit parameters and scatter | departs | F-01, C-04 |
| P-12 | In-plane lattice constant | departs | Topic 1 |
| P-13 | Planar Hall correction | departs | C-01; Topic 3 |
| P-14 | Net gradient torque from whole profile | departs | F-02; Topic 5 |
| P-15 | SHC calculation details | not enough detail to tell | E-04; Topic 6 |

## Effect on verdicts

No verdict changed.
