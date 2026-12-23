# Phase 5: Methods deep-dive

## Topic 1: Temperature-dependent Raman measurement

**What the paper does.** Horiba LabRAM HR Evolution, 633 nm, 1800 gr/mm, ultralow-frequency filters, Montana closed-cycle cryostat, 3.5–300 K, backscattering (SI p. 2). Spectra start at about 20 cm⁻¹, and fine temperature steps are taken through TICDW (Figs. 6, 7).

**What standard practice requires.** Laser power and spot size, with a check for local heating (by Stokes/anti-Stokes ratio or a power series). Spectral resolution and calibration of the shift (e.g. a Ne line or Si 520.7 cm⁻¹). The thermometer position relative to the sample. Number of crystals and spots (unverified judgement, standard for this technique).

**Assessment.** Gap.
- The instrument is suitable. The low-frequency capability, and the temperature steps of a few K through 61 K, are a strength.
- None of laser power, heating correction, resolution or shift calibration is stated.
- Heating matters at 3.5–20 K, where most of the N3 shift happens (Fig. 7a), and for the true position of TICDW in the Raman data. The Raman anomalies do appear near the Cp/R value, which argues against heating by more than a few K.

**Claims affected.** D-07, E-01, E-03, E-06, E-11.

**What would close it.** The laser power and spot size, a power series at 3.5 K, the shift calibration, and the resolution.

## Topic 2: Polarization geometry and what HO/VO measure

**What the paper does.** Parallel polarizer and analyzer, with the crystal rotated so that Eᵢ ∥ b (HO) or Eᵢ ∥ c (VO) (p. 7; SI p. 5). The Ag and Bg tensors are given (SI p. 5). λ and δ from the two geometries are read as coupling and anharmonicity "along b" and "along c" (p. 10).

**What standard practice requires.** In backscattering at q ≈ 0, the polarization of the light selects Raman-tensor components. For a given phonon it changes intensity, not frequency or self-energy (Raman tensor form, SI p. 5; Loudon (1964), unverified judgement). Anisotropy in a coupling along a crystal direction requires a probe resolved in q or k [C-003; C-001 calls for k-dependent e-ph calculations].

**Assessment.** Gap. This is the central methodological problem. Reading the polarization channel as a crystal direction for a q ≈ 0 property is not justified.
- The paper's own data show the "same" N3 mode at 48.0 cm⁻¹ (HO) and 57.9 cm⁻¹ (VO) at 3.5 K, with fitted ω0 different by more than 3σ.
- So the HO and VO fits follow different features below TICDW.
- Bg modes are listed in both parallel geometries although their tensor forbids them (C-03). This suggests either leakage or assignments that need rechecking.

**Claims affected.** E-05, E-06, E-07, E-09, E-10, D-04, F-01 to F-03, F-06.

**What would close it.** Joint fits of HO and VO with shared frequencies. Cross-polarized spectra. A direction-resolved probe: IXS phonon linewidths along b* and c*, or ARPES kinks along k_b and k_c.

## Topic 3: Line-shape fitting and the phonon-renormalization models

**What the paper does.** Lorentzian and BWF fits (SI p. 2). Klemens-type anharmonic fits for N14, N16 and N19 (E1). "Anh + e-ph" fits for N3 and N6 (E2), with h(T, ω0) = f(−ħω0/2) − f(ħω0/2), taken from [48]. A BWF fit of N3 in HO over 35–60 cm⁻¹ (Fig. S5).

**What standard practice requires.**
- The fitted model written out in full.
- An e-ph self-energy suited to the electronic state: the source of the h(T, ω0) form uses it only for a gapless state [C-002].
- Robustness to the fitting window, and to the number of peaks fitted (core card C-PROCESSING 3).
- Parameter uncertainties and correlations.

**Assessment.** Gap.
- The printed anharmonic form, [e^x − 1]⁻¹, reproduces the N14–N19 curves. The N3/N6 curves match only the Klemens 1 + 2n form, so two different forms were used, and only one is printed.
- The FWHM equation has the wrong sign (γ0 − δ′…).
- δ′ is smaller than its uncertainty for all three modes in Table S2.
- The e-ph term has no TICDW, and its source excludes it when a gap exceeds ħω0 [C-002]; in this partially gapped metal that exclusion applies only in part (Phase 7). λ is in cm⁻¹.
- The BWF window ends at 60 cm⁻¹, between N3 and N4 (63 cm⁻¹), with Z1* (55) inside it and Z2* (66) just outside.
- The fits themselves describe the data well (Figs. 6, 7, S4, S5). Scatter about the fits is consistent with the error bars, except for N6 HO (Fig. 7b), where scatter of about 0.5–1 cm⁻¹ exceeds some error bars.

**Claims affected.** E-02, E-03, E-04, E-05, E-09, E-11, E-12, E-13, D-07.

**What would close it.** The full model equations. Fits with a CDW-appropriate self-energy. Window and peak-number sensitivity for q, λ and δ. Parameter covariances.

## Topic 4: Intensity normalization across temperature

**What the paper does.** "Normalised intensity" spectra, and integrated intensities in a.u. against T (Figs. 5c, 6c, S5a).

**What standard practice requires.** A stated normalization, by laser power, acquisition time, or a reference line. Correction for the Bose factor. Control of focus drift in the cryostat (core card C-PROCESSING 1).

**Assessment.** Gap.
- None is stated. Intensities fall 3–6× from TICDW to 300 K, the opposite of the Bose-factor trend, which is not commented on.
- The interpretations that rest on intensities (D-10; the ZF behaviour in D-03, D-05) are weakened.
- The intensity maximum at TICDW appears in all three modes at once (Fig. 6c), which argues that the feature is real.

**Claims affected.** D-03, D-05, D-09, D-10.

**What would close it.** The normalization procedure, Bose correction, and a T-independent reference line.

## Topic 5: First-principles calculations

**What the paper does.** VASP PAW-PBE, 400 eV, Γ-centred 4×16×3 k-mesh, forces < 0.001 eV/Å. Phonons by DFPT/PHONOPY on a 1×2×1 supercell. Band structure and Fermi surface via VASPKIT and FermiSurfer (SI p. 2).

**What standard practice requires.**
- For CDW phonon instabilities in metals: a q-grid or supercell that resolves q_CDW; the sensitivity of the imaginary modes to smearing and electronic temperature; the stated structure (relaxed or experimental, with a vdW correction for a layered material).
- For mechanistic claims: χ0(q) and λ(q) [C-003].

**Assessment.** Gap.
- The band structure and Fermi surface are standard and fit the ARPES picture [C-001].
- The 1×2×1 supercell samples qb = 0 and 0.5 only, so "close to 0.483" is set by the cell.
- The Γ-point Bg instability is not reconciled with the observed C2/m structure.
- Smearing, vdW and relaxation choices are not stated.
- No e-ph or susceptibility calculation supports the abstract's "channels mediating the anisotropic e-ph interaction".

**Claims affected.** B-04, B-06, B-08, F-01, F-07.

**What would close it.** A dense-q DFPT dispersion along b*, with smearing dependence. χ0(q). Mode-resolved λ(q). The structure and smearing stated.

## Topic 6: Samples, Cp and transport

**What the paper does.** CVT-grown crystals. XRD/Rietveld, HR-TEM and EDX. PPMS Cp and four-probe R along b.

**What standard practice requires.** Sample count and identity across techniques. Cp per mole, with sample mass. Composition from EDX in numbers.

**Assessment.** Sound for its purpose. Structure, phase purity and TICDW are adequately shown (A-01 to A-04). There are some gaps:
- No sample count, and no statement of whether Raman, Cp and R used the same crystal.
- Cp in µJ/K only.
- The cell volume is inconsistent with the lattice parameters (A-01).
- The SI's stated range for transport (to 150 K) does not match Fig. 2b (to 300 K).

**Claims affected.** A-01, A-03, A-05.

**What would close it.** Sample identifiers and counts, Cp normalized per mole, and EDX composition.

## Topic 7: Uncertainty and replication

**What the paper does.**
- Fit parameters are given with ± values (Tables S2, S3), and error bars appear on Figs. 5–7.
- TICDW is given as 61 ± 1 K.
- Ratios in the abstract are quoted without uncertainty.
- There is one crystal per geometry, as far as stated.

**What standard practice requires.** Uncertainties on derived ratios (core card C-UNCERTAINTY 2). Replication on more than one crystal, especially given the dependence of TICDW on disorder that the paper itself cites [19].

**Assessment.** Gap. Propagated, the λ ratio is 4.21 ± 0.60 and the δ ratio 2.96 ± 1.42. The abstract's "five times" and "threefold" do not reflect these. Replication is not stated.

**Claims affected.** E-05, E-09, A-03.

**What would close it.** Ratios with uncertainties, and the main T-dependent results repeated on a second crystal.

## Topic 8: Availability of data and code

**What the paper does.** No data or code availability statement. The SI includes the fit tables and figures.

**What standard practice requires.** Data for the main results deposited or available, with an identifier (core card C-AVAILABILITY).

**Assessment.** Gap. The raw spectra, the DFT inputs and outputs, and the fitting scripts are not available.

**Claims affected.** All quantitative claims (E-group), indirectly.

**What would close it.** A repository holding the spectra, the fit inputs and the DFT input files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis described to repeat | departs | Topic 3; E-02, E-03 |
| P-3 | Uncertainties on reported quantities | complies | Tables S2–S3; A-03; Topic 7 |
| P-4 | Uncertainty carried to derived ratios | departs | E-05, E-09; Topic 7 |
| P-5 | Calibration of shift and temperature | not enough detail to tell | Topic 1; A-03 |
| P-6 | Control: same mode in both geometries | departs | E-06; Topic 2 |
| P-7 | Analysis choices fixed in advance | not enough detail to tell | Topic 3 |
| P-8 | Alternatives tested | departs | D-02, D-08, D-10, E-06, F-01, F-07 |
| P-9 | Processing steps described | departs | Topics 3, 4 |
| P-10 | Unprocessed spectra shown | complies | Figs. 4, 5a, S3, S5a; D-01 |
| P-11 | Robustness to fitting choices | departs | E-02, E-03, E-06, E-13 |
| P-12 | Tier-3 evidence strength | departs | F-01, F-02, F-03 |
| P-13 | Independent lines of evidence | departs | B-06, F-01; A-05 |
| P-14 | Conclusions matched to results | departs | F-01 to F-05 |
| P-15 | Values beyond established limits | departs | E-04 |
| P-16 | Same values throughout | departs | C-02, C-03, E-01; A-01 |
| P-17 | Numbers that can be recomputed | departs | A-01, A-06, C-01, E-05, E-09, E-02 |
| P-18 | Figures show what the text says | departs | D-03, E-01, E-12 |
| P-19 | Separate measurements, separate data | complies | D-01 (HO and VO spectra differ visibly) |
| P-20 | Sample size and unit of replication | departs | Topic 6, Topic 7 |
| P-21 | Effect sizes with uncertainties | departs | E-05 |
| P-22 | Analysis choices disclosed (mode selection) | departs | E-09 |
| P-23 | Scatter consistent with error bars | complies | D-07; Topic 3 (N6 HO is borderline) |
| P-24 | Anharmonic model and heating | departs | Topic 1; Topic 3; E-02 |
| P-25 | e-ph term appropriate; units of λ | departs | E-02, E-04 |
| P-26 | Selection rules; same mode across geometries | departs | C-03, D-04, E-06, E-10 |
| P-27 | Fano analysis excludes overlap and truncation | departs | E-11, E-13 |
| P-28 | DFT q-sampling, smearing, structure | departs | B-06; Topic 5 |
| P-29 | χ(q) and λ(q) for the mechanism | departs | B-04, B-08, F-01, F-07 |

## Effect on verdicts

No verdict changed.
