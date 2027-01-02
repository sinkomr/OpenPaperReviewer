# Phase 5: Methods deep-dive

## Topic 1: Crystal characterization
**What the paper does.** Rietveld refinement, (00l) scan, EDS (Fig. 1).
**What standard practice requires.** Phase identification and composition; atomic positions if a calculation uses them.
**Assessment.** Sound for identifying phase and composition. Gap: no atomic positions, no statement of which structure the DFT used, crystal size given as 5 mm (Sec. II) and 3 × 3 mm² (Appendix A).
**Claims affected.** C-01 (structure input).
**What would close it.** A table of refined positions.

## Topic 2: ARPES and comparison with DFT
**What the paper does.** One photon energy (20 eV), maps at three binding energies, calculation shifted by 0.33 eV taken from Hall density (Fig. 3).
**What standard practice requires.** Separating surface from bulk states, for example by photon-energy or spin dependence [C-002].
**Assessment.** Gap.
**Claims affected.** D-01, D-02, H-01.
**What would close it.** hν-dependent and spin-resolved data, an E_F map, extracted dispersions.

## Topic 3: Resistivity and Hall effect
**What the paper does.** ρ(T) fit; antisymmetrized ρxy for two field orientations.
**What standard practice requires.** Stated contact geometry and thickness; terms of a fit compared in the same units.
**Assessment.** The H∥c Hall data are sound. Gap: Eq. 2 in Ω against an axis in mΩ·cm; H∥ab Hall geometry and thickness not given.
**Claims affected.** B-01, B-07, G-07.
**What would close it.** Geometry drawing, thickness, consistent units.

## Topic 4: Quantum oscillations
**What the paper does.** Polynomial background, FFT, fan fit (Fig. 5c–e).
**What standard practice requires.** Stated background and window, temperature and angle dependence, fixed-slope fan fit with uncertainty [C-002].
**Assessment.** Gap. No repeat sweep, no temperature dependence; the FFT depends on window; intercept disagrees with the text.
**Claims affected.** E-01, E-02, E-04, E-05.
**What would close it.** Higher-quality or higher-field data showing a stable frequency with LK damping.

## Topic 5: Antilocalization fit
**What the paper does.** Eq. 8 applied to a bulk conductivity at 2 and 5 K.
**What standard practice requires.** Sheet conductance, α reported, dimensionality justified [C-002].
**Assessment.** Gap: magnitude inconsistent with Fig. 5a by over 200 as labelled, and α, thickness and fit range absent.
**Claims affected.** F-02, F-03, F-04.
**What would close it.** Refit of ΔG with stated conversion.

## Topic 6: Angle-dependent transport
**What the paper does.** Rotation at 12 T; field sweeps at fixed angles.
**What standard practice requires.** Symmetrization and antisymmetrization with both polarities; geometric nulls (Hall ∝ cos θ, zero for H∥I).
**Assessment.** Gap. The rotation data violate R(H) = R(−H) and ρxy(H) = −ρxy(−H); they disagree with the field sweeps.
**Claims affected.** G-01, G-03, G-05, G-06, G-07, G-08.
**What would close it.** Repeat rotations at ±12 T with a verified zero angle.

## Topic 7: Statistics, uncertainty and availability
**What the paper does.** No uncertainties on fitted values, no crystal count, data on request.
**Assessment.** Gap.
**Claims affected.** E-04, F-02, B-05.
**What would close it.** Uncertainties, number of crystals, deposited raw sweeps.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and analysis available | departs | Topic 7 |
| P-2 | agreement of values and labels | departs | G-01, G-05; Topic 6 |
| P-3 | recomputable numbers, figure match | departs | B-01, E-04, F-02, G-03 |
| P-4 | separate data in separate panels | not enough detail to tell | Fig. 7e at 0° and 90° matches Fig. 4b,c in value; may be the same sweeps, which is legitimate |
| P-5 | geometric nulls | departs | G-03, G-07 |
| P-6 | alternatives tested | departs | D-02, F-04 |
| P-7 | evidence matches claim | departs | D-02, H-01 |
| P-8 | conclusions and limits | departs | E-01, H-01 |
| P-9 | processing described and robust | departs | E-02, F-02 |
| P-10 | crystal count and replication | not enough detail to tell | Topic 7 |
| P-11 | uncertainties | departs | E-04; Topic 7 |
| P-12 | surface versus bulk in ARPES | departs | D-02; Topic 2 |
| P-13 | fan diagram practice | departs | E-04; Topic 4 |
| P-14 | WAL fit consistency | departs | F-02, F-03; Topic 5 |
| P-15 | Hall antisymmetrization and angle scaling | departs | G-06, G-07 |
| P-16 | DFT parity and functional | departs | C-01, C-02 |

## Effect on verdicts

No verdict changed.
