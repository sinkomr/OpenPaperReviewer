# Phase 5: Methods deep-dive

## Topic 1: Transport measurement and conversion to sheet resistance

**What the paper does.** Four-terminal ρxx, Rxy, V-I and dc-biased dV/dI on a dual-gated hBN-encapsulated ATTG device (pp. 3-8, Figs. 1-4). Contact configuration, excitation current and frequency, lock-in use and the geometric factor are not in the main text; sample information is deferred to SM Note 1 (not supplied).

**What standard practice requires.** State terminal configuration, excitation and its independence, and the geometric factor with its uncertainty (T-TRANSPORT 1, 2, 6).

**Assessment.** Gap. Zero resistance, the crossing and the nonlinear features are clear, so the qualitative observations are sound. But two headline numbers are compared with h/4e² (Rc = 0.62RQ, saturation 1.05RQ) without the geometric-factor uncertainty, so their closeness to RQ cannot be weighed.

**Claims affected.** C-02, D-11, B-06.

**What would close it.** Device image, channel dimensions, geometric factor with uncertainty, excitation level.

## Topic 2: Thermometry, electron temperature and heating

**What the paper does.** Data to 60 mK; dc bias to ±200 nA. No thermometer, filtering or electron-temperature information is given. Fig. 2(a) shows curves on both sides of Bc flattening below ~0.3 K; the scaling window stops at 0.3 K.

**What standard practice requires.** Measure the electron temperature or show the low-T behaviour does not depend on filtering and excitation; separate Joule heating from intrinsic nonlinearity (T-CRYOGENICS-THERMOMETRY 3, 5; T-TRANSPORT 6). [64] (C-007) explicitly checked that its low-T saturation is not due to rf leakage.

**Assessment.** Gap, and the most consequential one: the low-T saturation (D-10, D-11), the restriction of scaling to T ≥ 0.3 K (C-03), the zero-bias peak (D-08) and the high-bias convergence (E-05) can all be shaped by electron heating. An order-of-magnitude estimate at 200 nA (P ≈ 160 pW; Te of order 2-3 K with Wiedemann-Franz cooling) places the electrons in the 2-6 K plateau.

**Claims affected.** C-03, D-08, D-10, D-11, E-05.

**What would close it.** Electron thermometry (e.g. from a calibrated R(T) at a field/filling where R is T-sensitive), filtering description, and a dV/dI(Idc) vs R(T) mapping.

## Topic 3: Finite-temperature scaling analysis

**What the paper does.** Collapse of 0.30-1.10 K isotherms with zνB = 2.3 (Fig. 2c); doping and in-plane versions in SM.

**What standard practice requires.** Fitting procedure, uncertainty, sensitivity to window and Bc, behaviour at the lowest T, fixed-exponent comparisons (CL-PHASE-TRANSITIONS 5-6; [68], C-003).

**Assessment.** Gap. The collapse looks reasonable, but no uncertainty or procedure is given, the window is narrow, and data below 0.3 K are excluded where curves flatten. The axis unit is mislabelled (T/K^2.3 for T/K^0.43).

**Claims affected.** C-03, C-04, D-12.

**What would close it.** Procedure, uncertainty, window dependence, fixed 4/3 vs 7/3 comparison.

## Topic 4: Identification of the bosonic insulator (controls and alternatives)

**What the paper does.** Combines Rc ~ RQ, zν, near-zero Hall, lnT, ZBA, high-bias convergence and RQ-saturation into a bosonic-insulator case (pp. 5-9).

**What standard practice requires.** Test ordinary alternatives by measurement (C-CONTROLS 3) and use at least one probe sensitive to pair charge or pair amplitude (CL-PHASE-TRANSITIONS 1).

**Assessment.** Gap. Each signature has an untested fermionic or artefactual alternative (interaction corrections, C-005/C-008; heating; normal-state resistance), and the closest prior work on the same material class attributes a similar weak insulator to Anderson localization (C-007). The signatures are consistent with each other because several derive from one normal-state curve (Rc = ρN = high-bias plateau; T* = T∆).

**Claims affected.** B-04, C-02, D-02, D-05, D-06, D-08, D-12, E-05, F-04.

**What would close it.** A pair-charge-sensitive probe; a quantitative comparison with interaction-correction theory; heating control.

## Topic 5: Sample characterization and replication

**What the paper does.** One main device (θ ≈ 1.30°); a second device (1.26°) and other contact pairs only in SM Notes 2-3. No twist-angle homogeneity, mobility or images.

**What standard practice requires.** Twist angle measured in the finished device and its homogeneity; number of devices measured and shown (T-VAN-DER-WAALS 2-4; T-REPRODUCIBILITY-ACROSS-SAMPLES 1-2).

**Assessment.** Gap for the "universal" and "clean" claims; adequate for single-device observations.

**Claims affected.** C-02, C-05, F-05.

**What would close it.** SM Notes 1-3; twist-angle maps from multiple contact pairs.

## Topic 6: Phenomenological model

**What the paper does.** Two-channel conductance model (Andreev coherent + Coulomb-blockade incoherent) giving qualitative agreement (Fig. 4c); details in SM.

**What standard practice requires.** Parameters, constraints, uncertainties, residuals, comparison with alternatives (T-MODEL-FITTING 1, 2, 4-7).

**Assessment.** Gap: the model is presented as illustrative; parameters and the Idc → ε mapping are not given, so it cannot discriminate mechanisms. The schematic picture (Fig. 4a) is a clear statement of the authors' hypothesis.

**Claims affected.** F-01, F-02, F-03.

**What would close it.** SM fitting section, parameter table, an alternative-model comparison.

## Topic 7: Data, code and supplementary availability

**What the paper does.** "The data that support the findings of this study are openly available." No location; no code statement; SM is a placeholder [47].

**What standard practice requires.** A repository or DOI (C-AVAILABILITY 1-2).

**Assessment.** Gap. Six claims receive Cannot Evaluate because the SM is missing.

**Claims affected.** B-07, C-05, C-06, D-09, E-02, F-02.

**What would close it.** Post the SM and a data repository link.

## Topic 8: Superconducting baseline (sound practice)

**What the paper does.** Zero resistance over a filling range (Fig. 1a), Tc criterion stated with a 10-30% error band (Fig. 1c), BKT V-I analysis (Fig. 1e), D-dependence of Tc, ν-T phase diagram.

**What standard practice requires.** Stated Tc criterion and agreement between criteria (CL-SUPERCONDUCTIVITY 1, 4).

**Assessment.** Sound. The superconducting state and its 2D BKT character are documented in the standard way for gated moiré devices; error bars from a criterion range are given for Tc.

**Claims affected.** A-02, A-04.

**What would close it.** Optional: α(T) plot and residual-resistance resolution.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 3, 6 |
| P-3 | Same value everywhere | departs | C-02 ("universal" vs "not strictly universal"); A-05 |
| P-4 | Derived numbers recomputable | complies | C-02 (0.617); B-06 (1.05) |
| P-5 | Figures match text, axes | departs | C-03 (axis unit) |
| P-6 | Separate panels show different data | complies | Fig. 3c-e, 4b compared; consistent, not duplicated |
| P-7 | Control where effect absent | departs | D-12; Topic 4 |
| P-8 | Protection against expectation | not enough detail to tell | Topic 3 |
| P-9 | Alternatives tested | departs | D-05, D-08, E-05; Topic 4 |
| P-10 | Tier-3 evidence strength | departs | B-04, C-04, D-11, D-12, F-04 |
| P-11 | Independent lines of evidence | departs | D-12, B-04 |
| P-12 | Conclusions matched to results | departs | B-04, F-04 |
| P-13 | Values beyond limits | complies | E-01 (Pauli-limit excess noted, known in moiré graphene) |
| P-14 | Processing steps described | not enough detail to tell | Topics 1, 3 |
| P-15 | Unprocessed data shown | complies | Fig. 2a-b raw isotherms |
| P-16 | Robustness to processing | departs | C-03 |
| P-17 | Number of samples | departs | C-05; Topic 5 |
| P-18 | Effect sizes with uncertainty | departs | C-03 |
| P-19 | Analysis choices disclosed | departs | C-03 (window, exclusion below 0.3 K) |
| P-20 | Scatter matches measurement | not enough detail to tell | B-03 (T* error bars unexplained) |
| P-21 | Uncertainty stated | departs | C-01, C-03 |
| P-22 | Uncertainty propagated | departs | C-02, D-11 |
| P-23 | Calibration described | departs | Topics 1, 2 |
| P-24 | Order parameter measured | departs | B-04, D-12 |
| P-25 | Transition vs crossover | departs | B-04 (T* is a shallow minimum) |
| P-26 | Scaling range and sensitivity | departs | C-03, C-04 |
| P-27 | Quantum criticality toward T = 0 | departs | C-03 (stops at 0.3 K) |
| P-28 | Transition width / inhomogeneity | not enough detail to tell | F-05; Topic 5 |
| P-29 | Zero resistance resolution | not enough detail to tell | A-02 |
| P-30 | Tc definition, agreement | complies | A-04 |
| P-31 | Critical field/current criteria | not enough detail to tell | E-01 (4.6 T in SM); Ic from dV/dI peak |
| P-32 | Density-wave evidence | departs | B-02 |
| P-33 | Terminal configuration, contacts | not enough detail to tell | Topic 1 |
| P-34 | Geometry factor | not enough detail to tell | C-02, D-11; Topic 1 |
| P-35 | Hall offsets, antisymmetrization | not enough detail to tell | D-01, D-02 |
| P-36 | Excitation, heating | departs | D-08, E-05; Topic 2 |
| P-37 | Twist angle in finished device, homogeneity | not enough detail to tell | F-05; Topic 5 |
| P-38 | Device images, clean region | departs | F-05 |
| P-39 | Carrier density calibration | not enough detail to tell | A-01, A-05 |
| P-40 | WL argument and interaction alternative | departs | D-04, D-05 |
| P-41 | Coulomb-blockade conditions | departs | F-01 |
| P-42 | Thermometer calibration | not enough detail to tell | Topic 2 |
| P-43 | Electron temperature | departs | D-11, E-05; Topic 2 |
| P-44 | RF filtering | not enough detail to tell | Topic 2 |
| P-45 | Model form and parameters | departs | F-01 |
| P-46 | Correlations, residuals | departs | F-01, C-03 |
| P-47 | Fixed parameters, uncertainty method | departs | C-03, F-01 |
| P-48 | Devices made and measured | departs | C-05, B-07 |
| P-49 | Independent replicates | not enough detail to tell | C-05 (SM) |
| P-50 | Comparison with other labs | departs | C-02, C-04 |
| P-51 | Crossing drift, Griffiths alternative | departs | C-03, C-04 |
| P-52 | BKT α(T), Halperin-Nelson | not enough detail to tell | A-04 |

## Effect on verdicts

No verdict changed.
