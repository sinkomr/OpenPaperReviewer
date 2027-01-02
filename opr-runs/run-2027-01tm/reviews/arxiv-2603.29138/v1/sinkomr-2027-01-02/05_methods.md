# Methods deep-dive

## Topic 1: Structure and lattice constant

**What the paper does.** SAED on a FIB lamella; a = 6.13 Å used for all DFT.
**What standard practice requires.** A calibrated diffraction measurement with uncertainty and indexed superlattice reflections [C-001].
**Assessment.** Gap. The scale bars give 5.84–5.86 Å from {220}; 6.12 Å appears only along one distorted axis of Fig. S1; the [111] zone carries no information on D03 order. Electron-diffraction lengths are typically calibrated to a few percent, and no calibration is stated.
**Claims affected.** A-01, A-02, B-01, B-04, B-05, G-01.
**What would close it.** Report the single-crystal XRD cell parameters.

## Topic 2: Calculation versus experiment

**What the paper does.** AHC(E) on a 200³ mesh; EF chosen to match the measured AHC.
**What standard practice requires.** Same cell as the sample, independent EF, comparison of temperature dependence.
**Assessment.** Gap. The narrow peak (about 4.4 meV) cannot give a temperature-independent AHC; the dense mesh and Wannier interpolation are sound choices, convergence is not shown.
**Claims affected.** B-02, B-04, B-05.
**What would close it.** σxy(T) from the computed curve at the measured cell.

## Topic 3: Hall analysis

**What the paper does.** Converts ρyx to σyx; two-carrier fit to ±15 T.
**What standard practice requires.** Separation of ordinary and anomalous terms; joint fit with ρxx.
**Assessment.** The tensor inversion is sound and reproducible (1140 S/cm at 300 K). The two-carrier fit is not: printed parameters give ρxx(0) nine times too small.
**Claims affected.** C-02, C-04, C-05.
**What would close it.** Anomalous-Hall extraction from high-field slopes; full-range joint fit.

## Topic 4: Magnetoresistance and artefacts

**What the paper does.** Field sweeps to 33 T at many angles, 9 T sweeps at three temperatures, a squeeze test.
**What standard practice requires.** Exclusion of jetting, magnetic scattering and AMR [C-003, C-004].
**Assessment.** The angle series to 33 T and the second specimen (Fig. S16) are good practice. Gap: magnetic and disorder-related negative MR is not excluded (magnon suppression is relevant at 100-300 K, not at 1.8 K [C-004]), and zero-field offsets between angles are not discussed.
**Claims affected.** D-02, D-04, D-06, D-08.
**What would close it.** Non-Weyl or EF-shifted reference crystal; exponent and angle-width analysis.

## Topic 5: Planar effects

**What the paper does.** Angle sweeps of ρxx and ρyx at 9 T, 2–400 K.
**What standard practice requires.** Both field polarities, misalignment removal, one sign convention, tensor consistency [C-002].
**Assessment.** Gap: relative PHE/PLMR sign differs between 2 and 300 K; Fig. 4b does not follow from Fig. 4a.
**Claims affected.** E-01, E-02, E-04, E-05.
**What would close it.** Release raw angle sweeps and state symmetrisation and wiring.

## Topic 6: Low-temperature power law

**What the paper does.** Fits AT^n, 60 mK–4 K, in 3 T.
**What standard practice requires.** Change well above noise, n with interval, zero field; γ for Kadowaki–Woods [C-005].
**Assessment.** Gap: total change equals the noise level.
**Claims affected.** F-01, F-02.
**What would close it.** Wider range and lower noise at zero field; specific heat.

## Topic 7: Samples, statistics and availability

**What the paper does.** Two of more than 50 crystals selected by RRR; sample 2 in Fig. S16; data on request; no code.
**What standard practice requires.** Stated selection (done) and deposited data.
**Assessment.** The selection rule is stated and a second specimen reproduces the AHC (about 1300 S/cm) and the MR signs, which is sound. No data or code deposit.
**Claims affected.** none directly.
**What would close it.** Deposit raw sweeps, DFT inputs and Wannier files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties and calibration | departs | Topics 1, 3 |
| P-3 | Competing transport terms removed | departs | C-02, C-04 |
| P-4 | Controls for mechanism | departs | D-04, D-06 |
| P-5 | Fit ranges justified | departs | C-04, D-02 |
| P-6 | Fitted change above noise | departs | F-01 |
| P-9 | Structural order and cell | departs | A-01, A-02 |
| P-10 | Evidence proportional to claim | departs | G-01 |
| P-11 | Consistent values everywhere | departs | G-04, C-01 |
| P-12 | Numbers recomputable | departs | C-04 |
| P-13 | Record claims backed | departs | B-03, B-06, D-08 |
| P-14 | Citations support statements | departs | B-07, G-03 |
| P-15 | Calculation compared like with like | departs | B-05 |
| P-16 | Anomaly alternatives excluded | departs | D-05, D-06 |
| P-17 | One tensor for PHE and PLMR | departs | E-01, E-04 |
| P-18 | Power law and KW basis | departs | F-01, F-02 |

## Effect on verdicts

No verdict changed.
