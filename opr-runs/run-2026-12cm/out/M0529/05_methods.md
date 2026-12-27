# Phase 5: Methods deep-dive

## Topic 1: IXS measurement, cell and pressure

**What the paper does.** ID28 at 1.6 meV, 8 Q values, a BeCu piston-cylinder cell with about 15 mm^3 of sample; resolution measured on Plexiglass; pressure from a ruby calibration against piston load, ±0.7 kbar (S2-A, Fig. S4).

**What standard practice requires.** A stated background treatment and pressure determination.

**Assessment.** Sound in its main lines: the large volume gives 56 spectra of good quality, and the resolution is measured. Gaps: no empty-cell IXS spectrum is mentioned (the cell enters only through the free central Lorentzian and a flat background); pressure is not measured during the runs; ±0.7 kbar is 70 % of the lowest pressure; counting times and repeats are not given.

**Claims affected.** A-04, B-06.

**What would close it.** An empty-cell spectrum at each Q, and the pressure record per run.

## Topic 2: Line-shape analysis

**What the paper does.** Central Lorentzian plus DHOs and flat background; reversible-jump Bayesian selection of k, prior tests, k ≤ 3 rerun, least-squares and information-criterion checks (S2-B, S2-C).

**What standard practice requires.** Tests of the mode number and of the dependence of parameters on the model [C-005], including interaction terms proposed for liquid water [C-002].

**Assessment.** Sound within the DHO family, and more thorough than a single fit: the supplement reports that the k = 3 analysis changes the LF damping. Gaps: no interference term and no other central-line shape; noise model ignores the experimental error bars, which are overestimated by about 35 % (χ²/N ≈ 0.55).

**Claims affected.** A-06, B-01, B-05.

**What would close it.** A model comparison that includes the quasi-elastic–acoustic interaction.

## Topic 3: Q averaging and the pressure dependence

**What the paper does.** Frequencies and damping ratios are averaged over Q ≥ 10 nm^-1 (Fig. 3a, b); the supplement calls the LF frequency flat from Q ≥ 7 nm^-1.

**What standard practice requires.** A justified window and its effect on the result.

**Assessment.** Gap. The hardening is about 55 % for Q ≥ 10 and 15–20 % at 5.5–8.7 nm^-1 (Fig. S10). Pressure independence of Γ/Ω is robust within errors.

**Claims affected.** B-04, B-06.

**What would close it.** A table of Ω_LF(Q, P) with uncertainties and results for alternative windows.

## Topic 4: The transverse-acoustic test

**What the paper does.** Compares Ω_LF with sqrt(G∞/ρ), G∞ from a visco-elastic analysis of H2O and ρ of D2O (Table S5).

**What standard practice requires.** A modulus used within its continuum assumptions [C-001]; a transverse assignment checked against current correlations [C-011].

**Assessment.** Gap. The arithmetic is right (1.007), but a long-wavelength modulus is compared with a plateau at Q ≥ 10 nm^-1, where the TA character of the liquid feature is reported as undecidable [C-011]. No liquid simulation is done.

**Claims affected.** C-02, E-01.

**What would close it.** Transverse current spectra of liquid water at the measured pressures.

## Topic 5: Isotope comparison

**What the paper does.** ΩD/ΩH at 4 kbar, 0.92±0.06 (Fig. S13); H2O also at 2 kbar.

**What standard practice requires.** Precision enough to separate the hypotheses, at matched conditions.

**Assessment.** Gap. The test separates molecular from proton-only motion (3.5σ) but not from no shift (1.3σ), and cannot separate acoustic from molecular optic modes at any precision.

**Claims affected.** C-03, C-04, C-05.

**What would close it.** For the acoustic/optic question, a different observable: eigenvector or current analysis.

## Topic 6: Ice VI experiment and calculation

**What the paper does.** IXS on ice VI at 10 kbar; PBE phonons for 45 proton configurations with statistical weights; oxygen-only IXS cross-section (S1).

**What standard practice requires.** Comparison of spectra and, for mode character, eigenvectors.

**Assessment.** The treatment of proton disorder by a weighted 45-configuration average is a sound and demanding calculation, and it reproduces the main bands qualitatively. Gaps: no overlay of calculation on data; no eigenvector analysis behind the sub-network assignment; lattice parameters are for 225 K (stated).

**Claims affected.** D-03, D-05, D-06, E-02.

**What would close it.** Overlays per Q and eigenvector projections.

## Topic 7: Inelastic neutron scattering

**What the paper does.** IN8, D2O at 5 kbar, Q = 2–4 nm^-1, empty-cell subtraction by model sum (S3, Figs. S22–S24). Scans at 2.5 and 3.5 nm^-1 are listed and not shown.

**What standard practice requires.** Fit statistics for competing models; all scans reported.

**Assessment.** Gap. The supplement itself describes the sample signal as very low and two of three Q as not discriminating; no χ² or evidence values are given.

**Claims affected.** C-06, C-08.

**What would close it.** All five scans with fit statistics.

## Topic 8: Availability

**What the paper does.** No data or code statement; an ILL DOI for the INS experiment (ref. [49]) and an ESRF proposal number.

**What standard practice requires.** Deposited spectra and analysis code.

**Assessment.** Gap: the Bayesian fits and the DFT inputs cannot be rerun.

**Claims affected.** none.

**What would close it.** Deposit of IXS spectra, resolution functions, fit code and DFT inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 8 |
| P-2 | Uncertainties on headline numbers | complies | claim B-06; Topic 3 |
| P-3 | Pressure calibration | departs | Topic 1 |
| P-4 | Null or control comparison | departs | Topic 1; claim A-06 |
| P-5 | Alternatives tested by measurement | departs | claims C-02, E-01 |
| P-6 | Fit choices and robustness | complies | Topic 2 |
| P-7 | Evidence matches claim size | departs | claims E-01, E-03 |
| P-8 | Conclusions no stronger than results | departs | claims E-03, E-04, B-05 |
| P-9 | Samples and pressures consistent | departs | claim A-03 |
| P-10 | Derived numbers recompute | complies | claims B-06, C-01 |
| P-11 | Effects against uncertainties | departs | claim C-03 |
| P-12 | Stability against line-shape model | departs | Topic 2 |
| P-13 | Mode number tested | complies | claim A-05 |
| P-14 | Transverse check in the liquid | departs | Topic 4 |
| P-15 | Modulus within its assumptions | departs | Topic 4 |
| P-16 | Comparison with earlier IXS | departs | claim B-03 |
| P-17 | Isotope test resolving power | departs | Topic 5 |
| P-18 | Eigenvectors and quantitative comparison | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
