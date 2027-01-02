# Phase 5: Methods deep-dive

## Topic 1: Diffraction and structural refinement

**What the paper does.** Powder Le Bail to 18.8 GPa and SC-XRD to 19.5 GPa (p. 4); tables of cells, esds, bend angles (Figs. 2, 5a).

**What standard practice requires.** Report of R factors, completeness, restraints, H treatment, pressure medium.

**Assessment.** Sound for cell metrics and the polymorph change. Gap: refinement details are only in the unavailable supplement. A 1.290(17) Å ring bond at 10.4 GPa (p. 11), against about 1.40 Å for an aromatic bond, points to local refinement error. b at 19.5 GPa is misprinted in the Fig. 2 table. The overlap ratio 25.14/36.0 is 69.8 %, not the 68.8 % on p. 4, and Fig. 2d (70.5 % at 6.5 GPa) sits below the Fig. 2f point (about 72 %).

**Claims affected.** A-01, A-07, A-08, D-01, D-02

**What would close it.** Publish CIF, checkCIF and restraints.

## Topic 2: Equation of state

**What the paper does.** Third-order Birch-Murnaghan fit of β volumes (p. 4, Fig. 2b).

**What standard practice requires.** Parameters that reproduce the data, stated reference pressure.

**Assessment.** Gap: the quoted V0, K0, K′ set does not reproduce the data; V0 is inconsistent (A-05).

**Claims affected.** A-05, A-06, E-04

**What would close it.** Correct the fit.

## Topic 3: High-pressure conditions

**What the paper does.** DAC measurements; no experimental section.

**What standard practice requires.** Medium, gauge, gradients, loading history, number of crystals.

**Assessment.** Gap: none of these is stated, so "hydrostatic" (p. 3) cannot be assessed and pressures cannot be compared with earlier work [C-002].

**Claims affected.** A-09, C-07, C-09

**What would close it.** Add an experimental section.

## Topic 4: PL and absorption

**What the paper does.** One crystal (p. 8); spectra, integrated intensity, Tauc gaps.

**What standard practice requires.** Excitation wavelength and power, response correction, reabsorption, repeats, unit calibration.

**Assessment.** Sound: the large red shift and overall quenching are unambiguous. Gap: no excitation settings, repeats or decomposition procedure. Fig. 4f labels intensity in 10^-18 mW; 1.3 × 10^-18 mW is 1.3 × 10^-21 W, about 3 × 10^-3 photons per second at 500 nm (hc/λ = 4.0 × 10^-19 J), which cannot yield these spectra, so the unit is wrong or arbitrary. Absorbance flattens near 1.55. Spectra in Fig. 4e and integrated values in Fig. 4f disagree above about 7 GPa (C-09).

**Claims affected.** C-02, C-04, C-06, C-09, F-02

**What would close it.** State settings; calibrate or relabel; repeat.

## Topic 5: Raman intensities

**What the paper does.** 660 nm spectra; areas and SNR of one band (p. 6-7).

**What standard practice requires.** Normalisation to an internal mode and stated acquisition.

**Assessment.** Gap: areas are unnormalised.

**Claims affected.** B-02, B-03, F-05

**What would close it.** Normalised areas.

## Topic 6: Single-molecule calculations

**What the paper does.** NICS, ΔG, orbitals, S1 moments on unrelaxed crystal geometries (Fig. 5).

**What standard practice requires.** Uncertainty from structure, checks of symmetry equivalence, excited-state method suited to STE and excimers.

**Assessment.** Gap: equivalent rings differ by up to 8 ppm; neighbouring pressures differ by 11 kcal/mol; |μ| jumps by factors of about 2-25 between neighbours. A dipole-forbidden S1 in planar coronene [C-009] makes the computed moment a measure of distortion noise. Levels of theory differ between text (6-31G(d)) and caption (6-31(G)).

**Claims affected.** D-01 to D-07, F-12

**What would close it.** Relax H positions, propagate esds, use dimers for excited states.

## Topic 7: Periodic and pair calculations

**What the paper does.** Bands at 0 GPa, pair scan, RDG/NCI (Fig. 6).

**What standard practice requires.** Stated code, functional, dispersion, geometry.

**Assessment.** Partly sound: gap and contact maps are routine. Gap: settings not stated; pair scan not tied to pressure.

**Claims affected.** E-01, E-02, E-03

**What would close it.** Computational section.

## Topic 8: Availability and supplement

**What the paper does.** CCDC numbers; no data or code statement; Figures S1-S18 and Tables S1-S11 referred to.

**What standard practice requires.** Supplement and data deposited.

**Assessment.** Gap: supplement not posted on arXiv.

**Claims affected.** A-10, B-04, C-10, F-11

**What would close it.** Post the supplement and raw spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 8 |
| P-2 | supplement available | departs | Topic 8 |
| P-3 | controls and alternatives | departs | C-06, F-02 |
| P-4 | conclusions match results | departs | F-01, F-06, F-08 |
| P-5 | internal agreement | departs | A-04, C-04, C-09, D-06, F-04, F-05 |
| P-6 | numbers recomputable | departs | A-05; Topic 1 |
| P-7 | sample numbers and repeats | departs | Topic 3, 4 |
| P-8 | refinement quality reported | not enough detail to tell | Topic 1 |
| P-9 | medium, gauge, gradients | departs | Topic 3 |
| P-10 | Raman normalisation | departs | B-02 |
| P-11 | saturation and Tauc exponent | departs | C-04 |
| P-12 | self-absorption | departs | C-02, C-06, F-02 |
| P-13 | PL repeats and settings | departs | C-09; Topic 4 |
| P-14 | structural uncertainty propagated | departs | D-01, D-02, D-04 |
| P-15 | theory suits the excited state | departs | D-04, D-07, F-12 |
| P-16 | pair scan at relevant separations | departs | E-02 |
| P-17 | correlated variables separated | departs | F-01, F-03 |
| P-18 | excimer evidence | departs | F-06 |

## Effect on verdicts

No verdict changed.
