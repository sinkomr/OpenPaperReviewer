# Phase 5: Methods deep-dive

## Topic 1: Junction writing and barrier geometry

**What the paper does.** A single line at 500 ions/nm, 35 kV, 0.30(5) pA, with focus and astigmatism corrected in each write field and checked by a burned spot (~5 nm) and an edge scan (~0.5 nm), in a 40 nm film (Sec. II-B). Settings of the patterning software are given in full.

**What standard practice requires.** A beam-and-straggle estimate of the barrier width for the actual film thickness, since straggle of a few nm, not the beam alone, sets it [C-001, C-004]; dose stated with the uncertainty of the beam current.

**Assessment.** Sound for reproducibility of the writing recipe, which is described in more detail than usual. Gap: the barrier length (1 nm) used later is not derived, and the ±17% beam-current uncertainty is not carried into the dose.

**Claims affected.** A-03, E-02, F-03.

**What would close it.** A straggle simulation for 40 nm YBCO; the dose uncertainty.

## Topic 2: Definitions and extraction of IC, R, ICR and Iexc

**What the paper does.** IC by a 5 µV criterion; R as the slope of a linear fit over 1–2 mV; Iexc as the intercept of that fit (Secs. I, III-B, III-E). The paper notes that definitions vary between reports.

**What standard practice requires.** Fits of the whole IV to the RCSJ model with noise, giving I0, Rn and Ie with uncertainties, as in [C-002] and the same laboratory's [C-003]; or, for a slope, a window well above ICR at every temperature with the window sensitivity shown.

**Assessment.** Partly sound: the definitions are stated and applied consistently, the IV curves are shown, and the 929 µV value is reproducible from Fig. 4(b). Gap: at 1.6 K the window starts at ~1.1 × ICR, so R could depend on the window; no uncertainties; a single Iexc "at all temperatures" makes Iexc/IC grow from 3% to ~30% across the range, which the abstract's "below 5 percent" does not say. A computed RSJ example (constant R = 4.3 Ω, IC = 186 µA) gives a 1–2 mV slope of 4.9 Ω and an intercept of ~90 µA; the measured intercept of a few µA shows the IV is not RSJ-shaped, so this particular artefact does not apply, but it shows that the window choice can matter at the 10–15% level.

**Claims affected.** C-04, C-02, D-02, E-06.

**What would close it.** RCSJ fits at each temperature, or R and Iexc reported for two or three windows, with uncertainties.

## Topic 3: Transition temperatures from dR/dT

**What the paper does.** Defines each transition temperature as the dR/dT peak with the FWHM as uncertainty (Sec. III-A).

**What standard practice requires.** Apply the stated criterion to the plotted data and say which criterion each number uses (CL-SUPERCONDUCTIVITY 4).

**Assessment.** Gap. The film value (87(2) K) is about 2 K below the dR/dT peak in Fig. 3(a); the junction value (52(1) K) is the zero-resistance point, while the dR/dT peak in Fig. 3(b) is at ~61 K with a ~9 K width. The smoothing used for dR/dT is not stated.

**Claims affected.** B-01, B-06.

**What would close it.** Values read from the plotted curves, or a corrected definition.

## Topic 4: Field environment and separate runs

**What the paper does.** R(T) and IVs inside a mu-metal shield; IC(B) and microwave data unshielded, in separate runs; remanent field acknowledged but not measured (Sec. II-C, III-C).

**What standard practice requires.** Measure or null the remanent field; state the field and thermal history of each run; take the data that are compared in the same cooldown (T-SAMPLE-ENVIRONMENT 1, 2).

**Assessment.** Gap. IC at 35 K differs by 40% between runs, explained by a residual field in the shield that would have to be about three times the Earth's field; at 20 K the unshielded IV (Fig. 6) and the shielded IV (Fig. 4b) agree. Whether a compensating field was applied in Fig. 6 is not stated. The "conservative" conclusion is not established, and the run-to-run reproducibility of IC is an open question.

**Claims affected.** D-05, D-03.

**What would close it.** IC(B) inside the shield in the same cooldown as Fig. 4; field history for each run.

## Topic 5: Number of devices, controls and reproducibility

**What the paper does.** Shows one junction at one dose. Fig. 1(b) shows a layout with several line and area test structures, but no other device is reported. Earlier values (200–400 µV) are stated without data. Storage is described; time between writing and measurement is not.

**What standard practice requires.** Yield and the distribution of the headline figure for the new process and the old, with the same definitions; ideally a dose series on the same chip (T-REPRODUCIBILITY 1, 4, 5).

**Assessment.** Gap. This is the main limit of the paper: the headline value is from one device, and the improvement, the process attribution and the placement at the metal–insulator crossover would all be settled by a set of devices.

**Claims affected.** C-05, F-02, F-03, E-03, E-05.

**What would close it.** ICR at 1.6 K for all junctions of both processes; R(T) and IC(T) for a dose series.

## Topic 6: Testing the barrier mechanism

**What the paper does.** Infers a hopping channel that freezes out from the IC(T) shape, the 4.3 → 5 Ω rise and the absence of hysteresis (Sec. III-B). No model is fitted.

**What standard practice requires.** Quantitative comparison of IC(T) with proximity and tunnel models; the barrier's R(T) fitted to hopping laws; an independent estimate of βC (C-CONTROLS 3; T-MODEL-FITTING 1).

**Assessment.** Gap. The interpretation is plausible and is clearly presented as an attribution, but no measurement distinguishes it from a proximity junction with saturating IC, an inhomogeneous barrier, or a small-capacitance junction. The one normal-state R(T) shown (Fig. 3b) has the metallic sign.

**Claims affected.** E-04, E-05, E-06, E-07, B-05.

**What would close it.** Two-channel versus single-channel fits of IC(T) and R(T); R(T) in field above the junction transition; capacitance from Fiske steps.

## Topic 7: Josephson tests

**What the paper does.** Zero-voltage state, IC(B) for both polarities, Shapiro steps at 20.5 GHz (Figs. 4–6).

**What standard practice requires.** At least one dc and one ac Josephson test; for planar junctions, comparison with the expected non-Fraunhofer form; Shapiro step heights versus power [C-002, C-003].

**Assessment.** Sound for establishing Josephson behaviour: both dc and ac effects are shown clearly, with consistent polarities and step spacing. Minor gaps: no power dependence of the steps; the IC(B) floor is attributed to the measurement without a model.

**Claims affected.** D-01, D-07, D-08, D-09, D-06.

**What would close it.** Step heights versus microwave power; a planar-junction model of Fig. 5.

## Topic 8: Data availability and uncertainties

**What the paper does.** No data or code statement; no uncertainties on IC, R, ICR or Iexc; uncertainties given for Tc and beam current.

**What standard practice requires.** Data for the headline figures in a repository; uncertainties on reported quantities (C-AVAILABILITY 1; C-UNCERTAINTY 1).

**Assessment.** Gap (disclosure).

**Claims affected.** C-04, D-02.

**What would close it.** A data deposit for Figs. 3–6 and uncertainty estimates.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | complies | Topic 2 (definitions stated) |
| P-3 | Same value everywhere | departs | B-01, B-06, D-02; Topic 3 |
| P-4 | Derived numbers recompute | complies | C-02, C-04, C-08, D-07, D-10, E-02 (D-06 normalization departs) |
| P-5 | Figures show what text says | departs | B-05 (no upturn), B-06 |
| P-6 | Separate panels, separate data | complies | Figs. 4a and 6 differ (IC 186 vs 140 µA at different T) |
| P-7 | Control where effect absent | not enough detail to tell | unirradiated electrode only; Topic 5 |
| P-8 | Protection against expectation | not enough detail to tell | Topic 5 (one device shown) |
| P-9 | Alternatives tested | departs | E-04, E-05, E-06, E-07; Topic 6 |
| P-10 | Tier-3 evidence | not applicable | no tier-3 claim |
| P-11 | Independent lines for headlines | complies | D-01; departs for E-05 |
| P-12 | Conclusions match results | departs | D-02, F-02, F-04 |
| P-13 | Values beyond benchmarks | complies | C-04 within [C-002] range |
| P-14 | Processing described | complies | Topic 2; dR/dT smoothing not stated |
| P-15 | Unprocessed data shown | complies | Fig. 4a IVs |
| P-16 | Robust to processing choices | not enough detail to tell | Topic 2 (fit window) |
| P-17 | Number of devices stated | departs | Topic 5 |
| P-18 | Effect sizes with uncertainties | departs | Topic 8 |
| P-19 | Analysis choices disclosed | departs | Topic 5 (device choice) |
| P-20 | Scatter fits measurement | complies | Figs. 4b, 5 smooth, as expected |
| P-21 | Uncertainty stated | departs | Topic 8 |
| P-22 | Uncertainty carried through | departs | Topic 8 |
| P-23 | Calibration described | not enough detail to tell | A-02; thermometry and microwave power at sample not described |
| P-24 | Terminals and ohmic contacts | complies | four-probe, Au pads (Sec. II-C) |
| P-25 | Resistance to resistivity | not enough detail to tell | Fig. 2 geometry not stated |
| P-26 | Excitation independence | not enough detail to tell | 400 nA only |
| P-27 | Zero resistance with resolution | complies | Fig. 3b (resolution not stated) |
| P-28 | Tc criterion and agreement | departs | B-01, B-06; Topic 3 |
| P-29 | IC criterion stated | complies | 5 µV |
| P-30 | Fit form and window | departs | Topic 2 |
| P-31 | Residuals and fit uncertainties | departs | Topic 2 |
| P-32 | Number of devices, best vs typical | departs | C-05, F-03; Topic 5 |
| P-33 | Storage, ageing, run-to-run change | departs | D-05, F-03; Topic 4 |
| P-34 | Remanent field and field history | departs | D-03, D-05; Topic 4 |
| P-35 | Comparison with same definitions | departs | C-05, F-01, F-02 |
| P-36 | Thermometry at 1.6 K | not enough detail to tell | C-04 (insensitive below 10 K) |
| P-37 | Robust IC/RN extraction | departs | Topic 2 |
| P-38 | Barrier regime from sign of dR/dT | departs | B-05, E-03 |
| P-39 | Mechanism tested quantitatively | departs | E-04, E-05; Topic 6 |
| P-40 | Shapiro power dependence | departs | D-09 |
| P-41 | Planar IC(B) form and floor | not enough detail to tell | D-06; Topic 7 |

## Effect on verdicts

No verdict changed.
