# Phase 5: Methods deep-dive

## Topic 1: Resonant scattering analysis

**What the paper does.** Energy profiles of one reflection at two polarizations, fitted with fixed Gaussians; a difference of intensities (Figs. 2, 3).

**What standard practice requires.** Intensity is the square of a summed scattering amplitude, affected by absorption and geometry [C-012], [C-013].

**Assessment.** Gap: no absorption correction, amplitude model, widths, residuals or uncertainties. The temperature series itself is dense (about twenty temperatures) and both polarizations are shown, which is sound.

**Claims affected.** B-04, B-06, B-09, B-15, C-02

**What would close it.** Optical constants from fluorescence XAS, corrected profiles, coherent fit with site form factors.

## Topic 2: Site and orbital assignment

**What the paper does.** Assigns by elimination from three crystallographic sites (p. 9).

**What standard practice requires.** Compare with polarized XAS analyses of the same compound [C-001], [C-002].

**Assessment.** Gap: the two published analyses read did not place the ladder holes on rung O 2p_c, though both assume σ-type orbitals and so do not test it.

**Claims affected.** B-10, B-11, F-05, F-11

**What would close it.** Site-resolved measurement (17O NMR) or edge calculation.

## Topic 3: Identification of the reflection

**What the paper does.** One reflection at (0, 1, 0.1435), lattice constants from powder XRD.

**What standard practice requires.** Index against the composite superspace and known reflections [C-003], [C-004], [C-006].

**Assessment.** Gap: no superspace index; the known L_L = 0.2 reflection is not reported; coincidence with ten chain cells is not discussed. The XRD constants agree with published ones.

**Claims affected.** A-03, A-04, A-06, F-12

**What would close it.** Wide L scans at both resonances; hard X-ray diffraction on the same crystal.

## Topic 4: Neutron phonon analysis

**What the paper does.** One 85-90 meV slice, inverse Fourier transform, a simulated pattern (Fig. 4).

**What standard practice requires.** Lattice-dynamics model fitted to intensities at several energies; an intensity transform gives only relative vectors.

**Assessment.** Gap: no control, dispersion, cuts, symmetrization statement or model parameters. Showing the measured slice beside the simulation is helpful.

**Claims affected.** D-01, D-03, D-05, D-06, D-07, D-10, D-11

**What would close it.** Full model in the text, cuts, hole-free control.

## Topic 5: Magnetic modelling

**What the paper does.** Two curves from a binary-exchange Heisenberg model over a published map (Fig. 5b).

**What standard practice requires.** A ladder model must give the gapped rung-singlet ground state and rung parity [C-014].

**Assessment.** Gap: curves are gapless; no parameters; supercell model only in the SI. The paper does call the model heuristic.

**Claims affected.** E-05, E-06, E-07, E-08, E-09

**What would close it.** DMRG or bond-operator calculation with stated parameters.

## Topic 6: Consistency between probes

**What the paper does.** RSXS on x = 0; phonon and magnetism on x = 11.5.

**What standard practice requires.** Same composition, or a demonstrated scaling with x.

**Assessment.** Gap: published work shows hole distribution and order change with x [C-001], [C-005]; the phonon does not track the RSXS temperature dependence.

**Claims affected.** D-02, D-08

**What would close it.** Both probes on one composition.

## Topic 7: Availability

**What the paper does.** No data or code statement; SI referred to but not supplied.

**What standard practice requires.** Deposit data and describe analysis.

**Assessment.** Gap: the SI carries the phonon model, magnon model, Cu analysis and decomposition details.

**Claims affected.** C-03, D-09, E-08

**What would close it.** Supply the SI and deposit reduced data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 7 |
| P-2 | analysis repeatable | departs | Topics 1, 4, 5 |
| P-3 | uncertainties on fitted values | departs | A-02, C-01; Topic 1 |
| P-4 | energy calibration | not enough detail to tell | B-05 |
| P-5 | hole-free control | departs | D-01; Topic 4 |
| P-6 | ordinary alternatives tested | departs | B-04, B-06; Topic 1 |
| P-7 | processing shown | departs | D-03, D-05 |
| P-8 | robust to fit choices | departs | B-15 |
| P-9 | evidence in proportion | departs | F-05, E-09 |
| P-10 | conclusions match results | departs | F-11, D-08 |
| P-11 | same samples and values | departs | D-02; B-02 (two sets of peak energies) |
| P-12 | figures show what text says | departs | B-05, E-05 |
| P-13 | number of crystals and repeats | not enough detail to tell | Topic 7 |
| P-14 | absorption and coherent analysis | departs | Topic 1 |
| P-15 | geometry correction | departs | B-09 |
| P-16 | consistent with published XAS | departs | B-11; Topic 2 |
| P-17 | distinguished from known reflections | departs | A-03, A-06; Topic 3 |
| P-18 | ladder ground state respected | departs | E-07; Topic 5 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changed some; see the verification log.
