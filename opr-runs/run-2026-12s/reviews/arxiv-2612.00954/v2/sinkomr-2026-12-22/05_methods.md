# Phase 5: Methods deep-dive

## Topic 1: Second-harmonic measurement and drive
**What the paper does.** Sinusoidal voltage source at 17.77 Hz, SR830 detection of ω and 2ω, gate set by a Keithley 2400 (S2.A).
**What standard practice requires.** Known current for every trace and a stated ground scheme; gate-mediated nonlinearities tested [C-001] [C-007].
**Assessment.** Gap. The lock-in Y-channel assignment, frequency sweep and reversal tests are sound. Current, series resistance, ground position and gate ac path are not given, and self-gating is not tested.
**Claims affected.** B-05, D-04, E-04.
**What would close it.** Balanced drive, moved ground, ungated or different-dielectric device, current recorded with each trace.

## Topic 2: Controls against artefacts
**What the paper does.** Contact I-V (S7), contact pairs (S6), thermal estimate (S4.C), frequency (S9).
**What standard practice requires.** A control where the effect should vanish for each ordinary cause [C-001].
**Assessment.** Sound for gross contact rectification and capacitive pickup proportional to frequency; gap for gating and for heating at µA currents.
**Claims affected.** B-07, B-08, D-04.
**What would close it.** Topic 1 tests; quadratic fit of I-V.

## Topic 3: Scaling analysis
**What the paper does.** Varies T from 1.7 to 6.4 K at six fields, plots E2ω/Ex² against σxx² (Fig. 3).
**What standard practice requires.** A conductivity obtained by tensor inversion, and the full scaling law with fitted terms, in the regime it was derived for [C-002].
**Assessment.** Gap. The raw linearity in Ex² is well shown. The variable is not σxx at finite B, intercepts are ignored, and temperature also damps the SdH amplitude.
**Claims affected.** D-02, D-03, D-04, D-05.
**What would close it.** Tensor conductivity, three-parameter fit with uncertainties, or a scaling variable tuned at zero field.

## Topic 4: Linear characterization
**What the paper does.** Hall and SdH density, mobility, µ(p), Dingle ratio (S2).
**What standard practice requires.** Fits shown with uncertainty; exponent compared with theory [C-008].
**Assessment.** Density and mobility are consistent. The quoted α does not match Fig. S4; no Dingle plot; no uncertainties.
**Claims affected.** A-02, A-03.
**What would close it.** Data tables and fits.

## Topic 5: Data consistency and availability
**What the paper does.** Figures at fixed B, field sweeps, temperature series; no data or code statement.
**What standard practice requires.** One normalization per quantity and data for every sample discussed.
**Assessment.** Gap. Fig. 1e,f agrees with Fig. 3a,b but not with Fig. 1c,d in scale; [110] linear data are absent; model parameters are incomplete.
**Claims affected.** B-05, E-03, G-01.
**What would close it.** Deposit of traces, currents, [110] linear data and model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Code and analysis detail | departs | E-03; Topic 5 |
| P-3 | Stated uncertainties | departs | A-01, A-03; Topic 4 |
| P-4 | Propagation and calibration | departs | Topic 4 |
| P-5 | Null measurements | not enough detail to tell | B-07, B-09; Topic 2 |
| P-6 | Alternatives measured | departs | D-04; Topic 2 |
| P-7 | Processing and raw data | not enough detail to tell | B-03, F-03 |
| P-8 | Strength for tier-3 claims | departs | B-06, C-03, D-04 |
| P-9 | Conclusions match results | departs | D-04, G-01, G-02 |
| P-10 | Established limits | departs | D-02 |
| P-11 | Same values everywhere | departs | B-05, F-03 |
| P-12 | Derived numbers | departs | A-02 (others recompute) |
| P-13 | Figures match text | departs | C-02, E-03 |
| P-14 | Device numbers stated | departs | G-01 |
| P-15 | Self-gating excluded | departs | D-04; Topic 1 |
| P-16 | Drive current known | departs | B-05 |
| P-17 | Scaling variable and fit | departs | D-02, D-03 |
| P-18 | Mobility exponent | departs | A-02 |
| P-19 | Model specification | departs | E-02, E-03 |

## Effect on verdicts

No verdict changed.
