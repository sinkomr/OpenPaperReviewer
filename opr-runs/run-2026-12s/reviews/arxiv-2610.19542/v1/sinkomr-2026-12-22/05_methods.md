# Phase 5: Methods deep-dive

## Topic 1: High-pressure optics and pressure environment

**What the paper does.** Gated devices on a diamond culet, 4:1 methanol-ethanol, ruby calibration at 4 K, one compression-decompression cycle (SM 2, Fig. S19).

**What standard practice requires.** Calibration at the measurement temperature, a statement of hydrostaticity, reversibility checks. Benchmark left as unverified judgement (P-10).

**Assessment.** Sound for calibration and reversibility checks; gap: no pressure uncertainty, and the medium solidifies with broadening above 3 GPa, which the paper states.

**Claims affected.** A-05, A-06.

**What would close it.** Helium medium; quoted pressure uncertainties; a second cycle.

## Topic 2: Continuum-model fit and Chern numbers (reviewer's recomputation)

**What the paper does.** Scans (V, Ψ), accepts points within 30% on up to four quantities, takes a centre point per pressure (SM 5, Fig. S9).

**What standard practice requires.** Parameter confidence regions and a check of derived conclusions against fixed parameters.

**Assessment.** Gap, with the forward calculation sound.

Reviewer's calculation: NumPy diagonalisation of the paper's H in a 61-vector plane-wave basis, J = 40 meV·nm, M = m0, a = 7.7 nm; Chern numbers by a lattice (Fukui) method on a 12×12 or 18×18 grid. The Zeeman term is taken as h_z τ_z [C-001].
- Forward check at (29, 22.5): X_I, X_II, X_III at −58.7, 2.4, 21.3 meV (paper Fig. S8: about −59, 3, 22). At (47, 34): −141.1, −48.2, −7.3 (paper −141, −48, −7).
- Representative points, |C| at h_z = 1.5: 1 at 0.0 and 0.5 GPa, 0 at 0.6 and all higher pressures.
- Boundary Ψ at V = 29 meV: J = 32: 19.5°; 33.6: 20.6°; 40: 25.5°; 48: 30.8°. h_z = 0.5: 42.0°; 3.0: 16.4°. M = 0.9-1.1: 26.2-24.8°.
- Fraction of the 30% region with |C| = 1: 1.00 (0.0), 0.92 (0.5), 0.34 (0.6), 0.00 (≥1.2 GPa). Inputs were read from Fig. S7b, spot A (about ±2 meV, ±0.05).
- 30% regions: V 18-48, Ψ 15.5-36° (0.5 GPa); V 28-79, Ψ 18.5-60° (3.0 GPa). With 20% tolerance no solution at 3.0 GPa; with 10% none at 0.0, 2.3, 3.0, 3.6 GPa. Grid: V 10-100 step 1 meV, Ψ 2-60 step 0.5°.

- Common values (Phase 7): every compression pressure (0.5-3.6 GPa) admits any single V of 28-48 meV, or any single Ψ of 19.5-35.5°.
- Chern numbers at J = 48 put the transition between 1.2 and 1.8 GPa; at J = 32 or 33.6 only the 0.0 GPa centre has |C| = 1.

**Claims affected.** C-02 to C-07, F-03.

**What would close it.** Confidence regions for (V, Ψ); Chern map over J, M, h_z uncertainty; field-dependent measurement.

## Topic 3: Spectral processing

**What the paper does.** Polynomial baseline, Lorentzians with a phase for X_I only (SM 4, Fig. S3).

**What standard practice requires.** Stated parameters and robustness of weights to the baseline.

**Assessment.** Gap: polynomial degree and fit ranges not stated; weights (a main model input) have statistical error bars only. Raw and processed spectra are shown (Fig. S3), which is good practice.

**Claims affected.** B-03, C-02, C-03.

**What would close it.** Baseline choice varied and its effect on A_i/A_I reported.

## Topic 4: Doping dependence and branch identification

**What the paper does.** Traces X_I and X_III peak energies against filling (Fig. 3); filling from spectral anomalies (Fig. S1).

**What standard practice requires.** Continuous identification of branches, uncertainties on shifts.

**Assessment.** Gap: X_II/X_III identity is uncertain near 1.2 GPa and no uncertainty is given on ΔE.

**Claims affected.** D-01, D-02, D-04.

**What would close it.** Multi-peak fits at every filling and pressure, deposited.

## Topic 5: Controls, replication and availability

**What the paper does.** 20° control device; second spot; data on request; no code.

**What standard practice requires.** Controls, independent samples, deposited data and code.

**Assessment.** Sound control for neutral excitons; gap: one moiré device; no control for the IX claims is possible in the misaligned device and none is claimed; data only on request.

**Claims affected.** B-07, F-02.

**What would close it.** A second moiré device; repository with spectra and model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 5 |
| P-2 | Uncertainties on headline values | departs | Topics 3, 4; E-01 |
| P-3 | Control without the effect | complies | B-06; Topic 5 |
| P-4 | Alternatives tested | departs | D-02 to D-04, E-04 |
| P-5 | Processing described and robust | not enough detail to tell | Topic 3 |
| P-6 | Conclusions match results | departs | F-03, C-06 |
| P-7 | More than one line of evidence | departs | C-06, D-04 |
| P-8 | Consistency across paper | departs | A-06, C-07, C-01 |
| P-9 | Devices and cycles | complies (stated: one of each) | Topic 5 |
| P-10 | Pressure environment | complies with stated limit | Topic 1 |
| P-11 | Uniqueness and robustness of fit | departs | Topic 2 |
| P-12 | Branch continuity | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
