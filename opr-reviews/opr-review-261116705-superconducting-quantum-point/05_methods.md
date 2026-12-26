# 05 Methods deep-dive

## Topic 1: Normal-state and tunnelling transport

**What the paper does.** Two-terminal voltage-biased lock-in measurements (5 µV AC, < 1 kHz) with transimpedance and differential amplifiers; G = I_AC/V_AC (Methods, p. 7). Conductance plateaus at 700 mK (Fig. 1(c,d)); tunnelling and MAR spectroscopy at base temperature (Fig. 2).

**What standard practice requires.** A stated series-resistance correction, or none, for plateau values (T-QUANTUM-TRANSPORT 1). A statement of what voltage is plotted. For S–QPC–S tunnelling, features assigned at eV = 2Δ/n, including n = 1 at 2Δ [C-002].

**Assessment.** Sound for the mode count: the voltage drop is measured across the device, the plateaus sit near integers without correction, and the MAR positions of three orders are mutually consistent (B-02). Gap: the tunnelling-regime gap assigns the inner peaks to ±Δ*. For a junction with gapped regions on both sides this is ambiguous, and it gives inconsistent values between devices (B-01, B-05).

**Claims affected.** A-01, B-01, B-04, B-05, F-04.

**What would close it.** State the series correction; assign all tunnelling-regime peaks with an explicit S–QPC–S model and give uncertainties.

## Topic 2: Asymmetric-SQUID CPR measurement and the short-junction model

**What the paper does.** CPR from flux-modulated SQUID switching current minus the reference I_SW (SQPC depleted at V_G = −420 mV). Fits with three short-junction channels (Eq. 1) and one gate-independent amplitude factor (pp. 3–5).

**What standard practice requires.** The asymmetric-SQUID method needs I_ref ≫ I_SQPC, negligible loop inductance and a model of switching [C-005]. Eq. (1) applies to constrictions much shorter than the coherence length [C-001]. Fits should report uncertainties and parameter correlations (T-MODEL-FITTING 1, 2, 6, 7).

**Assessment.** Sound: the asymmetry is ≈100 (C-01). The extracted steps are large and clearly resolved (C-03). Gaps: (i) no comparison of L = 400–500 nm with ξ (AH-2); a rough estimate puts ξ at the same order as L. (ii) The gate-independent scale factor ties the amplitude per mode, so the fitted mode count follows the amplitude steps by construction (C-06), and the gate dependence of Δ* reported in the paper is ignored (C-09). (iii) No uncertainties, residuals, scale-factor value or flux-to-phase calibration. (iv) The loop inductance is not stated (likely minor). These gaps act together on every transmission value: they leave the τ_n as model-dependent effective numbers, which is how the paper labels them, but they also weaken the abstract's claim of tunability.

**Claims affected.** C-05, C-06, C-07, C-08, C-09, C-10, C-11, F-05.

**What would close it.** Fits with a free scale per gate voltage and with Δ*(V_G) from MAR; a finite-length check; fit uncertainties; and the loop inductance.

## Topic 3: Switching current versus critical current

**What the paper does.** Ramped current bias (133–373 Hz), oscilloscope detection, 16–128 averages per CPR point, 10 000 ramps for SPDs (Methods). It acknowledges that switching dynamics reduce the measured current and that no model fits (p. 4; SI S4).

**What standard practice requires.** A quantitative link between switching and critical current, from escape-rate modelling as in Della Rocca et al. [C-005].

**Assessment.** The paper reports the limitation openly and draws conservative conclusions (D-06), which is sound. Gap: the switching-induced reduction remains unquantified, so the factor-of-two step deficit is not explained (D-03). The SPD width (σ ≈ 10 nA) is comparable to the 5 nA steps; with 16–128 averages the per-point statistical error (≈1–2.5 nA) is not shown (P-21). The σ(T) description in SI S4 does not match Fig. S9(d) (D-07).

**Claims affected.** D-03, D-07, D-08, C-09.

**What would close it.** Escape-rate modelling of the reference junction from Fig. S9 data, giving a correction factor with uncertainty, and error bars on ΔI_SW.

## Topic 4: Temperature and thermometry

**What the paper does.** Mixing-chamber temperatures (implied) for Fig. 2(c,d), Fig. 3(e,f) and Fig. S9. Base temperature ≈10 mK (Methods).

**What standard practice requires.** The thermometer named, and the electron temperature measured or bounded (T-CRYOGENICS 1, 3).

**Assessment.** Gap: no thermometry statement and no electron temperature. This matters for the temperature-dependence interpretations (D-04, D-05) and for the BCS fit, less for the base-temperature results. The panel Fig. 3(f) contains unexplained values (constant mode-3 points, a 200 mK outlier), and it comes from a cooldown that the caption does not name.

**Claims affected.** B-02, D-04, D-05.

**What would close it.** Name the thermometer; estimate the electron temperature (e.g. from the low-T saturation of SPD width or from a thermometry junction); define what Fig. 3(f) plots.

## Topic 5: Microwave drive, calibration and controls

**What the paper does.** Drive via a 47 dB-attenuated line and a bias-T on gate S1; powers at the generator; the drive acts mainly on the SQPC and also weakly on the reference junction (pp. 5, 7). Adiabatic fits in Fig. 5.

**What standard practice requires.** The coupling α calibrated against power (e.g. from Shapiro-step Bessel dependence), the reference junction's response under the same drive characterized, and heating assessed [C-001; AH-4; T-CRYOGENICS 5].

**Assessment.** Sound: the qualitative regimes are reproduced at a second frequency (E-13), and the Shapiro replicas scale with frequency (E-06). Gap: there is no α(P) calibration, no per-power reference baseline, no heating check, and no quantitative PAT-MAR test (sideband spacing hf/ne) as in [C-002]. Skewness changes are not quantified. Together these leave the microwave-CPR interpretation (E-10, E-11) qualitative and the photon-assisted label (E-04) unconfirmed.

**Claims affected.** E-04, E-09, E-10, E-11, E-12, E-14, E-08.

**What would close it.** α(P) from the reference junction's Shapiro steps or from Bessel zeros; reference I_SW at each power with the SQPC depleted; sideband spacing analysis; harmonic-ratio skewness vs power.

## Topic 6: Reproducibility across devices and cooldowns

**What the paper does.** Three devices (A, B, C) in two refrigerators, with A and B each measured in two cooldowns (SI S1–S3).

**What standard practice requires.** Replication on independent devices, the yield stated, and differences explained (T-REPRODUCIBILITY 1, 2, 5).

**Assessment.** Sound in extent: three devices, plus re-cooling of two of them, is good practice for this kind of experiment. Gaps: the replication is weaker than the SI text states (F-02, F-03); device B does not reproduce the stepwise behaviour; the fabrication runs and the device yield are not stated.

**Claims affected.** F-01, F-02, F-03, F-04, C-03.

**What would close it.** State how many devices were measured and how many showed plateaus; describe the SI results as they appear.

## Topic 7: Availability and processing disclosure

**What the paper does.** No data or code availability statement. Processing is described in outline (reference subtraction, half peak-to-dip, averaging, sorting by magnitude). Vertical offsets in Fig. 5 are not stated, and the Fig. 2(c) colour-bar unit is mislabelled.

**What standard practice requires.** Data for the main figures in a repository, and processing parameters stated (C-AVAILABILITY 1, 2; C-PROCESSING 1, 2).

**Assessment.** Gap: no data are available, and the analysis cannot be reimplemented exactly (scale factor, flux-to-phase conversion, fit settings unstated). Raw SQUID switching data before subtraction are not shown.

**Claims affected.** All fitted quantities: C-06 to C-10, E-09.

**What would close it.** A data and analysis-code deposit for Figs. 1–5 and S1–S10.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis reimplementable or code | departs | Topic 7 |
| P-3 | Uncertainties on headline quantities | departs | B-01, B-02, C-08, C-09; Topic 2 |
| P-4 | Uncertainties carried to derived numbers | departs | D-01, D-02 (recomputed), C-11 |
| P-5 | Current, flux and power calibration | not enough detail to tell | C-01; Topic 5 |
| P-6 | Control with effect absent | complies | SQPC-depleted baseline (C-01); 700 mK vs 7 mK (A-03) |
| P-7 | Analysis choices fixed or disclosed | not enough detail to tell | C-06, C-07 |
| P-8 | Alternatives tested by measurement | departs | C-06, C-09, D-03, E-04, E-10; Topics 2, 5 |
| P-9 | Tier-3 claims | not applicable | no tier-3 claim in registry |
| P-10 | Independent lines of evidence | complies | C-03 (conductance vs switching current); C-06 not independent |
| P-11 | Conclusions match results | departs | C-10, E-11, F-05 |
| P-12 | Values beyond established limits | complies | D-01 (steps below the eΔ/ħ limit, discussed) |
| P-13 | Processing steps described | departs | Topic 7; E-07 (offsets) |
| P-14 | Unprocessed data shown | departs | C-03; Topic 7 |
| P-15 | Robustness to processing choices | not enough detail to tell | C-06 |
| P-16 | One value per quantity | departs | B-05; D-04 (Fig. 3(e) vs 3(f)); A-05 |
| P-17 | Derived numbers recomputable | complies | D-01, D-02, B-02 |
| P-18 | Figures show what text says | departs | Fig. 2(c) unit; Fig. 3(e,f) cooldown; Fig. 5 offsets and colour bar; D-07 |
| P-19 | Separate measurements, separate data | complies | E-01, E-13 (Fig. 4 vs S10 compared pixel by pixel) |
| P-20 | Number of devices and cooldowns | complies | Topic 6 |
| P-21 | Scatter vs averaging | not enough detail to tell | Topic 3; C-09 |
| P-22 | Series resistance correction | not enough detail to tell | A-01 |
| P-23 | Terminal configuration | complies | Methods (voltage measured across device); E-06 |
| P-24 | Excitation-level independence | not enough detail to tell | Methods |
| P-25 | Model justified, parameters resolvable | departs | C-06, C-09; Topic 2 |
| P-26 | Parameter correlations | departs | C-06 |
| P-27 | Residuals and fit quality | departs | Fig. 3(b), Fig. 5 shown without residuals |
| P-28 | Fixed parameters and their effect | departs | C-06, C-07, C-09, E-09 |
| P-29 | How fit uncertainties obtained | departs | B-02, C-08 |
| P-30 | Thermometer and calibration | not enough detail to tell | Topic 4 |
| P-31 | Electron temperature | departs | Topic 4; D-05 |
| P-32 | Filtering and microwave heating | not enough detail to tell | E-10; Topic 5 |
| P-33 | Independent fabrication of replicas | not enough detail to tell | F-01; Topic 6 |
| P-34 | Thermal cycling effects | complies | SI S1 (gate shifts reported) |
| P-35 | Gain-chain calibration of ΔI_SW | not enough detail to tell | D-03 |
| AH-1 | Asymmetric-SQUID validity | complies | C-01 (asymmetry shown; inductance unstated) |
| AH-2 | Short-junction condition | departs | C-11, C-09; Topic 2 |
| AH-3 | Switching vs critical current | departs | D-03, D-06; Topic 3 |
| AH-4 | Microwave coupling calibration | departs | E-09; Topic 5 |
| AH-5 | Gap-edge vs MAR peak assignment | departs | B-01; Topic 1 |

## Effect on verdicts

No verdict changed.
