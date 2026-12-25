# Phase 5: Methods

## Topic 1: Sum-frequency spectroscopy as used

**What the paper does.** Broadband-MIR / narrowband-800 nm SFS in reflection, PPP and SSP, azimuthal rotation (pp. 8-13, 19).
**What standard practice requires.** Normalisation to a reference, a stated fit model with a non-resonant term, and separation of surface and bulk (quadrupole) sources by symmetry, polarization or geometry [C-009].
**Assessment.** Gap. No normalisation, fit model, pulse energy, spot size or raw data are given; the plotted spectra are smooth lines. SFS itself is a suitable and sensitive choice for surface modes of a centrosymmetric crystal. The leading-order selection rule is stated correctly (B-03); the higher-order terms are not estimated.
**Claims affected.** B-04, C-01, C-05, C-06, E-03.
**What would close it.** Normalised raw spectra, fit model and parameters, tensor analysis including bulk terms.

## Topic 2: Azimuthal symmetry analysis

**What the paper does.** Fits three-fold patterns on (111) and four-fold patterns on (100) (Figs. 3g,h, 4f,g).
**What standard practice requires.** Compare with the tensor components allowed for the surface point group and for the bulk terms [C-009], [C-010].
**Assessment.** Gap. A surface dipole tensor on a four-fold surface is azimuthally isotropic (derivation in E-03), so the (100) patterns cannot be read as inherited surface symmetry, and equal 2×1 domains much smaller than the coherence area do not produce them. The (111) three-fold pattern of the 1334 line is allowed for surface and bulk terms alike. The 1190 pattern is irregular and nearly the same before and after treatment.
**Claims affected.** B-04, D-01, D-03, E-03, E-04.
**What would close it.** Tensor fit with bulk quadrupole terms; rotation-walk control; repeated scans.

## Topic 3: Controls, alternatives and assignment

**What the paper does.** Assigns bands by proximity to calculated frequencies, a bulk-gap argument and Raman comparison (pp. 8-13).
**What standard practice requires.** A measurement whose outcome differs between the claimed mode and ordinary alternatives, such as isotope substitution for H-containing modes; SFG on H/C(111) places a CH bend at 1331 cm⁻¹ [C-005].
**Assessment.** Gap. No isotope, termination, other-material or vacuum control. The bulk-gap argument uses calculated edges (1067-1227 cm⁻¹); measured L-point frequencies give about 1029-1206 cm⁻¹ [C-008]. On (100) the measured Γ-X branches leave no gap at Γ̄.
**Claims affected.** B-05, C-02, C-03, E-01, F-03.
**What would close it.** D and ¹³C substitution, controlled terminations in vacuum, calculation of the measured terminations.

## Topic 4: Sample preparation and characterization

**What the paper does.** Acid cleaning, anneal, H plasma; XRD, AFM, XPS, LEED (SI), Raman (p. 17).
**What standard practice requires.** Surface state characterised at the time of each optical measurement.
**Assessment.** Sound for crystallinity and roughness; gap for surface chemistry over time: one XPS state is shown, right after plasma, while spectra are taken in air after various treatments. Number of crystals and nitrogen content are not stated. (100) reconstruction is assumed from the literature; no diffraction of the (100) surface is shown in the main text.
**Claims affected.** B-01, B-02, D-02, E-05.
**What would close it.** XPS/LEED per treatment state; sample list.

## Topic 5: Calculations

**What the paper does.** VASP finite slabs for dipole and Raman derivatives; semi-infinite Green's function LDOS (pp. 17-18).
**What standard practice requires.** Stated functional, cutoff, meshes, slab thickness and termination, with the termination matching experiment [C-001], [C-004].
**Assessment.** Gap in description; the dispersion matches scattering data reasonably (A-02). Termination and reconstruction of each calculation are not stated, apart from the bare and H-covered (111) cases; topological invariants are in the SI.
**Claims affected.** A-04, A-07, A-10, C-04, E-02.
**What would close it.** Input files and structures; convergence tests; calculation of reconstructed and oxidised surfaces.

## Topic 6: Statistics, uncertainty and availability

**What the paper does.** Plots about 50 fitted centres with FWHM per facet (Figs. 3i, 4h).
**What standard practice requires.** Fit uncertainties, unit of replication, exclusions, and data access.
**Assessment.** Showing many spots and times is a strength and demonstrates a reproducible band position. Uncertainties, number of spots, days and crystals, and exclusion rules are missing. Data are said to be in the paper and the SI; the SI is not posted.
**Claims affected.** C-08, C-09, E-01.
**What would close it.** Deposit spectra and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topic 6; C-04, E-02 |
| P-3 | Null or control sample | departs | Topic 3; C-03, E-01 |
| P-4 | Alternatives tested by measurement | departs | Topic 3 |
| P-5 | Processing described, raw data | departs | Topic 1 |
| P-6 | Independent lines of evidence | departs | C-03, F-03 |
| P-7 | Conclusions within results | departs | F-03 to F-08 |
| P-8 | Text agrees with figures | departs | C-05, C-09, A-06 |
| P-9 | Numbers of spots and spectra | not enough detail to tell | Topic 6 |
| P-10 | Azimuthal selection rules | departs | Topic 2 |
| P-11 | Bulk quadrupole excluded | departs | B-04 |
| P-12 | Adsorbate modes excluded | departs | B-05, C-02 |
| P-13 | Calculated surface matches measured | not enough detail to tell | Topic 5 |
| P-14 | Separation from bulk continuum | departs | A-10, C-03, E-01 |
| P-15 | Topological invariant tied to branch | not enough detail to tell | A-01, A-04 (SI) |

## Effect on verdicts

No verdict changed.
