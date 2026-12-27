# Phase 5: Methods deep-dive

## Topic 1: Lock-in thermography Ettingshausen measurement

**What the paper does.** Bars of a = 0–0.6 are fixed on a sapphire plate in high vacuum, ±0.33 T in-plane, 1 A square-wave current at 1–10 Hz, first-harmonic amplitude and phase from an infrared camera, odd-in-H separation (Eqs. 3–6, p. 9), and a 1-D heat-diffusion fit extrapolated to 0 Hz (Fig. 3e). Black-ink emissivity and the CaF2 window are calibrated against a reference thermometer (p. 8).

**What standard practice requires.** The conversion of the Ettingshausen signal to a Nernst coefficient with κ_xx and the thermal boundary condition stated, and a run on a sample of known S_xy (P-24; the LIT papers refs. 13, 38, 39 are records only here).

**Assessment.** Sound for the relative temperature dependence: the odd-in-H and lock-in treatment removes Joule and Peltier terms, and the phase is a built-in consistency check (0°/180° for opposite current directions, Fig. 3f). Gap for the absolute S_xy: the conversion formula, the error origin, the temperature-by-temperature extrapolation and a reference-sample run are not given.

**Claims affected.** B-01, B-03, C-02, C-04.

**What would close it.** The formula and its assumptions, the error budget, the same measurement on a known sample.

## Topic 2: Magnetic characterisation and T_C

**What the paper does.** SQUID-VSM with oven, Arrott plots on a = 0 (Extended Data Fig. 2b) and M_s(T) for all four (Extended Data Fig. 2c); T_C = 480, 450, 385, 295 K (p. 3).

**What standard practice requires.** An uncertainty for T_C, the transition width, and composition measurements. For MnSb the stoichiometry matters: T_C = 577 − 900δ K [C-003] and 587 K for nominal δ = 0.

**Assessment.** Gap. The Arrott plots are curved at low H/M and no T_C uncertainty is given; the nominally pure sample has T_C about 100 K below the stoichiometric value and no composition measurement (beyond EDX maps without quantification) is reported. M(H) is shown only for a = 0 above 440 K and not above 485 K, so the in-field magnetisation in the paramagnetic range is unknown.

**Claims affected.** A-02, A-03, C-02, E-03.

**What would close it.** EDX or ICP composition, M(H) at 0.33 T up to 1.2 T_C on the bars used, an estimate of the T_C distribution.

## Topic 3: Comparing in-field S_xy with zero-field ρ_AHE and M_s

**What the paper does.** S_xy is measured at 0.33 T in-plane (LIT); M_s is the zero-field Arrott intercept; ρ_AHE is the intercept of a 2–3 T linear fit of out-of-plane Hall data (Methods p. 9); α_xx enters S_II = −ρ_AHE α_xx (Eq. 2) by a route not stated.

**What standard practice requires.** The coefficients that Eq. (2) combines are taken at the same field, geometry and magnetic state; Pu et al. use zero-field coefficients throughout [C-002].

**Assessment.** Gap. The mismatch matters just where the claim lives, at and above T_C. With μ0M ≈ 0.12 T at 480 K and 0.33 T (Extended Data Fig. 2a) the field-induced ANE is of the order of 40% of the measured S_xy at T_C (C-02), and the S_I maximum can disappear for an in-field ρ_xy of about 0.5×10⁻⁸ Ω m (C-04).

**Claims affected.** C-02, C-03, C-04, C-05, E-03.

**What would close it.** Hall and magnetisation at the LIT field and orientation on the LIT bars; S_xy at several fields.

## Topic 4: Decomposition into S_I and S_II and propagation of uncertainty

**What the paper does.** S_II = −ρ_AHE α_xx from ρ_AHE (Extended Data Fig. 4c), S_xx, ρ_xx (Extended Data Fig. 3); S_I = S_xy − S_II; α_xy = S_I/ρ_xx.

**What standard practice requires.** Error bars on every plotted quantity and their propagation.

**Assessment.** Partly sound: I recomputed S_II = ρ_AHE S_xx/ρ_xx (3 × 2.0×10⁻⁸ = 0.6×10⁻⁷ V/K at 407 K, plotted 0.55) and α_xy = S_I/ρ_xx (1.1×10⁻² A K⁻¹ m⁻¹ at 480 K, plotted 1.11), so the arithmetic is consistent. Gap: S_II, ρ_AHE, ρ_xx and S_xx carry no error bars; the origin of the S_xy and α_xy error bars is not stated.

**Claims affected.** C-04, C-05.

**What would close it.** Propagated uncertainties with the method stated.

## Topic 5: Statistics, replication and sample selection

**What the paper does.** One bar per composition; no repeated runs or second batches; Fig. 4 shows two of four compositions.

**What standard practice requires.** Replicates on independent samples, or at least repeated runs, for a result resting on points 2–3σ from zero; all measured compositions shown (P-20, P-22).

**Assessment.** Gap. The headline tail is 2–3σ at two to three points for one sample and a single 2σ point for the second. a = 0.4 and 0.6 are dropped from Fig. 4 (their signals are small, p. 4), so the "series" is two samples.

**Claims affected.** C-02, C-03, C-04.

**What would close it.** Replicates and the a = 0.4 analysis with error bars.

## Topic 6: The fluctuation model

**What the paper does.** Gaussian action (Eq. 7), Kubo formula (Eq. 8), a phenomenological vertex (Eq. 9) and complex damping, giving Eq. (10) with F(Q) (Eq. 11); Q = 0.5 and an amplitude set "to qualitatively discuss" (p. 11).

**What standard practice requires.** A stated parameter count against data points, the derivation, and independent determination of at least some parameters (P-29).

**Assessment.** Gap. I reproduced the drawn curve from Eq. (11) (e.g. −0.48 ×10⁻² at T/T_C = 1.035), so the figure follows the equations. The model has an adjusted amplitude and cutoff, assumes Γ2, does not reproduce the ferromagnetic side (factor 3–18) or the a = 0.2 data (about 2.7σ at 1.035), and does not show the derivation of Eq. (10) from Eq. (8).

**Claims affected.** E-01, E-02, E-03.

**What would close it.** The derivation, independent parameter values, a fit statistic.

## Topic 7: Availability of data and of analysis detail

**What the paper does.** Data "available from the corresponding authors upon reasonable request"; no code; no supplementary file beyond the Extended Data figures (p. 11).

**What standard practice requires.** Deposited data for the headline figures or at least the numerical values behind Fig. 4.

**Assessment.** Gap (data on request only).

**Claims affected.** none directly.

**What would close it.** Deposited tables for Figs. 3g, 4 and Extended Data Figs. 2–4.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | B-01; Topics 1, 4 |
| P-3 | Uncertainty stated, origin given | departs | C-02, C-04; Topic 4 |
| P-4 | Uncertainty propagated | departs | C-04; Topic 4 |
| P-5 | Thermography calibration | complies | Topic 1 (emissivity and window calibrated; how it enters S_xy not stated) |
| P-6 | Control where effect absent | departs | B-04, C-02 (a = 0.6 is not an exact null) |
| P-7 | Protection against expectation | not enough detail to tell | E-01 (parameters set by hand) |
| P-8 | Alternatives tested by measurement | departs | C-02, D-02, D-04, E-03 |
| P-9 | Processing steps described | departs | B-01; Topic 1 |
| P-10 | Raw data shown | departs | B-01 (images at three temperatures only) |
| P-11 | Robustness to processing | not enough detail to tell | C-04 (sensitivity computed) |
| P-12 | Tier-3 evidence strength | departs | C-05, E-03 |
| P-13 | Independent lines of evidence | departs | C-02, E-03 |
| P-14 | Conclusions match results | departs | C-03, E-03, E-04 |
| P-15 | Values beyond limits | departs | A-02 (T_C below stoichiometric MnSb) |
| P-16 | Same samples and numbers everywhere | departs | C-02 (Abstract "series" vs two samples); A-04 |
| P-17 | Numbers recomputable | complies | C-04 (α_xy), E-01 (F(Q)), Topic 4 |
| P-18 | Figures show what text says | departs | C-03; C-04 (caption "both … peak") |
| P-19 | Separate panels show different data | complies | Fig. 4 and Fig. 3g are consistent; checked in B-03, C-04 |
| P-20 | Number of samples | departs | Topic 5 |
| P-21 | Effect sizes with uncertainties | departs | C-04 |
| P-22 | Analysis choices disclosed | departs | E-01; Topic 5 |
| P-23 | Scatter fits measurement | not enough detail to tell | C-04 (a = 0 low-T points scatter beyond stated bars: −0.45 vs −0.55 vs −0.72 at 0.88–0.955) |
| P-24 | LIT conversion documented | departs | B-01; Topic 1 |
| P-25 | Same field and state | departs | C-02; Topic 3 |
| P-26 | Mott test with the right quantity | departs | C-05 |
| P-27 | T_C vs stoichiometry | departs | A-02, C-02; Topic 2 |
| P-28 | Drag exclusion tested | departs | D-02 |
| P-29 | Model parameters vs data | departs | E-01; Topic 6 |

## Effect on verdicts

No verdict changed.
