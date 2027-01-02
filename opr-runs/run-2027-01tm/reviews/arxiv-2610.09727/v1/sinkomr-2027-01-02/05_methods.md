# Phase 5: Methods deep-dive

## Topic 1: First-principles AHC and VCA

**What the paper does.** PBE with SOC; VCA pseudopotential mixing; Wannier interpolation, 200^3 grid with adaptive refinement (p. 20-21).

**What standard practice requires.** Dense and adaptively refined k sampling [C-009]; validation of VCA against explicit cells [C-008].

**Assessment.** Sound sampling procedure, and sigma_yz alone survives as symmetry requires. Gaps: no convergence figure; VCA and supercells differ by large factors (603 against 310 S/cm at 4.17 %; 323 against 126 at 8.33 %); no statement of lattice constants or of U.

**Claims affected.** B-01, B-05, D-01.

**What would close it.** Rigid-band comparison, configurational sampling, stated structures.

## Topic 2: Film composition

**What the paper does.** Gives nominal sublayer thicknesses and sputter powers only (p. 15).

**What standard practice requires.** Measured composition, since about 1 % Mn matters [C-002].

**Assessment.** Gap. Calculation from bulk number densities (Mn in Mn3Sn: 6 / 125.9 A^3 = 0.0477 A^-3; bcc Cr: 2 / 23.99 A^3 = 0.0834 A^-3), assuming all deposited Cr counts on the Mn sublattice:

| t1 / t2 (nm) | Cr/(Mn+Cr) |
|---|---|
| 2.4 / 0.13 | 8.7 % |
| 2.4 / 0.15 | 9.9 % |
| 2.4 / 0.3 | 18 % |
| 2.4 / 0.6 | 30 % |
| 1 / 0.15 | 21 % |

A 20 % error in the Cr to Mn3Sn deposition ratio moves the 30 % value to about 26-34 %. The preprint's XPS values [C-001] are higher: 26 % (t2 = 0.3) and 42 % (t2 = 0.6); XPS is surface sensitive and may not give bulk values. Either estimate exceeds the calculated 4-6 % optimum.

**Claims affected.** E-11, E-12, A-02.

**What would close it.** ICP-OES or STEM-EDS for every film.

## Topic 3: Multilayer structure

**What the paper does.** Infers full intermixing from weak or absent XRR periodicity.

**What standard practice requires.** A probe with contrast between the layers.

**Assessment.** Gap. Electron densities: Mn3Sn 2 f.u. x 125 e / 125.9 A^3 = 1.99 e/A^3; Cr 48 e / 23.99 A^3 = 2.00 e/A^3. Including approximate Cu K-alpha f' values (Mn -0.5, Cr -0.2, recalled, not looked up) gives about 1.96 and 1.99. Unverified judgement on the dispersion values; the near match of electron densities is arithmetic from the cell volumes. Sputtered films need not have bulk densities, and the preprint [C-001] itself presumes the multilayers remain compositionally modulated.

**Claims affected.** E-13.

**What would close it.** STEM-EDS, SIMS or neutron reflectivity.

## Topic 4: Transport and data processing

**What the paper does.** Zero-field Hall value from loop remanence; sigma_xy = -rho_xy/rho_xx^2 (Eq. text, p. 18).

**What standard practice requires.** The inversion as used is standard [C-010]; rho_xx(T) should be shown.

**Assessment.** Partly sound. Loops are shown. rho_xx is not; no uncertainties; no repeat films or devices; antisymmetrization is not described.

**Claims affected.** E-07, E-09, E-10.

**What would close it.** rho_xx(T), replicated films, processing steps.

## Topic 5: Consistency and provenance

**What the paper does.** Presents Sec. II.D as the test of the calculations.

**What standard practice requires.** Replotted data are identified.

**Assessment.** Gap: the data match arXiv:2107.00959 [C-001]. Also internal mismatches: 5.56 against about 5.65 (E-08); about 400 % (B-03); Fig. 3d channel (C-03); Fig. 3 caption (C-06); Fig. 4b axes (D-03).

**Claims affected.** E-01, E-08, B-03, C-03, C-06, D-03.

**What would close it.** Corrections and a provenance statement.

## Topic 6: Availability

**What the paper does.** No data or code statement; the supplement has a placeholder address.

**What standard practice requires.** Deposited data or a stated reason.

**Assessment.** Gap. Many results rest on the supplement, which this review did not obtain.

**Claims affected.** B-02, B-06, C-05, D-04, E-02.

**What would close it.** Public supplement, input files and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and supplement available | departs | Topic 6 |
| P-2 | code and analysis detail | departs | Topic 6 |
| P-3 | uncertainties stated | departs | Topic 4; E-10 |
| P-4 | uncertainty propagation | departs | Topic 4 |
| P-5 | composition calibration | departs | Topic 2 |
| P-6 | control sample | complies | E-06 (one film) |
| P-7 | alternatives measured | departs | C-04, E-11 |
| P-8 | processing described | not enough detail to tell | Topic 4 |
| P-9 | raw data shown | complies | Fig. 5b loops |
| P-10 | robustness to analysis choices | departs | C-01, C-02 |
| P-11 | independent evidence | departs | E-05, F-02 |
| P-12 | conclusions match results | departs | E-12, F-02, F-03 |
| P-13 | values beyond established | not applicable | calculated values only |
| P-14 | same values everywhere | departs | E-08 |
| P-15 | numbers recompute | departs | B-03, D-03 |
| P-16 | figures match text | departs | C-03, C-06 |
| P-17 | separate data | departs | E-01 |
| P-18 | independent samples | departs | E-07, E-10 |
| P-19 | selection disclosed | not enough detail to tell | Topic 4 |
| P-20 | scatter fits noise | not enough detail to tell | no repeats |
| P-21 | k convergence | not enough detail to tell | Topic 1 |
| P-22 | VCA against supercells | departs | D-01 |
| P-23 | rho_xx shown | departs | E-09 |
| P-24 | composition measured | departs | Topic 2 |
| P-25 | XRR contrast | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
