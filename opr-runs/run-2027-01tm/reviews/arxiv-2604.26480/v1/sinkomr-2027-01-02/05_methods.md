# Phase 5: Methods deep-dive

## Topic 1: crystal growth and characterization

**What the paper does.** CVT growth, EDS, powder Rietveld and single-crystal XRD (p. 2, Fig. 1).
**What standard practice requires.** Phase and composition checks, and a statement of how many crystals were used.
**Assessment.** Sound for phase identification. Gap: number of crystals, contacts and dimensions of the measured crystal are not given, and EDS cannot see a 0.2 % species.
**Claims affected.** A-01, A-02, C-10.
**What would close it.** List of samples per figure; trace analysis.

## Topic 2: transport measurement and tensor inversion

**What the paper does.** ρxx and ρyx in a PPMS; inversion to σxx, σxy (p. 4).
**What standard practice requires.** Contact geometry, current, symmetrization and antisymmetrization, and one consistent data set behind every panel (checklist P-4, P-8).
**Assessment.** Gap. Panels 3(f) and 3(h) do not follow from 3(a), 3(c) and 3(e) (claim F-01). Symmetrization is not described. The Fig. 3(d) abscissa is off by two, the Fig. 4(a) lower axis is at half scale, and text and captions disagree on 2 or 10 K.
**Claims affected.** F-01, F-02, F-03, F-08, F-09.
**What would close it.** Release raw ρxx(B), ρyx(B) with geometry; regenerate Fig. 3(f)-(h).

## Topic 3: low-field analysis (HLN and two-carrier)

**What the paper does.** 2D HLN fit to bulk Δσ at 2 K only; two-carrier fit with field-dependent Dh built from the same Δσ (p. 5-6).
**What standard practice requires.** A formula of the right dimensionality, a physically sized prefactor, temperature dependence, and a comparison with a model without interference [C-010], [C-007].
**Assessment.** Gap in all four. By the paper's printed parameters, the mean free path from µ = 1100 cm²/(V s) and n = 7e19 cm^-3 in one isotropic pocket is about 90 nm (60 nm with four pockets), longer than lϕ = 36 nm, so the diffusive condition lϕ ≫ l that a WAL fit needs would not hold.
**Claims affected.** F-02, F-03, F-04, F-06, F-08, F-09.
**What would close it.** lϕ(T) from 2 to 40 K on corrected data; conventional multiband fit alongside.

## Topic 4: susceptibility and impurity analysis

**What the paper does.** χ(T) at 3 T, fit below 150 K (p. 3).
**What standard practice requires.** Sample mass, holder background, the conversion from C to concentration, and an independent handle on spin.
**Assessment.** The fit reproduces the data (sound). Gaps: factor of ten in the fraction, sign of θ, species assumed.
**Claims affected.** C-07, C-08, C-09, C-10.
**What would close it.** Corrected arithmetic; M(H) at 2 K.

## Topic 5: electronic structure and Boltzmann transport

**What the paper does.** PBE, Wannier model, WannierTools MR (p. 2, 4).
**What standard practice requires.** SOC choice, chemical potential, τ treatment and a same-scale comparison with data.
**Assessment.** The band-structure setup is described adequately. Gap in the transport step: none of these is given, and Fig. 4(c) does not match the measured anisotropy.
**Claims affected.** B-02, E-04, E-05, E-06, E-07.
**What would close it.** Overlay of calculated and measured MR(θ, B) with stated parameters.

## Topic 6: uncertainty, replication and availability

**What the paper does.** Errors on Curie-Weiss values only; no data or code statement.
**What standard practice requires.** Fit uncertainties and accessible data [C-013], [C-014].
**Assessment.** Gap. Table I, HLN and two-carrier values have no uncertainties; one unspecified crystal.
**Claims affected.** C-02, F-03, F-08.
**What would close it.** Uncertainties, data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topic 6 |
| P-3 | Controls and alternatives | departs | claims C-03, F-02, F-09 |
| P-4 | Processing steps and raw data | departs | Topic 2 |
| P-5 | Evidence matches claims | departs | claims E-07, F-02, G-01 |
| P-6 | Internal consistency | departs | claims A-04, C-07, C-09, E-02, F-01 |
| P-7 | Sample number and fit ranges | not enough detail to tell | Topic 1 |
| P-8 | Tensor inversion consistent | departs | claim F-01 |
| P-9 | Quantum-interference size and T dependence | departs | claim F-02; Topic 3 |
| P-10 | Two-carrier units and σ(0) | departs | claim F-08 |
| P-11 | Curie constant to concentration | departs | claims C-09, C-10 |
| P-12 | Simulation matches data | departs | claim E-04; Topic 5 |

## Effect on verdicts

No verdict changed.
