# Phase 5: Methods

## Topic 1: Phase identification

**What the paper does.** XRD for DAC Y3 (bcc lattice) and Y6 (lower hydrides); none for the transport cells Y1, Y2, or for Y4, Y5, Y7 (p. 3, Table S1). Phases in Y1/Y2 are assigned by Tc.

**What standard practice requires.** Diffraction on the measured cell, or a stated reason why not; Kong et al. identify their phases by XRD [C-001].

**Assessment.** Gap. The paper gives a reason for Y1 (pulsed-cell geometry) but not for the others. It matters most for the Pd/Al results.

**Claims affected.** A-05, A-06, C-04, D-02, D-03, D-05, D-08.

**What would close it.** XRD of each heated sample.

## Topic 2: Transport and its evidence

**What the paper does.** Four-contact van der Pauw, warming and cooling, multiple channels, zero-level insets (Figs. 1, S3, S4).

**What standard practice requires.** Zero resistance within noise, hysteresis check, field suppression.

**Assessment.** Sound. The Y1 and 205 GPa Y2 transitions drop to the noise floor, hysteresis is small and reported, field suppression is shown to 16 T and, on Y1, to about 40-60 T. Extra steps are reported openly.

**Claims affected.** A-01, A-04, B-03, B-04.

**What would close it.** Nothing essential; state the Tc and width criteria.

## Topic 3: Pulsed-field analysis

**What the paper does.** 150 ms pulses, 7.77 kHz, phase-corrected Re Z, Cernox on the gasket; Bc2 from Figs. 1b, 1c, 1f.

**What standard practice requires.** Stated criterion per data set, heating check, temperature uncertainty.

**Assessment.** Gap: three inconsistent field sets, no heating test, no uncertainties.

**Claims affected.** B-01, B-02, B-07.

**What would close it.** Table of fields at 10, 50, 90 % with up- and down-sweep comparison.

## Topic 4: RF transmission

**What the paper does.** Lenz-lens transmission at 0.555-5 MHz (19.9 MHz in Y4), 2nd harmonic under 19 Hz modulation.

**What standard practice requires.** Background or non-superconducting control, field dependence.

**Assessment.** Sharp, multi-frequency anomaly in Y3 is a strength; no empty-lens run, unexplained steps at 185 and 215 K and a sign reversal at 555 kHz; Y4 signal is weak.

**Claims affected.** C-01, C-04, C-06.

**What would close it.** Empty or normal-metal lens run; field dependence of the step temperature.

## Topic 5: Controls for doping experiments

**What the paper does.** One loading each of Y3Pd, Y/Pd film and Y-Al.

**What standard practice requires.** A matched undoped control and evidence that the hydride formed.

**Assessment.** Gap.

**Claims affected.** D-02, D-03, D-05.

**What would close it.** Matched Y control, XRD, repeats.

## Topic 6: Calculations

**What the paper does.** PBE, converged k-grids, DFPT, SSCHA with moment tensor potentials, DOS rescaling, full-bandwidth isotropic ME and SCDFT (pp. S3-S5).

**What standard practice requires.** Convergence tests, potential validation errors, separation of effects, benchmark against measured compounds.

**Assessment.** The settings are reported in detail and two Coulomb treatments are compared, which is a strength. Gaps: no MTP validation errors, one μ*, one pressure per compound, no uncertainty on Tc, and the YH6 benchmark is missed by 20-28 K after SSCHA.

**Claims affected.** E-01, E-04, E-05, F-01, F-02.

**What would close it.** MTP force and phonon errors against DFT; Tc against μ* and pressure.

## Topic 7: Consistency, derived numbers and availability

**What the paper does.** "All relevant data are available from the corresponding authors upon request"; no code statement.

**What standard practice requires.** Deposited data and analysis (FAIR).

**Assessment.** Gap. Several internal mismatches: abstract ranges, Fig. 1c/1f, Fig. S4d against the text, ξ and λ values, the (Y,Ce)H10 arithmetic, the µK estimate.

**Claims affected.** A-02, A-08, B-02, B-05, E-10, E-13.

**What would close it.** Deposit R(T), R(B), RF traces and input files; correct the listed values.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties and criteria | departs | A-02, B-01; Topic 3 |
| P-3 | Pressure and thermometry calibration | departs (pressure stated ±5 GPa; no thermometry uncertainty) | Topic 3 |
| P-4 | Controls | departs | Topics 4, 5 |
| P-5 | Alternatives tested | departs | C-01, D-02, B-07 |
| P-6 | Processing described and robust | departs | B-01, B-05 |
| P-7 | Evidence in proportion | departs | E-09, F-01, F-02 |
| P-8 | Same values everywhere | departs | A-02, B-05, E-13 |
| P-9 | Numbers recomputable | departs | A-08, B-06, E-10 |
| P-10 | Figures match text | departs | B-02, C-03 |
| P-11 | Independent loadings | departs | Topics 1, 5 |
| P-12 | Phase identified by XRD | departs | Topic 1 |
| P-13 | Bc2 criterion and prior data | departs | B-01, B-07 |
| P-14 | RF screening vs conductivity | not enough detail to tell | C-01; Topic 4 |
| P-15 | Tc causes separated, benchmarked | departs | E-01, E-04, E-05 |

## Effect on verdicts

No verdict changed in this phase (Phase 7 changes are logged in 07_verification.md).
