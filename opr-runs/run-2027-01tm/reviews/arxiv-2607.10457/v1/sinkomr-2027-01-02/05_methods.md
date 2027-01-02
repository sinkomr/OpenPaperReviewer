# 05 Methods deep-dive

## Topic 1: Structure by PXRD and electron microscopy

**What the paper does.** Ex situ PXRD (Mo Kα1), Pawley fit of rac-MBA (Fig. 2c), cross-section and plan-view HAADF-STEM, selected-area diffraction (Figs. 2, 3).

**What standard practice requires.** Rietveld fits with parameters and R factors for a structural model; an inversion-sensitive probe for a centrosymmetry claim.

**Assessment.** Sound for the spacing, the angle and the W sublattice. Gap for the space group: reflection conditions do not separate P21/m from P21, and the Rietveld fit is in unsupplied Fig. S7.

**Claims affected.** A-05, B-04, B-05.

**What would close it.** CBED or SHG; CIF and fit files.

## Topic 2: Electrical transport

**What the paper does.** Four-probe R(T) on cleaved crystals, normalised to 300 K (Fig. 4a, ED Fig. 3a); activation energy from 200-300 K.

**What standard practice requires.** Absolute resistivity, several crystals, an Arrhenius or reduced-activation-energy analysis over a stated range. No benchmark source was opened for this item, so it is reviewer judgement.

**Assessment.** The sign of dR/dT is sound. Gap: one curve per composition, no resistivity, the plotted 200-300 K rise (1.34) corresponds to about 15 meV rather than the printed 21 meV, activation does not describe the data below 200 K, no recovered-sample R(T).

**Claims affected.** C-03, C-04, C-05, C-07, C-08, F-03.

**What would close it.** Resistivity and Hall data on several crystals before, after and after reversal.

## Topic 3: Magnetometry

**What the paper does.** ZFC/FC at 5 Oe, MPMS-3 VSM, pressed pellets or powder (Methods; ED Fig. 3b).

**What standard practice requires.** Units, mass, sample shape and demagnetisation for a shielding fraction.

**Assessment.** Sound as a yes/no test for superconductivity. Gap in scale: a perfect diamagnet of WS2 with molar volume about 32.5 cm³/mol (from the 2M cell, V = a b c sin β = 216 Å³ for 4 formula units) gives χ_mol = -32.5/(4π) ≈ -2.6 emu/(Oe mol) before demagnetisation. The plotted -72 is 28 times that and needs a demagnetisation factor of about 0.96, not stated, or else the units or mass normalisation are wrong. Ratios between samples of like shape may still be informative; absolute volume fractions are not.

**Claims affected.** C-05, C-06 (relative sizes only). C-01 and C-02 unaffected.

**What would close it.** Sample masses, shapes and field orientation, and a corrected axis or demagnetisation factor.

## Topic 4: Thermal analysis and composition

**What the paper does.** TGA (N2), DSC at 10 or 20 °C/min, ICP-OES and EDS (supplement).

**What standard practice requires.** Matched heating rates for comparing peak temperatures; accounting for mass loss under the DSC peak.

**Assessment.** TGA arithmetic reproduces. Gap for the DSC stability argument: guest loss overlaps the transition.

**Claims affected.** A-02, A-08.

**What would close it.** Simultaneous TGA/DSC at one rate.

## Topic 5: CD spectroscopy

**What the paper does.** Sonicated IPA dispersions (about 5 mg/mL), free amines and achiral intercalates as controls (Fig. 6, ED Fig. 7).

**What standard practice requires.** Separation of absorption CD from differential scattering [C-007] and, for anisotropic films, from linear-polarisation artefacts [C-008].

**Assessment.** The enantiomer and racemic controls are sound. Gap: no scattering, LD or concentration test, no g-factor, and no composition check after sonication.

**Claims affected.** E-02, E-03, E-04.

**What would close it.** CD with an integrating sphere or a scattering measurement; concentration series.

## Topic 6: DFT

**What the paper does.** PBE with SOC, NH3 proxy at the measured spacing, symmetry-indicator Z2 (p. 15).

**What standard practice requires.** Stated model, functional and convergence.

**Assessment.** Sound as a model calculation, with the proxy stated. PBE gaps carry the usual functional uncertainty; structures and inputs are not deposited.

**Claims affected.** D-01 to D-04.

**What would close it.** Deposit structures; supply Figs. S26 and S27.

## Topic 7: Replication and availability

**What the paper does.** No data or code availability statement; sample numbers are not given.

**What standard practice requires.** Stated number of independent samples and access to data.

**Assessment.** Gap.

**Claims affected.** C-02, C-03, B-03.

**What would close it.** A repository with raw R(T), χ(T), CD, diffraction and DFT inputs, and n for each.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 7 |
| P-2 | analysis described to repeat | departs | Topics 2, 5 |
| P-3 | uncertainties on values | departs | C-03; no errors on Ea or cell parameters in figures |
| P-4 | calibration and units | not enough detail to tell | Topic 3 |
| P-5 | control where effect absent | complies | E-02, C-02 |
| P-6 | ordinary alternatives tested | departs | C-07, E-03, A-08 |
| P-7 | independent evidence for headlines | departs | A-01 complies; C-04, F-03 depart |
| P-8 | conclusions match results | departs | C-08, F-03 |
| P-9 | values beyond limits | departs | Topic 3 |
| P-10 | same samples and values | departs | A-03 (0.5 vs 0.59 nm), A-04 |
| P-11 | recomputable numbers | complies | A-02, A-03 |
| P-12 | figures show what text says | departs | A-09, A-10 |
| P-13 | separate data in separate panels | complies | curves in ED Figs. 2, 3 differ in shape and noise |
| P-14 | number of independent samples | departs | Topic 7 |
| P-15 | scatter fits measurement | complies | spectra and χ show expected noise |
| P-16 | activation analysis | departs | C-03 |
| P-17 | CD artefact tests | departs | E-03 |
| P-18 | space-group determination | departs | B-04 |
| P-19 | shielding within bound | not enough detail to tell | Topic 3 |

## Effect on verdicts

No verdict changed.
