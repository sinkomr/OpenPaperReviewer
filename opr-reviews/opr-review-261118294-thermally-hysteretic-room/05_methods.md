# Phase 5: Methods deep-dive

## Topic 1: Second-harmonic transport and exclusion of artifacts

**What the paper does.** AC current up to 5 mA from a Keithley 6221; first- and second-harmonic voltages on two NF LI5650 lock-ins (SI Note 3); quadratic I dependence (Fig. 2); frequency dependence at 13.7-1377.7 Hz (Fig. S1); contacts checked at 60-140 K (Fig. S3). The frequency used for the main figures, the lock-in phase convention, X and Y components, time constants and the grounding are not stated.

**What standard practice requires.** CL-TOPOLOGICAL-SEMIMETALS item 6 and T-LOW-NOISE-ELECTRONICS item 7 (cards selected in Phase 1): quadratic and frequency-independent signal, the symmetry-allowed current-direction dependence, and a separate exclusion of heating and source/amplifier distortion; T-TRANSPORT item 6: excitation and heating dependence shown.

**Assessment.** Gap. Quadratic scaling is well shown, and the near frequency independence of V_abb argues against capacitive pickup. But frequency independence is not a test for Joule-heating thermoelectric 2ω signals, and SI Note 4 itself attributes the frequency dependence of V_aaa to "a significant 2ω thermoelectric voltage along the primary current path". Each ~150 Ω contact dissipates ~4 mW at 5 mA. No control sample, lead swap, phase information or temperature-rise estimate is given.

**Claims affected.** B-04, B-05, C-04, C-05, E-06, E-09; χaaa and the 4.9 ratio (C-06, C-07).

**What would close it.** X and Y components at each frequency; the same measurement on a centrosymmetric crystal of similar resistance and contacts; swapping current leads; an estimate of the 2ω temperature oscillation.

## Topic 2: Symmetry analysis against measured components

**What the paper does.** Derives the C2v tensor (SI Note 1) and tests it with two devices, I ∥ b (sample 1) and I ∥ a (sample 2), at 100 K and 300 K (Fig. 2) and over a thermal cycle (Fig. 3).

**What standard practice requires.** Angle-resolved measurement of the transverse and longitudinal second-harmonic response on one sample (CL-TOPOLOGICAL-SEMIMETALS item 6; [C-004] compares currents along a and b in TaIrTe4).

**Assessment.** Sound derivation; gap in the test. Two directions on two devices of unknown geometry cannot separate χbba from misalignment; the allowed/forbidden ratio is about 4-10 at 300 K but approaches or falls below 1 elsewhere on the cycle (C-03); V_baa at 300 K warming has three inconsistent values in Figs. 2(b), 3(b) and 3(d).

**Claims affected.** B-02, B-03, C-03, E-01.

**What would close it.** Angle-resolved V2ω on a disc or star-contact sample; correction of the V_baa panels.

## Topic 3: Conversion to χ and responsivity

**What the paper does.** Eqs. (S12)-(S13) with ρa ≈ ρb assumed; responsivity |E_⊥|/(E_∥)^2 from voltages divided by electrode spacings (SI Note 2).

**What standard practice requires.** T-TRANSPORT item 2: stated dimensions, how they were measured, and the geometric assumptions; C-UNCERTAINTY items 1-2: propagated uncertainties.

**Assessment.** Gap. No dimensions, no ρaa, no uncertainties; χ scales as ρ^-3, so a modest anisotropy changes χ substantially. The internal consistency is good: the V ratio (4.7), the ρ ratio (≈ 3.35 at 340 K, Fig. 1(d)) and the χ ratio (≈ 0.11, Fig. 4(a)) agree with V ∝ ρ^3 χ, and Table S1 values agree with Fig. S6.

**Claims affected.** A-05, C-07, E-03, E-05, E-06.

**What would close it.** Device dimensions, ρaa(T) on both branches, propagated uncertainties.

## Topic 4: Scaling analysis

**What the paper does.** Linear fit of E_abb/E_b^2 against σ_bb^2 over branch-specific windows (Fig. S6), with σ varied by temperature; ξ assigned to skew scattering and η to intrinsic plus side-jump.

**What standard practice requires.** T-MODEL-FITTING items 1, 2, 4, 7 and CL-TOPOLOGICAL-SEMIMETALS item 5; the theory [C-002] varies σ through static disorder, and for temperature-varied σ gives a form with an extra σ-linear term and a constant containing skew scattering.

**Assessment.** Gap. The warming fit rests on one high-leverage point; uncertainties are unexplained; the model is used outside the assumptions of [C-002]; and the paper's own η and ξ make the η term the larger one over most of the "high-temperature" range (D-03), contrary to the stated conclusion.

**Claims affected.** D-01, D-03, D-05, D-06.

**What would close it.** Disorder-varied samples at fixed temperature, or the full [C-002] form with residuals and window tests; a table of the fractional contributions.

## Topic 5: Thermal history and hysteresis protocol

**What the paper does.** A 3-400-3 K cycle (Fig. 3, Fig. S4); warming-only series in Fig. 2.

**What standard practice requires.** T-SAMPLE-ENVIRONMENT items 2-3: full history for each data set, sweep rate, dwell times, both directions, dependence on rate.

**Assessment.** Partly sound. Both sweep directions are shown for all components and the loops are reproduced at four frequencies (Fig. S1), which makes the hysteresis itself robust. Sweep rates, dwell times, and whether Fig. 2 and Fig. 3 share a cycle are not stated; with the V_baa discrepancy, it is unclear whether different panels come from different cycles.

**Claims affected.** C-01, C-02, C-06, B-02.

**What would close it.** A protocol statement per figure and a second cycle at a different sweep rate.

## Topic 6: Samples and replication

**What the paper does.** Self-flux growth with stated profile; two devices "cut from the same one single crystal"; (00l) XRD and optical image; axes by goniometer XRD (SI Note 3).

**What standard practice requires.** T-REPRODUCIBILITY-ACROSS-SAMPLES items 1-2 and T-CRYSTAL-GROWTH items 5, 7, 8: number of samples measured, independent growths, composition, single-grain check.

**Assessment.** Growth reporting is sound. Replication is a gap: every NLHE result rests on one device per current direction from one crystal, with no statement of how many devices were made or measured; no composition or Te-flux residue check.

**Claims affected.** B-05, C-02, C-06, E-03 (all as single-device results).

**What would close it.** At least one more crystal from an independent growth measured in both configurations; EDX or WDS composition.

## Topic 7: Data availability

**What the paper does.** No data or code statement; no raw data; processed curves only.

**What standard practice requires.** C-AVAILABILITY items 1-2.

**Assessment.** Gap.

**Claims affected.** none directly; it limits every recomputation in this review to values read from figures.

**What would close it.** A repository with V2ω(I, T, f) for both devices, ρ(T), dimensions and the Table S1 extraction details.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable, dimensions given | departs | A-05, E-03; Topic 3 |
| P-3 | Uncertainties on headline quantities | departs | C-06, D-02, E-03; Topic 3 |
| P-4 | Uncertainty propagation into χ | departs | A-05, C-07; Topic 3 |
| P-5 | Control where effect absent | departs | B-02, B-04; Topic 1 |
| P-6 | Ordinary alternatives excluded | departs | B-04, C-04, C-05; Topic 1 |
| P-7 | Independent lines of evidence | departs | C-04, E-01 |
| P-8 | Conclusions matched to results | departs | E-06, E-08, E-09 |
| P-9 | Comparison with literature values | departs | E-05, E-06, E-08 |
| P-10 | Processing steps described | not enough detail to tell | A-05, D-01; Topics 3-4 |
| P-11 | Robustness to fit window | departs | D-01; Topic 4 |
| P-12 | Same value everywhere | departs | B-02 (V_baa), C-01 |
| P-13 | Derived numbers recomputable | complies | C-04, C-06, D-02, D-03, E-03 |
| P-14 | Figures show what text says | departs | C-03 |
| P-15 | Number of independent samples | departs | B-05; Topic 6 |
| P-16 | Scatter versus uncertainties | not enough detail to tell | no error bars anywhere; Topic 3 |
| P-17 | Ohmic contacts, configuration | departs | A-06, B-08 (shown only 60-140 K) |
| P-18 | Conversion to resistivity and χ | departs | A-05; Topic 3 |
| P-19 | Excitation frequency and heating | departs | B-04, C-06; Topic 1 |
| P-20 | Pickup check and lock-in phase | departs | B-04; Topic 1 |
| P-21 | Lock-in settings and sweep rate | not enough detail to tell | C-02; Topic 5 |
| P-22 | Thermal history per data set | not enough detail to tell | B-02, C-02; Topic 5 |
| P-23 | Sweep-rate dependence of hysteresis | not enough detail to tell | C-02; Topic 5 |
| P-24 | Scaling model justified | departs | D-01; Topic 4 |
| P-25 | Residuals and fit uncertainties | departs | D-02, D-06; Topic 4 |
| P-26 | NLHE symmetry and frequency tests | departs | B-01, B-02, B-04; Topics 1-2 |
| P-27 | Scaling assumptions met | departs | D-01, D-03, D-05; Topic 4 |
| P-28 | Growth reported, composition measured | departs | A-01; Topic 6 (growth reported, composition not) |
| P-29 | Single grain, specimen identity | not enough detail to tell | A-01, B-03; Topic 6 |
| P-30 | XRD supports orientation | complies | A-01 |

## Effect on verdicts

No verdict changed.
