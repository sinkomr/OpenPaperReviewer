# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and structural characterization

**What the paper does.** RF sputtering at room temperature on (100) SrTiO3, then an oxygen anneal at 850 °C for 1 h (p. 7); XRD (Fig. 1b), TEM and SAED (Figs. 1a, S1b), AFM thickness (Fig. S1a). Four samples are named (Tables S2, S3).

**What standard practice requires.** Phase identity, orientation and composition for a cuprate film whose properties depend on oxygen content and phase purity, with the same recipe stated once. The paper's own tables are the reference here (P-15).

**Assessment.** Gap, partly sound. XRD and the indexed peaks do identify the 2212 phase and AFM gives the step height. The text and Table S2 disagree on RF power (100 W against 50 W for B08D), anneal temperature (850 against 880 °C for B18) and base and working pressures (≈ 1e-8 against 1.2–4.2e-7 mbar; ~1e-3 against 5e-3 mbar). The films contain both (00l) and (119)/(319) orientations with ring SAED (polycrystalline), and Tc0 is 45–82 K, below the optimum for the compound; no composition or doping is given. Thickness is 35 or 40 nm for B18.

**Claims affected.** A-01, A-02, A-03, G-04.

**What would close it.** One consistent recipe table, EDS or ICP composition, doping estimate, and texture statistics.

## Topic 2: Four-probe transport and Hall measurements

**What the paper does.** Hall bars by mechanical scribing; Keithley 6221 and 2182 in delta mode; cryogen-free magnet; R_xy antisymmetrized (p. 7).

**What standard practice requires.** Delta-mode four-probe measurement with a stated current, geometry, thermometry and a heating check, and conversion to sheet quantities for use with sheet-conductance theory (C-010 and C-011 apply 2D formulas in sheet conductance).

**Assessment.** Sound in method, gap in disclosure. Delta mode and antisymmetrization are appropriate. The Hall-bar dimensions, currents, sweep rates and thermometer location are not given, so ΔG cannot be placed on a per-square scale; the amplitude comparison in C-04 depends on this.

**Claims affected.** C-04, C-07, E-03, E-04, B-07.

**What would close it.** Geometry, currents, and the conversion to sheet conductance.

## Topic 3: Fluctuation-conductivity fit of R(T)

**What the paper does.** G = G_normal + AL + MT + DOS with free amplitudes, a linear normal-state resistance, and τ, τφ constrained to quoted ranges (Eqs. 1–6; Figs. 1d, S3a–b).

**What standard practice requires.** Fits within the perturbative regime with the theory's prefactors tested, parameters that are identifiable, and uncertainties (P-22, P-23). [34] fitted ε of 0.02–0.15 and found MT dominant with τφ ~ 1e-12 s (C-015).

**Assessment.** Gap. τ and τφ enter as additive constants multiplied by free amplitudes (B-01). The window starts where R is about 40 % of R_N for B18, with the normal-state line taken from a high-T fit whose range differs between caption and text (Fig. S3, P-10). Fits are shown with the data, which is sound; no values are tabulated.

**Claims affected.** B-01, B-02, B-04, C-02.

**What would close it.** Tabulated parameters with confidence intervals, and fits over several windows.

## Topic 4: Magnetoconductance analysis

**What the paper does.** SF form (AL + MT with a free coefficient C) at 68–78 K; HLN at 82–90 K; −B² comparison; D constrained to 1e-6–1e-4 m²/s (Eqs. 8–18).

**What standard practice requires.** The sources of the equations fit SF and WL together with D fixed from independent data (C-010) and caution that the terms are hard to separate (C-010, C-011). The paper's Eq. 10 matches [47] and its Eqs. 10–16 match [5] (including the extra B_SF subtraction in the MT term, which [47] does not have); the two-term MT expression and C come from [5].

**Assessment.** Gap with sound parts. The fits follow the data over three orders of magnitude and the −B² comparison and the classical-orbital estimate (D-05) are sound. Against that: Eq. 8 is never fitted; C is a free amplitude above 1 at 68–72 K by my estimate (C-04); the D range is 30 times wider than the cited Bc2 values imply (C-03); ℓφ, D and τφ are mutually inconsistent (C-05); ℓφ rises with T in the HLN window (D-03); and Eq. 9's sign convention is not stated (D-02).

**Claims affected.** C-04 to C-07, D-01 to D-06, F-05, F-06.

**What would close it.** The joint SF+WL fit with constant D and tabulated parameters.

## Topic 5: BKT analysis

**What the paper does.** HN fits of R(T) (B18, B08D, B06C) and V ∝ I^α for B18; T_BKT^α is where α = 3.

**What standard practice requires.** Low-current V(I) with checks for heating and sweep dependence, the α = 1 temperature compared with the zero-resistance Tc, and a stiffness or sharp-jump test, since inhomogeneity gives similar nonlinear I–V and the α = 3 crossing has no particular significance in disordered films (C-005, C-016).

**Assessment.** Gap. The B18 numbers agree within about 1 K but have no uncertainties; the other samples have only HN fits, extrapolated 15–25 K for B08D; the SI, text and Table S3 give different T_BKT values.

**Claims affected.** B-05 to B-12, F-02, F-04.

**What would close it.** Uncertainties, the α = 1 test, and I–V on a second sample.

## Topic 6: Controls and alternatives

**What the paper does.** One non-superconducting film (B59g, Fig. S5): R(T) to 3 K and R(B) at 2 K; no non-superconducting control at 80–110 K; the −B² alternative.

**What standard practice requires.** A control in which the effect should be absent under the same conditions, and tests of the ordinary alternatives rather than arguments (P-6, P-7).

**Assessment.** Gap. The control differs in thickness (120 nm), growth (830 °C, 3 h) and state (insulating) and was measured at 2 K, where it shows WL. Inhomogeneity, SF tails at 82–90 K (reported to about 1.4 Tc in Bi-2212 by C-006 and C-008) and heating are not tested.

**Claims affected.** D-03, D-08, D-09, F-06, F-07.

**What would close it.** A matched control at 80–110 K, joint fits, and a field-orientation test.

## Topic 7: Hall measurements

**What the paper does.** R_xy(B) and R_xy(T) for B08D (Fig. 3).

**What standard practice requires.** Hall data at more than one current, on more than one sample, with the vortex and fluctuation Hall anomaly considered and no carrier-type inference without a carrier density; [52] warns that the Hall coefficient in cuprates is not straightforwardly related to carrier density (C-009).

**Assessment.** Gap. One sample, no carrier density, no current dependence, and the cited fluctuation-Hall reference does not treat Hall transport (C-012).

**Claims affected.** E-03, E-04, E-06, E-07, G-06, G-07.

**What would close it.** A second film, current and field dependence, and the comparison with R_xx.

## Topic 8: Consistency, replication and availability

**What the paper does.** Four samples in the SI, three superconducting; no availability statement.

**What standard practice requires.** One value per quantity, data and fit tables for the main results (P-1, P-2, P-19).

**Assessment.** Gap. T_BKT (B18: 66.85, 66.15, 67 K, arrow at ≈ 72 K; B08D: 39.9 and 33 K), Tc and Tc0, thicknesses, deposition parameters and the normal-state fit window all vary between sections (Q-1 to Q-5, Q-21). B06C has no fits. The main-text figures show B18 for R(T) and I–V and B08D for MC and Hall, so no sample carries the whole chain. Raw data and code are not available.

**Claims affected.** B-05, B-11, C-02, A-03, G-04, G-05.

**What would close it.** A single table of all samples' values and the data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 3, 4; C-04 |
| P-3 | Uncertainty on headline quantities | departs | Topics 3, 5; B-01, B-08 |
| P-4 | Uncertainty carried through | departs | C-03, C-06 |
| P-5 | Calibration described | not enough detail to tell | Topic 2 |
| P-6 | Control where effect absent | departs | Topic 6; D-08 |
| P-7 | Alternatives tested | departs | Topics 5, 6; D-03, E-03 |
| P-8 | Processing steps described | departs | Topic 2, Topic 3; A-04 |
| P-9 | Unprocessed data alongside | not enough detail to tell | C-01, E-01 |
| P-10 | Robustness to processing choices | departs | Topic 3; D-01 |
| P-11 | Evidence for tier-3 claims | departs | D-09, F-07 |
| P-12 | Independent lines of evidence | departs | B-09, F-07 |
| P-13 | Conclusions matched to results | departs | F-07, F-08, E-06 |
| P-14 | Values beyond usual limits | departs | B-01, C-05, D-10 |
| P-15 | Same samples and values everywhere | departs | Topics 1, 8; A-03, B-05 |
| P-16 | Numbers can be recomputed | departs | C-05, C-06 |
| P-17 | Figures show what the text says | departs | B-05, D-02 |
| P-18 | Separate measurements, separate data | complies | D-10 (no duplicated trace seen in Figs. 2, S2, S4) |
| P-19 | Number of independent samples | departs | B-09, E-04, G-04 |
| P-20 | Analysis choices disclosed | departs | F-01, D-01 |
| P-21 | Scatter and fit quality | departs | D-07, C-04 |
| P-22 | R(T) fit identifiability | departs | B-01 |
| P-23 | Gaussian regime and Tc | departs | B-02, C-02 |
| P-24 | Joint SF and WAL fit | departs | D-06, F-05 |
| P-25 | HLN parameters and field window | departs | D-02, D-03 |
| P-26 | SF excluded at T/Tc 1.2–1.5 | departs | D-03 |
| P-27 | Dimensionality criterion | departs | F-03 |
| P-28 | HN fit regime and uncertainty | not enough detail to tell | B-05, B-11 |
| P-29 | I–V heating and inhomogeneity | departs | B-07 |
| P-30 | Hall sign change vs known anomalies | departs | E-03 |

## Effect on verdicts

No verdict changed in this phase. (Phase 7 later raised E-07 from Unsupported to Partially Supported after a corrected figure reading; see `07_verification.md`.)
