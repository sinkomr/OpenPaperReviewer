# Phase 5: Methods deep-dive

## Topic 1: Phase identification and crystal composition

**What the paper does.** EDS on crystals, a Laue pattern, and powder XRD of several crushed crystals with visual indexing (Sec. 2, Fig. 1).

**What standard practice requires.** A whole-pattern refinement with lattice parameter, wavelength, impurity fractions and fit indices [C-019].

**Assessment.** Sound for orientation and nominal composition; gap for phase purity. Even reflections are split with the main part at a ≈ 6.18 Å against 6.262 Å [C-018] and about 6.29 Å [C-017] for HoNiSb, and 200 is about ten times too strong against 220. HoBi (6.229 Å, TN 5.7 K) [C-014, C-016] and HoSb (6.130 Å, TN about 5.7 K) [C-015, C-018] show that Ho pnictides of this family have the right size and ordering temperature to matter. This identification is a hypothesis: EDS of the crystal shown finds Ni and no Bi.

**Claims affected.** A-04, A-05, C-01, D-01, F-05.

**What would close it.** Two-phase Rietveld refinement; backscattered-electron images and EDS maps of polished sections of the very pieces measured.

## Topic 2: Magnetisation and Curie-Weiss analysis

**What the paper does.** χ(T) at 0.1 T with a fit above 100 K, ZFC and FC, M(B) at 2 K.

**What standard practice requires.** State fit range, any χ0, uncertainties, and quote the parameters of the plotted fit [C-020].

**Assessment.** The data are sound and the moment agrees with free Ho3+. Gap: θp does not match the plotted line, and the low-temperature temperatures quoted do not match the inset.

**Claims affected.** B-02, B-04, B-05.

**What would close it.** Fit parameters with uncertainties; dχ/dT.

## Topic 3: Heat capacity and background subtraction

**What the paper does.** Subtracts the LuNiSb lattice term (γ = 3 mJ mol⁻¹ K⁻² removed) [C-005] and compares with a Schottky curve.

**What standard practice requires.** Test the lattice reference, for example by mass or volume scaling, and state the low-temperature extrapolation.

**Assessment.** The Schottky curve reproduces from the drawn levels, and the shape agreement is good. Gap: the residual above about 60 K and the entropy excess are too large for electrons, so the lattice subtraction or level scheme is off by 1-2 J mol⁻¹ K⁻¹.

**Claims affected.** C-05, C-06, C-07.

**What would close it.** Scaled or Debye-Einstein lattice reference and a residual plot.

## Topic 4: Transport geometry and angular magnetoresistance

**What the paper does.** Bars cut "along the [001] direction", contacts on "the (100) plane", I ∥ [100], field rotated; the rotation is described as "in the (100) plane" while θ is measured from the current.

**What standard practice requires.** One stated geometry, contact configuration, alignment check, field-reversal treatment, and comparison of the observed symmetry with the crystal point group (compare the two geometries in [C-011] and [C-005]).

**Assessment.** Gap. The (100) plane is normal to [100], so θ cannot be the angle to the current in that plane. In the normal plane, F-43m requires ρ(0°) = ρ(90°), which the data do not obey at high field; so the field evidently rotated in a plane containing the current, which the text should say (inference). The anisotropy is 0.1-1.3%, and no misalignment, symmetrisation or Hall admixture control is described.

**Claims affected.** E-01, E-02, E-04, E-08, E-09, G-05.

**What would close it.** A geometry sketch; both rotation geometries; C2 and C4 Fourier amplitudes against B and T; repeat on a second bar.

## Topic 5: Fermi-surface inference

**What the paper does.** Infers Fermi-surface origin and reconstruction from angular resistivity and qualitative DFT.

**What standard practice requires.** A probe sensitive to the Fermi surface (quantum oscillations, photoemission, field-dependent Hall with a model) or a transport calculation from the bands (reviewer judgement, unverified).

**Assessment.** Gap: none of these is present.

**Claims affected.** E-08, E-09, F-06, G-05.

**What would close it.** High-field measurements on the same crystals and Boltzmann-transport angular MR.

## Topic 6: Defect calculations

**What the paper does.** Formation energies in 96-atom cells; bands for conventional cells with one defect.

**What standard practice requires.** A defect concentration representative of the sample for any statement about the sample (reviewer judgement, unverified).

**Assessment.** Formation energies are a sound, clear result. Gap: the band structures describe 25% Ni vacancy or excess.

**Claims affected.** F-04, F-05, F-06, G-03.

**What would close it.** DOS for 1/32 defects and a measured Ni occupancy.

## Topic 7: Sampling, uncertainty and availability

**What the paper does.** Shows one data set per measurement. No counts, error bars or data statement.

**What standard practice requires.** Number of specimens, which specimen gave which curve, uncertainties, and data availability.

**Assessment.** Gap. It matters most for TN (C-01) and the small angular anisotropy (E-09).

**Claims affected.** C-01, E-01, E-09.

**What would close it.** A specimen table and deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis reproducible | not enough detail to tell | Topics 3, 6 |
| P-3 | Same values everywhere | departs | A-02, D-05 |
| P-4 | Numbers recompute | departs | B-02; B-01, D-02 comply |
| P-5 | Figures match text | departs | B-05, D-05 |
| P-6 | Panels are separate data | complies | Figs. 2, 3 show distinct data |
| P-7 | Null comparison | not applicable | D-01 |
| P-8 | Randomisation, blinding | not applicable | dropped in Phase 1 |
| P-9 | Alternatives measured | departs | C-01, E-09 |
| P-10 | Tier-3 evidence | departs | E-09, G-05 |
| P-11 | Independent methods | departs | A-04, E-09 |
| P-12 | Conclusions match results | departs | G-03, G-04, G-05 |
| P-13 | Beyond limits | complies | C-07 (stated by the paper) |
| P-14 | Processing described | departs | Topic 4 |
| P-15 | Unprocessed data shown | not enough detail to tell | Topic 4 |
| P-16 | Robust to processing | departs | C-05 |
| P-17 | Sample number | departs | Topic 7 |
| P-18 | Effect sizes with uncertainty | departs | Topic 7 |
| P-19 | Analysis choices | departs | B-02 |
| P-20 | Scatter plausible | complies | Figs. 2, 3 |
| P-21 | Uncertainties stated | departs | A-02, B-02 |
| P-22 | Uncertainties propagated | departs | C-06 |
| P-23 | Calibration | not enough detail to tell | Topic 1 |
| P-24 | XRD refinement | departs | Topic 1 |
| P-25 | Curie-Weiss consistency | departs | Topic 2 |
| P-26 | Rotation geometry and symmetry | departs | Topic 4 |
| P-27 | Fermi-surface probe | departs | Topic 5 |
| P-28 | Defect concentration | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
