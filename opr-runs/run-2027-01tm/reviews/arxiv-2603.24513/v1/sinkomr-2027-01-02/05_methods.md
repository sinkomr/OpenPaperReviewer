# 05 Methods deep-dive

## Topic 1: single-crystal structure and characterization

**What the paper does.** Refines Pbcm at 300, 200 and 80 K with twinning (Table I), checks (0k0) diffraction and core levels (pp. 5-6, 15).
**What standard practice requires.** Refinement statistics, displacement parameters, twin treatment.
**Assessment.** Sound. The number of crystals is not stated.
**Claims affected.** A-01, A-02.
**What would close it.** Composition analysis (EDS/ICP) and crystal counts.

## Topic 2: magnetotransport and carrier counting

**What the paper does.** Symmetrised six-probe transport; single-band Hall density (pp. 6, 15-16); compares with ARPES counts (pp. 10-11).
**What standard practice requires.** A two-band analysis where electrons and holes coexist [C-005], and densities compared in one unit.
**Assessment.** Gap. The ARPES counts are per in-plane cell holding 8 formula units while the Hall value is per formula unit; in cm^-3 they differ by a factor of 4 to 7.
**Claims affected.** D-07, D-10.
**What would close it.** Densities in cm^-3 and a two-band fit of rho_xx and rho_xy.

## Topic 3: quantum oscillations and orbit assignment

**What the paper does.** dHvA and SdH, Onsager areas, Lifshitz-Kosevich masses, angle dependence to 49 degrees (pp. 7-8).
**What standard practice requires.** Stated field window and background, uncertainties, orbit areas compared with calculation, and a Berry phase before a topological reading [C-004].
**Assessment.** Frequencies, masses and dimensionality are sound; the assignment step is a gap: FFTs are shown to 500 T while the large ARPES pockets correspond to about 560 T and 770-900 T, and no phase analysis is given.
**Claims affected.** C-05, C-06, E-09.
**What would close it.** DFT extremal areas with SOC, higher fields or a wider FFT range, Landau fan.

## Topic 4: ARPES analysis

**What the paper does.** Two beamlines, photon-energy scan, twin-resolved spots, MDC peak positions and fits (pp. 8-11, 16).
**What standard practice requires.** Uncertainties on k_F, areas and velocities; figure-by-beamline identification.
**Assessment.** Fermi-surface topology and hole dispersions are sound. Electron velocities do not follow from the paper's own parabola (factor of about 2); no uncertainties; the weak inner pocket is not demonstrated.
**Claims affected.** D-06, D-08, D-09.
**What would close it.** Published fit parameters and line profiles.

## Topic 5: first-principles calculations and topology

**What the paper does.** PBE with and without SOC, hypothetical square-net comparison, parity analysis (pp. 11-13, 16-17).
**What standard practice requires.** Continuous-gap check and parity table for Z2 [C-003]; surface spectrum; symmetry representations for any claimed crossing [C-001].
**Assessment.** The square-net comparison is a good controlled test. The topological part is a gap: the drawn Dirac and surface states are not computed as such, Fig. 7(b) shows a gap at the labelled Dirac point, and no hybrid-functional or lattice check of band order is given.
**Claims affected.** E-05 to E-09, F-01, F-02, F-04.
**What would close it.** Irreducible representations, fine k-mesh, slab calculation, Wilson loop.

## Topic 6: availability

**What the paper does.** Data on request, citing legal restrictions on public distribution (p. 17); no code statement.
**What standard practice requires.** A repository for the data behind the figures, or a stated reason.
**Assessment.** Gap (a reason is given but not specified). The supplement was not obtained in this review.
**Claims affected.** D-05, D-12, E-05, E-06 could not be evaluated for want of the supplement.
**What would close it.** Deposit of spectra, transport data, DFT inputs and parity table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 6 |
| P-2 | Uncertainties on derived values | departs | Topics 3, 4 |
| P-3 | Control comparison for distortion | complies | claim E-03 |
| P-4 | Alternatives for interpretations | departs | claims E-07, E-09 |
| P-5 | Processing described | not enough detail to tell | Topic 3 |
| P-6 | Evidence for exceptional claim | departs | claim F-01 |
| P-7 | Abstract no stronger than body | departs | claims E-06, E-07 |
| P-8 | Consistency and recomputation | departs | claims D-07, D-08, E-08, F-03 |
| P-9 | Number of crystals stated | departs | Topic 1 |
| P-10 | Luttinger count against Hall | departs | claim D-07 |
| P-11 | k_z dependence per pocket | departs | claim D-02 (electron pocket untested) |
| P-12 | Orbit matching by area | departs | claims C-05, C-06 |
| P-13 | Berry phase or equivalent | departs | claim E-09 |
| P-14 | Dirac crossing symmetry-allowed | departs | claim E-07 |
| P-15 | Z2 defined and surface state shown | not enough detail to tell | claims E-05, E-06 |

## Effect on verdicts

The deep-dive changed no verdict. Phase 7 changed E-06 to Cannot Evaluate and lowered E-08 to Minor (see 07_verification.md).
