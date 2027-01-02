# Phase 5: Methods

## Topic 1: Noise measurement and controls

**What the paper does.** 1 µA drive, ±2 mK stability, 1024 Hz for 4800 s, 1 mHz-1 Hz band, Welch (p. 3). Four-probe geometry is stated for resistivity.

**What standard practice requires.** A measured background and a check that voltage noise scales as current squared [C-006], and a bound on temperature-induced noise.

**Assessment.** Sound: long records, a second crystal, baseline consistent with earlier data at 150 K [C-005]. Gap: no background, current scaling, contact-noise or temperature-noise bound; ±2 mK allows a contribution as large as the signal, with a temperature dependence that also peaks near 99 K (C-06).

**Claims affected.** C-03, C-04, C-06, D-04, G-01.

**What would close it.** Noise against current at 80, 100, 115 K; temperature spectrum at the sample; a dummy resistor run.

## Topic 2: Noise data processing and internal consistency

**What the paper does.** Spectra, exponent, integrated variance (Eq. 2), PDFs, second spectra.

**What standard practice requires.** The plotted quantities follow from one another.

**Assessment.** α agrees with the spectra. Gap: Fig. 2(b) integrates to a much smaller variance rise than Fig. 2(d) (C-04); Fig. 2(a) trace amplitudes are hard to reconcile with the plotted variances; the Fig. 3(a-c) normalization is not stated (D-02); second spectra extend past the stated band.

**Claims affected.** C-04, D-02.

**What would close it.** Release of time series and analysis code.

## Topic 3: Thermopower

**What the paper does.** Steady-state gradient with Ni and Pt calibration, 80-375 K (Fig. S3); slopes of ΔV against ΔT (Fig. S4); S(T) for two crystals.

**What standard practice requires.** Calibration, repeated sweeps, uncertainties, a stated differentiation method.

**Assessment.** Sound: the calibration against two references is shown and the linear fits are shown. Gap: no uncertainties on S, undocumented derivative, raw 80 K data that disagree in sign with Fig. 4(a), sample II incomplete at 100 K.

**Claims affected.** E-02, E-05, E-06, E-07.

**What would close it.** Dense heating and cooling sweeps with error bars.

## Topic 4: Fits

**What the paper does.** Activation energy, Seebeck gap, linear fit above T_CDW (R² = 0.46), seven-parameter fit (Eq. 5).

**What standard practice requires.** Ranges, uncertainties and parameters that reproduce the curve.

**Assessment.** Gap: no ranges for the gaps; Eq. 5 parameters do not reproduce the curve (E-04). The printed Fermi-gas expression has a negative sign while the measured S above T_CDW is positive.

**Claims affected.** B-02, E-03, E-04.

**What would close it.** Fit details and unrounded parameters.

## Topic 5: Structure determination

**What the paper does.** Refinements at 300-95 K (Table S1), lattice parameters (Fig. S1).

**What standard practice requires.** Lattice constants with uncertainties, atomic coordinates, superlattice reflections or significance tests between space groups; the published CDW refinement of this compound is incommensurate [C-001].

**Assessment.** Gap: only R factors are tabulated despite the text saying parameters are listed; no treatment of the CDW satellites; C2 never refined; temperatures in Fig. S1 and Table S1 differ.

**Claims affected.** F-01, F-02, F-06.

**What would close it.** CIF files and a dense temperature series.

## Topic 6: First-principles calculations

**What the paper does.** Bands for I422, I4 and an imposed C2 Ta-displaced structure.

**What standard practice requires.** Stated code, functional, mesh, spin-orbit treatment and relaxation.

**Assessment.** Gap: none of these is stated; the C2 structure is imposed and represents the CDW displacement. A gap opening under an imposed tetramerization is a sound model exercise for the CDW.

**Claims affected.** F-02, F-03, F-04, G-07.

**What would close it.** Inputs and structures; a relaxation or phonon calculation that finds the distortion.

## Topic 7: Availability and replication

**What the paper does.** No data or code statement; two crystals for noise and thermopower, one for resistivity and diffraction as far as stated.

**What standard practice requires.** Data availability and a named sample per panel.

**Assessment.** Gap.

**Claims affected.** G-01.

**What would close it.** A data deposit and a sample table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 7 |
| P-2 | Uncertainties and calibration | departs (calibration of S shown) | Topics 3, 4 |
| P-3 | Controls and alternatives | departs | Topic 1; D-04 |
| P-4 | Processing described | departs | Topics 2, 3 |
| P-5 | Independent evidence for transition | departs | G-01, E-06 |
| P-6 | Internal consistency | departs | Topic 2; E-02, F-07 |
| P-7 | Replication and scatter | not enough detail to tell | C-05, E-07 |
| P-8 | Noise floor and current scaling | departs | Topic 1 |
| P-9 | Temperature-noise bound | departs | C-06 |
| P-10 | Variance matches spectra | departs | C-04 |
| P-11 | Seebeck offsets and reproducibility | departs | E-02, E-05, E-07 |
| P-12 | Diffraction evidence for symmetry | departs | Topic 5 |
| P-13 | DFT set-up and structure origin | departs | Topic 6 |

## Effect on verdicts

No verdict changed in Phase 5; changes made in Phase 7 are logged in 07_verification.md.
