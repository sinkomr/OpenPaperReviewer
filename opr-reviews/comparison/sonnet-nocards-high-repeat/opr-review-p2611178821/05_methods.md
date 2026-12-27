# Phase 5: Methods deep-dive

## Topic 1: Transport measurement, thermometry and filtering

**What the paper does.** Four-terminal sheet resistance rho_xx, Hall resistance, V-I curves and dV/dI versus dc bias on a dual-gated hBN-encapsulated device, from 60 mK to 7.5 K, with fields up to about 4 T (out of plane) and 7 T (in plane) (Figs. 1-3). The main text gives no excitation current or frequency, no thermometry, no rf filtering, no device dimensions and no electron-temperature estimate.

**What standard practice requires.** For sub-kelvin transport near a superconducting transition, an excitation small compared with the critical current, filtering against rf and demonstrated thermalisation are expected; a related trilayer study documents a check that the low-temperature saturation of the resistance is independent of measurement conditions and not due to rf leakage [C-001]. For dc-bias dV/dI the dissipated power and the electron temperature matter.

**Assessment.** Gap. The data are of apparently good quality (smooth curves, clean zero resistance, symmetric dV/dI), but the central saturation claims (C-03) and the high-bias claims (C-09) depend on the electron temperature, which is not shown. Dissipation is about 4.5 pW at 30 nA and about 160 pW at 200 nA in the plotted resistance range (I^2 R).

**Claims affected.** C-02, C-03, C-09, B-05.

**What would close it.** Excitation and filtering details; electron thermometry (noise or a calibrated reference) under bias; dV/dI(I) compared with R(T).

## Topic 2: Device, sample characterisation and replication

**What the paper does.** One ATTG device with theta about 1.3 degrees (Fig. 1c) is the source of all main-text data; a "separate device" and a 1.26 degree sample, other contact pairs and other D appear only in SM Notes 2, 3, 4, 5, 7. Sample information is in SM Note 1.

**What standard practice requires.** A universality claim needs independent devices (P-20); the paper claims universality (B-03, B-13).

**Assessment.** Gap in the supplied material: the replication is not available (all of it is SM) and is the sole support for "universal". The device shows signs of high quality (zero resistance over a range of filling, V~I^3, Fig. 1e) but no disorder metric is given.

**Claims affected.** B-03, B-13, A-10, E-02.

**What would close it.** SM Notes 1-3 with parameters per device.

## Topic 3: Crossing point and finite-temperature scaling

**What the paper does.** Isotherms ρ(B) at 0.3-1.9 K cross near 4 kOhm (Fig. 2b); the collapse in 0.3-1.1 K gives zνB = 2.3 (Fig. 2c) with Bc and Rc.

**What standard practice requires.** The scaling analysis of the field-tuned SIT is standard; benchmark work quotes the uncertainty on zν and tests fixed exponents [C-003], and reviews emphasise the large spread of exponents and critical resistances and the limits of the analysis [C-008]. Bc2 and the normal-state resistance are used to place the system on the phase diagram [C-003].

**Assessment.** Mixed. Sound: a clean-looking collapse over nine isotherms (B-09), a crossing that does not visibly drift (B-01). Gap: no uncertainty on zνB, no fit procedure, Bc stated as 0.345 T against arrows near 0.37-0.38 T, no test of alternative fixed exponents, no Bc2 or normal-state resistance comparison, and window ending near Tc.

**Claims affected.** B-01, B-03, B-09, B-10, B-11.

**What would close it.** Fit method, uncertainties, collapses at fixed exponents (4/3, 3/2, 7/3), Bc2 and normal-state resistance for the same state.

## Topic 4: Controls and alternative explanations for the insulating state

**What the paper does.** Excludes weak localisation by the persistence of ln T at 1 T (B-06), cites a Coulomb-interaction theory [67] for ln T and the ZBA, and uses a zero Hall resistance and a T-scale match with T* as supportive signs.

**What standard practice requires.** For a claim of a Bose insulator, tests that separate bosonic from fermionic carriers (charge-2e-sensitive probes) and tests of electron-interaction and Anderson-localisation corrections [C-001, C-002]; a control of the normal state.

**Assessment.** Gap. The cited theory [67] is for normal granular metals (C-002), the nearest comparable study attributes its ln T to Anderson localisation [C-001], the Hall datum is not diagnostic (Hall density not shown), and Rc equals the normal-state plateau resistance. These alternatives are not tested.

**Claims affected.** B-04, B-06, B-07, B-14, E-06.

**What would close it.** The tests in B-14: shot noise or a flux-periodicity measurement, Hall density versus nu, in-plane-field dependence of the ln T.

## Topic 5: Nonlinear transport and the "dynamic" regime

**What the paper does.** dV/dI versus Idc at many fields and temperatures; the zero-bias peak is read as a ZBA (C-02); the large-bias plateau at 0.62 RQ for both branches is read as a shared dynamic critical regime (C-09).

**What standard practice requires.** Exclusion of heating and of simple breakdown to the normal state (P-25); comparison with R(T).

**Assessment.** Gap: the large-bias value equals the normal-state resistance and the zero-bias anomaly has the form expected from heating of a ln T insulator; neither alternative is excluded. The raw dV/dI curves themselves (Figs. 3a-d) are well resolved and symmetric, which is a sound part.

**Claims affected.** C-02, C-03, C-08, C-09, E-03.

**What would close it.** Electron thermometry, current-polarity and sweep-rate dependence, and the effective-temperature test.

## Topic 6: Evidence for pairing above Tc (the T* scale)

**What the paper does.** Infers pairing at T* from a shallow resistance feature (about 6 K), by analogy with cuprates and FeSe (A-06).

**What standard practice requires.** An independent probe of local pairing above Tc: Nernst effect and diamagnetism [C-009], tunnelling gap, or fluctuation conductivity analysis.

**Assessment.** Gap: no such probe; the resistance feature lies in the temperature range of the resistance peak that the paper itself attributes to a density wave or symmetry breaking.

**Claims affected.** A-04, A-06, A-07, E-03.

**What would close it.** Nernst or magnetisation measurement between Tc and 8 K at nu = 2.5.

## Topic 7: Microscopic model and simulation

**What the paper does.** A Bose-Hubbard model with Andreev dissipation, conductance G_coh + G_inc, simulated in Fig. 4c; model parameters and fits in SM.

**What standard practice requires.** Tabulated parameters, uncertainty, and a prediction beyond the fitted data; use of theory in its domain of validity (C-007, C-002).

**Assessment.** Gap in the supplied material (all parameters in the SM) and of validity: the cited theories concern a superconductor-to-metal transition [C-007] and a normal granular metal [C-002]. The qualitative match of Fig. 4c is real (D-04).

**Claims affected.** D-02, D-03, D-04, D-05, D-06.

**What would close it.** The SM model section with parameters, and a test prediction.

## Topic 8: Consistency of reported numbers

**What the paper does.** Quotes Bc = 0.345 T, Rc = 3980 Ohm, 0.62 RQ, 6.8 kOhm, Ic about 85 nA, Tc about 1.2 K, T_BKT = 1.05 K, "~1 K", T* about 6 K, zνB = 2.3.

**What standard practice requires.** The same value in text and figures.

**Assessment.** Mostly sound: 3980/6453 = 0.617 and 6.8/6.453 = 1.05 are correctly rounded; T* matches in Figs. 1b, 3e and text. Gaps: Bc 0.345 T against the arrows near 0.37-0.38 T (Fig. 2b); Ic about 85 nA against peaks near 58 nA (Figs. 3a, 3d); Fig. 2c's abscissa unit T/K^2.3 where T/K^(1/2.3) is meant. The abstract's "universal" Rc and the text's "need not be exactly universal" disagree.

**Claims affected.** B-01, B-03, C-01.

**What would close it.** Correct values and labels.

## Topic 9: Data and code availability

**What the paper does.** "The data that support the findings of this study are openly available." No repository, DOI or URL; the SM has a placeholder URL. No code statement.

**What standard practice requires.** A repository or archive with an identifier [P-1, P-2].

**Assessment.** Gap.

**Claims affected.** E-05.

**What would close it.** A repository link and the analysis scripts for the scaling and the simulation.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available with a place | departs | E-05; Topic 9 |
| P-2 | Code or enough detail to redo analyses | departs | E-05, D-03; Topics 7, 9 |
| P-3 | Uncertainties on headline quantities | departs | B-03, B-09, C-03; Topic 3 |
| P-4 | Uncertainties carried through | departs | B-09; Topic 3 |
| P-5 | Calibration and thermometry described | not enough detail to tell | C-02, C-03; Topic 1 |
| P-6 | Control where effect is absent | departs | B-03, B-13, C-06; Topic 2 |
| P-7 | Protection against expectation | not enough detail to tell | B-01, B-09; Topic 3 |
| P-8 | Alternatives tested by measurement | departs | B-06, B-14, C-02, E-03; Topics 4, 5 |
| P-9 | Processing steps described | not enough detail to tell | B-04, B-09; Topic 3 |
| P-10 | Unprocessed data shown | complies | Figs. 2a, 2b, 3a-d show raw curves; Topic 3 |
| P-11 | Robustness to processing choices | departs | B-09; Topic 3 |
| P-12 | Evidence proportional for tier-3 claims | departs | A-06, C-09, E-03 |
| P-13 | Independent lines of evidence | departs | A-06, B-14, E-03 |
| P-14 | Conclusions match results | departs | E-03, E-06 |
| P-15 | Values beyond established limits | complies | no value beyond a limit; proximity to RQ is in A-13, C-03 |
| P-16 | Same quantity, same value | departs | B-01, C-01; Topic 8 |
| P-17 | Derived numbers recomputable | complies | B-02 (0.617), A-12 and C-03 (1.05); `07_verification.md` |
| P-18 | Figures show what text says | departs | B-09 (axis unit), C-01; Topic 8 |
| P-19 | Separate panels show separate data | complies | D-04 (Fig. 4b is Fig. 3a replotted and labelled as offset); Fig. 3e is extracted from 3c, 3d and stated |
| P-20 | Number of independent samples | departs | B-03, B-13; Topic 2 |
| P-21 | Effect sizes with uncertainties | departs | B-09; Topic 3 |
| P-22 | Analysis choices disclosed | not enough detail to tell | B-01, B-09; Topic 3 |
| P-23 | Scatter fits the measurement | not enough detail to tell | B-05, C-03, D-04 |
| P-24 | Crossing and scaling establish a bosonic SIT | departs | B-03, B-10, B-14; Topic 3 |
| P-25 | Heating and rf excluded in dc-bias data | departs | C-02, C-03, C-09; Topics 1, 5 |
| P-26 | Mechanisms other than WL for ln T tested | departs | B-06, B-07; Topic 4 |
| P-27 | Evidence for pre-formed pairs besides resistance | departs | A-06, A-07; Topic 6 |
| P-28 | Zero Hall diagnostic of bosons | departs | B-04; Topic 4 |

## Effect on verdicts

No verdict changed.
