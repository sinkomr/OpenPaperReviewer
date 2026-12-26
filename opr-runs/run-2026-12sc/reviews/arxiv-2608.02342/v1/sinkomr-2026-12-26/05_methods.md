# Phase 5: Methods deep-dive

## Topic 1: pressure environment across techniques

**What the paper does.** Transport uses c-BN/epoxy as the pressure medium (p. 3-4), Raman uses Daphne 7373 (p. 4), and XRD states no medium and no pressure calibrant (p. 4).

**What standard practice requires.** Onsets compared between techniques should be taken under the same or demonstrably equivalent stress conditions. Daphne 7373 solidifies at 2.2 GPa at room temperature [C-014].

**Assessment.** Gap. All three onsets lie above the range where any of these media is known to be hydrostatic, and they differ.

**Claims affected.** D-04, D-09, F-01.

**What would close it.** State the XRD medium and calibrant; repeat transport and XRD with one medium.

## Topic 2: high-pressure transport

**What the paper does.** Four-probe van der Pauw contacts, 4He to 1.8 K and 3He to 0.3 K, field dependence at two pressures (p. 3-4).

**What standard practice requires.** Zero resistance or field suppression to identify superconductivity; low-temperature data bracketing the onset; repeat or decompression runs for normal-state anomalies.

**Assessment.** Sound for superconductivity at 25 to 46 GPa: zero resistance and field suppression are shown. Gap for the onset (no 0.3 K data between 3.1 and 9.5 GPa) and for the low-pressure anomaly (three pressures; the 0.7 GPa curve has an unexplained upturn above 250 K). Two-step transitions at 34.8 and 45.7 GPa are not discussed.

**Claims affected.** B-02, B-03, C-02, C-05, D-08.

**What would close it.** Denser pressure points at 1.7 to 5.1 and 3 to 20 GPa, with current and field tests.

## Topic 3: powder XRD and equation of state

**What the paper does.** Le Bail refinement of five points below and five above 4.5 GPa, piecewise second-order Birch-Murnaghan fits (p. 5-6).

**What standard practice requires.** Shown fits with residuals, uncertainties on lattice parameters and EoS parameters, and dense points around a claimed discontinuity.

**Assessment.** Gap. The refit of the plotted volumes reproduces the two moduli (59 +/- 3 and 117 +/- 3 GPa), so the arithmetic is sound. A single third-order fit is as good (rms 0.11 against about 0.1 GPa), though with an unusually large B0' of 33 +/- 16. No fits, residuals or uncertainties are shown, and diffraction peaks are broad from the first pressure.

**Claims affected.** D-01, D-02, D-04, D-05, D-07, D-09.

**What would close it.** Le Bail plots, uncertainties, an f-F analysis, and finer steps.

## Topic 4: Raman analysis

**What the paper does.** Multi-Lorentzian fits, shown at 3.0, 4.2 and 9.9 GPa; peak positions to 22.4 GPa (p. 6-7).

**What standard practice requires.** A stated background and normalisation; fits shown where claims are made; thermal and frequency factors handled before intensities are read as a density of states [C-010].

**Assessment.** Sound for tracking peak positions. Gap for intensity arguments, which have no integrated or normalised measure and no fitted panel above 9.9 GPa.

**Claims affected.** D-06, D-12, D-13, F-03, F-04.

**What would close it.** Reduced spectra and integrated low-frequency fractions at 10 to 31 GPa.

## Topic 5: separating disorder from pressure

**What the paper does.** All changes are followed on compression only.

**What standard practice requires.** A control that varies one of disorder or pressure at fixed other, such as decompression of an irreversibly amorphized sample.

**Assessment.** Gap. Disorder, volume and electronic structure move together.

**Claims affected.** F-02.

**What would close it.** Tc and XRD on decompression.

## Topic 6: calculations

**What the paper does.** VASP, PBE, PAW, 450 eV cutoff, XRD lattice parameters with relaxed positions, at 0.8 to 4.5 GPa (p. 4, 7). Spin-orbit coupling is not mentioned.

**What standard practice requires.** For a telluride with topological crossings, a statement on spin-orbit coupling and a k-mesh for the DOS.

**Assessment.** Gap, limited in effect: the calculations carry no headline claim, and the 2.6% DOS variation is too small for the role suggested for it.

**Claims affected.** E-01, E-02.

**What would close it.** State the settings; show transport-relevant quantities.

## Topic 7: availability

**What the paper does.** No data or code statement. Figs S1-S3, S5 and S6 are cited but are not in the arXiv version.

**What standard practice requires.** Data and supplement accessible with the paper.

**Assessment.** Gap. A journal version exists whose supplement may hold these figures; it could not be opened from this session.

**Claims affected.** B-04, D-14, E-01.

**What would close it.** Post the supplement and source data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement availability | departs | Topic 7 |
| P-2 | Uncertainties | departs | C-04, D-02, D-04 |
| P-3 | Calibration of instruments | not enough detail to tell | Topic 1 |
| P-4 | Controls or nulls | departs | Topic 5 |
| P-5 | Alternatives tested | departs | D-07, F-02 |
| P-6 | Processing described | departs | Topics 3, 4 |
| P-7 | Evidence matched to claim | departs | D-07, F-04 |
| P-8 | Conclusions match results | departs | F-01, G-05 |
| P-9 | Values agree across paper | departs | D-06, D-08, D-12 |
| P-10 | Derived numbers recompute | complies | D-04, D-05, C-04 |
| P-11 | Figures show what text says | departs | D-12; Fig. 2c line |
| P-12 | Number of samples and runs | not enough detail to tell | B-04, D-14 |
| P-13 | Superconductivity tests and onset | departs | C-02, C-03 |
| P-14 | Intrinsic normal-state change | not enough detail to tell | B-02 |
| P-15 | Comparable pressure media | departs | Topic 1 |
| P-16 | Quantified amorphization | departs | D-09 |
| P-17 | Raman intensity corrections | departs | F-03 |

## Effect on verdicts

No verdict changed.
