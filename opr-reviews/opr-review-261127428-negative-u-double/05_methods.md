# Phase 5: Methods deep-dive

## Topic 1: Devices, sample size and replication

**What the paper does.** Room-temperature gating in two single-gate devices (Fig. 1e, Fig. S1); all low-temperature DQD data from one dual-gate device (Fig. 2a), at one back-gate setting for the main analysis (VBG = −7 V) with a back-gate series in Fig. S2. Membrane growth and transfer follow Refs. 4, 57.

**What standard practice requires.** The number of devices fabricated and measured, and whether the reported one is typical (T-REPRODUCIBILITY-ACROSS-SAMPLES 1; P-17, P-33).

**Assessment.** Gap. The yield of DQD formation and the number of dual-gate devices are not stated. For disorder-formed dots this matters for any platform claim (F-03), though not for the device-level observations (B-06).

**Claims affected.** F-03, B-03.

**What would close it.** State how many dual-gate devices and cooldowns were measured, and show at least one more device or cooldown.

## Topic 2: Gate-to-energy conversion (lever arms)

**What the paper does.** Lever arms from the four edges of Coulomb diamonds (s.d. of four values; S5), and separately from fitting the zero-field transition branches (S5). Every energy in the paper (BP-derived g, |U|, t, Δ values, Table I widths) depends on them.

**What standard practice requires.** A single calibrated set of lever arms with uncertainties propagated into all derived energies (C-UNCERTAINTY 2, 3; P-22, P-23).

**Assessment.** Gap. The two methods differ by ~20-25% for α12 (9.6 vs 7.5) and α22 (15 vs 12 ×10⁻⁴ eV/V), and by a factor ~2.7 for α21 (0.8 vs 0.3), yet are called "consistent". These differences are not propagated: t is quoted to ±1 µeV from single fits. The bias-spectroscopy method itself is sound and the per-gate-voltage plots in Fig. S5b,c are a useful disclosure.

**Claims affected.** C-05, D-01, D-02, E-04.

**What would close it.** One lever-arm set used throughout, with a systematic term for the method difference carried into |U| and t.

## Topic 3: Extraction and averaging of BP and g

**What the paper does.** Peak splitting from single/double/triple Lorentzian fits at each field; linear fit "over the high field range where the dependence is linear" (range unspecified) vs B = sqrt(B∥² + B⊥²) with a single g; BP = intercept; error-weighted averages over all estimates with 68% intervals (S5, Methods).

**What standard practice requires.** Fixed, stated fit ranges; a check that scatter matches errors; a scatter-based uncertainty when it does not; separate treatment of distinct populations (T-MODEL-FITTING 1, 7; C-STATISTICS 4; P-16, P-20, P-29, P-31).

**Assessment.** Gap. Fig. S5b,c show BP estimates from about −0.9 to +2.05 T, with many points several error bars from the mean, ten or so negative values, and the QD2 resonance at 1.1-2.05 T. An error-weighted average of such data yields a small formal uncertainty (±0.1 T) that does not represent the spread, and treats the two dots as one population. Combining B∥ and B⊥ with a single isotropic g is an untested assumption, minor at B∥ ≥ 1 T where B ≈ B∥. Showing the per-gate-voltage estimates at all is good practice and is what makes the problem visible.

**Claims affected.** C-04, C-05, E-04, D-07.

**What would close it.** Per-dot BP and g with reduced χ² or bootstrap uncertainties, stated fit ranges, and a discussion of the negative and outlying estimates.

## Topic 4: Linewidth and resolution of interdot parameters

**What the paper does.** Lorentzian widths at and away from the (0,2)-(1,1) degeneracy (Table I, S7) and a second-order expansion for overlapping peaks; concludes no meaningful upper bound on Δ02−11 is possible.

**What standard practice requires.** Report unresolved splittings as bounds set by the resolution, and state the resolution relative to the quantities claimed (T-MODEL-FITTING 8; P-18, P-32).

**Assessment.** Gap in the conclusions drawn, not in the analysis: S7 is candid that no bound follows, but the main text and conclusion still call W and tSO "negligible" and Table II lists W = 0. The linewidths (HWHM 68-167 µeV) are 2-5 times |U| and comparable to t, so the experiment cannot resolve W at the scale relevant to the pair-vs-(1,1) energetics. The origin of the broadening (lifetime, charge noise, the discrete jumps noted in S5) is not identified; the model's narrow lines (kBT ≈ 3.4 µeV at 40 mK, Γ = 1.5 × 10⁻³ t) show it is not thermal.

**Claims affected.** D-03, D-04, D-05, D-07, E-03, F-05.

**What would close it.** A quantitative bound on |W| and tSO, or rewording to "not resolved at the ~100 µeV linewidth".

## Topic 5: Transport simulation

**What the paper does.** QmeQ Pauli master equation for a two-orbital Anderson model with Zeeman, U, W, t and tSO terms (S9, Table III), compared visually with the measured stability diagrams (Fig. 3b,e,h), and a U > 0 comparison at B = 0 (S10).

**What standard practice requires.** Stated dot-lead couplings, validity regime, and a quantitative comparison (ad hoc P-25; benchmark C-006).

**Assessment.** Partly sound. The Pauli approach is appropriate for Γ ≪ kBT, t, as used. Gaps: the lead-coupling configuration is not stated (B-05); comparison is visual, with arbitrary conductance units and lines much narrower than measured; parameters were extracted from the same data; the model's own zero-field gap (≈ 144 µeV with t = 80 µeV) differs from the measured 109 µeV. A U > 0 control at finite field, where the two cases differ, is not shown.

**Claims affected.** E-01, B-05, F-05.

**What would close it.** Overlays with residuals; a fit with W free; the finite-field U > 0 simulation.

## Topic 6: Measurement configuration

**What the paper does.** Two-terminal differential conductance with standard lock-in techniques at Tbase = 20 mK, B⊥ = 200 mT always applied (Methods).

**What standard practice requires.** Excitation amplitude and frequency, series/contact resistance handling, and electron temperature (T-QUANTUM-TRANSPORT 6; T-CRYOGENICS-THERMOMETRY 3; P-24, P-34).

**Assessment.** Gap (disclosure). None of these is stated. The broad lines make the excitation amplitude relevant to the resolution argument of Topic 4. Two-terminal G includes contact resistance; this affects amplitudes, not line positions, so the energy-scale claims are not much affected.

**Claims affected.** D-03, D-04 (resolution); none otherwise.

**What would close it.** State excitation, filtering, and an electron-temperature estimate (e.g., from the narrowest Coulomb peak).

## Topic 7: Data and code availability

**What the paper does.** "All data needed to evaluate the conclusions … are present in the paper and/or the Supplementary Materials." QmeQ is open source; the fitting and simulation scripts are not provided.

**What standard practice requires.** Data in a repository with an identifier; code or enough detail to reimplement (C-AVAILABILITY; P-1, P-2).

**Assessment.** Gap. Figures only; the per-resonance fits behind S5 cannot be re-examined. The simulation is described in enough detail (Table III) to reimplement, which is sound.

**Claims affected.** C-04, C-05 (re-analysis not possible).

**What would close it.** Deposit the raw conductance maps and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data in a repository | departs | Topic 7 |
| P-2 | Code or reimplementable detail | not enough detail to tell | Topic 7 (fits not reimplementable; simulation is) |
| P-3 | One value per quantity | departs | B-07; Topic 2 (lever arms); E-06; S4 missing unit |
| P-4 | Derived numbers recompute | complies | C-05, D-01, D-06, E-02, E-04 (arithmetic holds); E-06 departs |
| P-5 | Figures show what text says | departs | B-07 (lever arms vs text); C-04 (Fig. S5 vs text) |
| P-6 | Separate panels show different data | complies | Figs. 2d/2e, 3a/3d, S2 panels differ in fine detail |
| P-7 | Control comparison | not enough detail to tell | E-01; Topic 5 (U > 0 only at B = 0) |
| P-8 | Protection against expectation | not enough detail to tell | Topic 3 (fit ranges unstated) |
| P-9 | Alternatives tested | departs | B-03, C-03, D-03, D-04 |
| P-10 | Evidence for tier-3 claims | departs | F-01; F-02 (search-limited) |
| P-11 | Independent lines of evidence | complies | B-06, C-03 (field, bias, stability diagrams) |
| P-12 | Conclusions match results | departs | D-07, F-03, F-05, E-03 |
| P-13 | Values beyond limits | complies | g ≈ 1.5, lever arms within known LAO/STO ranges |
| P-14 | Processing steps described | complies | S5, S7 |
| P-15 | Unprocessed data shown | complies | Figs. 2-3 are raw conductance maps |
| P-16 | Robust to processing choices | departs | C-04; Topic 3 |
| P-17 | Number of devices stated | departs | Topic 1 |
| P-18 | Effect sizes with uncertainties | departs | D-03, D-04 (no bound on W, tSO) |
| P-19 | Analysis choices disclosed | complies | S5 discloses the three t estimates and the choice of 80 ± 10 µeV |
| P-20 | Scatter fits uncertainties | departs | C-04, D-02 |
| P-21 | Uncertainty on headline quantities | complies | Eadd, BP, g, |U|, t all quoted with uncertainties |
| P-22 | Uncertainties propagated | departs | C-05, D-02; Topic 2 |
| P-23 | Calibration described | departs | Topic 2 |
| P-24 | Coulomb blockade, coupling configuration | departs | B-01 complies; B-05 departs |
| P-25 | Simulation configuration and quantitative agreement | departs | E-01; Topic 5 |
| P-26 | Hubbard D at stated U/t | complies | E-02 |
| P-27 | Gating regime, leakage | not enough detail to tell | A-03, A-06 (leakage not reported) |
| P-28 | Hysteresis, sweep conditions | not enough detail to tell | A-03 |
| P-29 | Fit model and components | not enough detail to tell | C-04 (component number chosen per trace) |
| P-30 | Fixed parameters disclosed | complies | D-01 (W = tSO = 0 stated) |
| P-31 | Fitted uncertainties | departs | C-04, D-02 |
| P-32 | Resolution vs features | departs | D-03, D-04; Topic 4 |
| P-33 | Best vs typical device | not enough detail to tell | Topic 1 |
| P-34 | Electron temperature, Tc reference | departs | C-07; Topic 6 |
| P-35 | STEM extent and FIB | not enough detail to tell | A-02 |

## Effect on verdicts

No verdict changed.
