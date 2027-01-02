# Phase 5: Methods deep-dive

## Topic 1: Crystal growth and structure
**What the paper does.** Ga-flux growth, XRD, EDAX (SI pp. 1-3; Fig. 1b).
**What standard practice requires.** Refinement statistics and one set of lattice parameters.
**Assessment.** Growth and composition are documented. Gap: no refinement statistics; Table S1 c value conflicts with the text and Fig. 1b.
**Claims affected.** A-01, A-02, A-03.
**What would close it.** Publish the refinement.

## Topic 2: Magnetization and magnetic structure
**What the paper does.** χ(T) at 0.1 T and M(H) to 7 T on two axes (Fig. S2).
**What standard practice requires.** A measured magnetic structure before symmetry classification; specific heat for close transitions.
**Assessment.** Susceptibility data are clean and consistent with Curie-Weiss values. Gap: order and moment direction are not measured; the sister compound is a cycloid [C-008]; the quoted magnetic group does not match the moment direction used.
**Claims affected.** A-04, A-07, A-08, E-01, G-01.
**What would close it.** Neutron or resonant x-ray diffraction.

## Topic 3: Resistivity and magnetoresistance
**What the paper does.** Normalized ρ(T), TMR and LMR for two current directions (Fig. 3).
**What standard practice requires.** Absolute ρ, contact geometry, field symmetrization.
**Assessment.** Curves are shown in full with visible noise. Gap: no absolute values or geometry (especially I ∥ c on a 0.4 mm plate); RRR statement wrong for I ∥ c.
**Claims affected.** B-02, B-05, B-06.
**What would close it.** Absolute resistivities, dimensions, symmetrization stated.

## Topic 4: Hall analysis
**What the paper does.** Antisymmetrization (Eq. 1) and a two-band fit (Eqs. 2-3) initialized from MR fits.
**What standard practice requires.** Simultaneous fit of σxx and σxy or ρxx and ρxy, uncertainties, and a curve that follows from the quoted parameters.
**Assessment.** Antisymmetrized data are shown at many temperatures, with noise. Gap: quoted parameters do not reproduce the fit (C-03).
**Claims affected.** C-03, C-04, C-05, C-07.
**What would close it.** Refit and publish absolute data.

## Topic 5: Angular magnetoresistance
**What the paper does.** Four rotation geometries, many temperatures, 9 T (Figs. 6, 7; S10-S13).
**What standard practice requires.** Angle zero checked against B sweeps; symmetry-required isotropy used as a null; Fourier decomposition; repeats.
**Assessment.** Dense data over four geometries. Gap: angle convention at odds with Figs. 3 and 6e; symmetry-forbidden two-fold term for I ∥ c above TN; no decomposition.
**Claims affected.** D-02, D-05, D-06, D-07, D-08.
**What would close it.** Remounted control and Fourier amplitudes.

## Topic 6: Electronic-structure calculations
**What the paper does.** DFT+U (Ueff = 6 eV), Wannier interpolation, surface Green functions, Kubo SHC.
**What standard practice requires.** Total and sublattice moments, Wannier fit comparison, k-mesh convergence, symmetry checks on outputs.
**Assessment.** Band paths show the expected sign reversal, and U = 0 is checked. Gap: Fermi sheets, velocities and DOS do not obey the altermagnetic relation between spins; Weyl set lacks the expected symmetry; no convergence data [C-009].
**Claims affected.** E-04, E-05, F-02, F-05, F-06.
**What would close it.** Symmetrized Wannier model, reported moments, convergence tests.

## Topic 7: Availability
**What the paper does.** No data or code statement.
**What standard practice requires.** Data for headline results and inputs for calculations.
**Assessment.** Gap.
**Claims affected.** None changed.
**What would close it.** Deposit raw transport data and input files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Raw data available | departs | Topic 7 |
| P-2 | Calculations repeatable | not enough detail to tell | Topic 6 |
| P-3 | Uncertainties stated | departs | Topics 3-5 |
| P-4 | Fit uncertainties | departs | C-03, C-05 |
| P-5 | Geometry and calibration | departs | Topic 3, D-02 |
| P-6 | Null comparison | departs | D-06 |
| P-7 | Alternatives tested | departs | D-07, D-08 |
| P-8 | Processing described | not enough detail to tell | Topics 3, 4 |
| P-9 | Evidence proportional | departs | G-01 |
| P-10 | Conclusions match results | departs | D-05, G-02 |
| P-11 | Values consistent | departs | A-03, B-02, F-03 |
| P-12 | Numbers recomputable | departs | C-03, B-02 |
| P-13 | Figures match text | departs | E-04, E-05 |
| P-14 | Number of crystals | not enough detail to tell | A-01 |
| P-15 | Fit regenerates data | departs | C-03 |
| P-16 | Paramagnetic symmetry respected | departs | D-06 |
| P-17 | Magnetic order tested | departs | A-08, Topic 2 |
| P-18 | Spin channels obey symmetry | departs | E-04, E-05 |
| P-19 | Weyl set symmetry and energies | departs | F-02 |

## Effect on verdicts
No verdict changed in Phase 5. Later changes are logged in 07_verification.md.
