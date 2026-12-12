# Phase 5: Methods deep-dive

## Topic 1: Device fabrication and characterization

**What the paper does.** Two-angle shadow evaporation of Al (20 nm) / AlOx / Cu (11 nm)-Al (29 nm) with Cu facing the barrier, in-situ passivation, second lithography for 500 nm sputtered Cu traps (App. A1). Areas from SEM, RT from high-current branches, specific resistances given for both devices. Gap asymmetry characterized from equilibrium spectra (Fig. 2).

**What standard practice requires.** Layer thicknesses, barrier oxidation and junction parameters sufficient to reproduce the device, as in [17] [C-002].

**Assessment.** Sound. The fabrication recipe is complete enough to repeat. The quoted 3.4 µA critical current agrees with the Ambegaokar-Baratoff value for the measured gaps and RT (A-05), an internal cross-check that the parameters hang together.

**Claims affected.** A-01 to A-05.

**What would close it.** Nothing required.

## Topic 2: Thermal driving and electrode temperatures

**What the paper does.** Heater junctions in series biased through 1 MΩ; PH = IH VH / 2 assuming equal power partition (Eq. A1). Electrode temperatures "were not measured directly" (App. A3). Heater on/off comparison and a power series (Fig. 6). No fit of the heated I-V with Eq. B1.

**What standard practice requires.** In the closest earlier experiment, the temperature bias was "deduced by fitting the experimental IV curves with the theory" [C-002]. The proposal specifies the hot-electrode temperature window that produces NDR (about 0.9-1.1 K) [C-001].

**Assessment.** Gap. The heater on/off control (Fig. 6a) is the key evidence for a heat-driven effect and is shown. What is missing is any estimate of TH and TC, so (i) the attribution to bipolar thermoelectricity is qualitative (E-01, B-03); (ii) the insensitivity of the response between 22 and 73 pW is unexplained (B-08); (iii) the 68 pW figure carries an untested partition assumption and no uncertainty (B-04). The abstract's 100 pW disagrees with the body (B-05).

**Claims affected.** B-03, B-04, B-05, B-08, E-01.

**What would close it.** Fits of the Fig. 6 curves with Eq. B1 (with Dynes broadening) giving TH, TC for each PH; a statement of the uncertainty of PH.

## Topic 3: Electrical setup, offsets and calibration

**What the paper does.** Yokogawa source through a 10⁻⁵ divider; room-temperature load; transimpedance and voltage amplifiers with DVMs; junction-voltage line filtered DC-3 Hz; Rseries = 0.70 kΩ for filters and cables; in-plane field of unstated magnitude (App. A2). Heater bias drawn as a floating source (Fig. 1a).

**What standard practice requires.** Calibration of the divider and amplifier gains, the offset treatment, the grounding of the heater circuit relative to the measurement branch, and the applied field.

**Assessment.** Gap (disclosure). None of these is given. The PH = 0 trace shows an apparent -0.15 nA offset (Fig. 6a); whether it was subtracted elsewhere, and what "smoothed" means for Fig. 1(c), is not said. The offset is too small to change any claim (B-02). Leakage of the 125 nA heater current into the junction branch is not tested directly, but the coincidence of the 22 and 73 pW curves argues against it. The field value matters for whether the Fig. 2 gaps apply to the amplification data.

**Claims affected.** A-05, B-02, C-10 (none changes verdict).

**What would close it.** State the field, divider and amplifier calibrations, offset handling and grounding; show a heater-polarity-reversal check.

## Topic 4: Gain reconstruction, statistics and uncertainty

**What the paper does.** Output reconstructed from the current modulation via Eq. A2 rather than read from the measured VT; gain by linear fit of δVT against δVin; ten-cycle averages; uncertainty as SD (Fig. 3) or SE (Fig. 5) over ten cycles; rd from local cubic smoothing of a separate DC sweep; LTHD only where harmonics exceed five times the noise.

**What standard practice requires.** An independent check of the reconstructed output, propagation of calibration uncertainty into G and x [core uncertainty card, P-22], and disclosure of selection rules.

**Assessment.** Mostly sound, with a gap in systematic uncertainty. The quasi-static scheme with adjacent reference points is a sensible way to reject drift; the many points in Fig. 5(a) and the second device make the gain trend robust; the LTHD selection rule is disclosed. Missing: a comparison with directly measured δVT, uncertainties on RL,eff, Rseries and the divider (a 5 % error in RL,eff moves an 11.4 dB gain by about ±0.3 dB), and horizontal error bars on x.

**Claims affected.** C-01, C-02, C-07 (none changes verdict).

**What would close it.** Overlay directly measured δVT on Fig. 3; state calibration uncertainties and include them in G and x.

## Topic 5: Gap extraction and BCS fits

**What the paper does.** VΣ and Vm from steepest rises; gaps by Eq. B2; BCS temperature dependence fitted with Tc,2 tied to Δ2(0) for Al and free Tc,1 for the bilayer (App. B). Correlation of the two gaps acknowledged.

**What standard practice requires.** Fit uncertainties and residuals; justification of the empirical BCS form for a proximity bilayer [model-fitting card].

**Assessment.** Sound for its purpose. The values are used only to show the gap asymmetry and ratio, which is robust. Fit uncertainties, residuals and the extraction of Vm at 25-100 mK are not described (Q-7).

**Claims affected.** A-02, A-03.

**What would close it.** Fit uncertainties; explanation of low-temperature Vm points.

## Topic 6: Replication across devices

**What the paper does.** Device B "fabricated with the same nominal design" shows gain rising with x (Figs. 7, 8).

**What standard practice requires.** Number of devices made and measured, whether replicates are independent preparations, and the same characterization for each device [reproducibility card].

**Assessment.** Gap (disclosure). The second device replicates the circuit-level result. Its DC characteristic, heating power and heater-off control are not shown, and the yield and fabrication relation between A and B are not stated.

**Claims affected.** A-05, C-08, C-09.

**What would close it.** Device B's heated and unheated I-V; statement of devices fabricated, measured and working.

## Topic 7: Amplifier figures of merit and integration

**What the paper does.** Reports quasi-static gain and distortion; states that bandwidth, input-referred noise and the total heat budget remain to be measured; load and heater resistor at room temperature (Sec. II, p. 5).

**What standard practice requires.** Gain, compression, distortion, noise, bandwidth and dissipation, as the proposal itself defines them [C-001].

**Assessment.** Gap, openly stated by the paper. It limits the claims of viability (E-05) and attractiveness (E-06), not the demonstration of gain.

**Claims affected.** E-05, E-06.

**What would close it.** Noise and bandwidth with the load at the mixing chamber; total dissipation.

## Topic 8: Data and code availability

**What the paper does.** No data or code statement.

**Assessment.** Gap. Harmonic amplitudes and raw curves cannot be checked (D-01).

**Claims affected.** D-01.

**What would close it.** Deposit the I-V curves, modulation data and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Analysis repeatable | complies | Topic 4; App. A4 describes the fits |
| P-3 | Same value everywhere | departs | B-05 (100 vs 68 pW); C-06 |
| P-4 | Derived numbers recompute | complies | A-01, A-02, B-04, C-04; 07_verification |
| P-5 | Figures show what text says | complies | Groups B, C |
| P-6 | Separate data are different | complies | Figs. 3, 4, 8 differ in shape and amplitude |
| P-7 | Control without effect | complies | Fig. 6(a) PH = 0; B-01, E-01 |
| P-8 | Protection against expectation | not enough detail to tell | selection of representative traces not described |
| P-9 | Alternatives tested | departs | B-02, E-01: leakage and offsets argued, not tested |
| P-10 | Evidence proportionate | complies | tier-2 claims with direct data |
| P-11 | Independent lines | complies | Fig. 1(d) construction, Fig. 5 model, Device B; direct VT not used (Topic 4) |
| P-12 | Conclusions not overstated | departs | E-05, E-06 |
| P-13 | Values beyond limits | complies | Ic consistent with Ambegaokar-Baratoff (A-05) |
| P-14 | Processing described | departs | "smoothed" Fig. 1(c) undefined; Topic 3 |
| P-15 | Unprocessed data shown | complies | Fig. 6(a) |
| P-16 | Robust to processing | not enough detail to tell | rd cubic smoothing window not given; C-07 |
| P-17 | Sample size, unit | departs | Topic 6 |
| P-18 | Effect sizes with uncertainty | complies | C-02 |
| P-19 | Analysis choices disclosed | complies | D-02 LTHD selection rule |
| P-20 | Scatter fits measurement | complies | Fig. 5(a), Fig. 7 scatter of 1-2 dB around model |
| P-21 | Uncertainty stated | departs | RT, Rseries, PH, gaps without uncertainty |
| P-22 | Uncertainty propagated | departs | Topic 4 |
| P-23 | Calibration described | departs | Topic 3 |
| P-24 | Terminal configuration | not enough detail to tell | where VT is sensed relative to Rseries not stated |
| P-25 | Excitation and offsets | departs | -0.15 nA offset not discussed; B-02 |
| P-26 | Thermometer and scale | not enough detail to tell | not stated; C-05 |
| P-27 | Sample at thermometer temperature | not enough detail to tell | not stated |
| P-28 | Electron temperature | departs | Topic 2 |
| P-29 | Filtering and thermalization | not enough detail to tell | only "filtered over DC-3 Hz" |
| P-30 | Thermometry in field | not enough detail to tell | field value not given |
| P-31 | Settling time | not enough detail to tell | not stated |
| P-32 | Grounding | not enough detail to tell | floating heater implied by Fig. 1(a) only |
| P-33 | Input impedance, bandwidth | not enough detail to tell | not stated |
| P-34 | Noise floor | not enough detail to tell | noise shown only as cycle scatter |
| P-35 | Filter, sampling, settling | not enough detail to tell | stepped acquisition timing not given |
| P-36 | Harmonics not from electronics | not enough detail to tell | D-01 |
| P-37 | Gain-chain calibration; peak vs rms | complies | peak amplitudes stated; calibration in P-23 |
| P-38 | Model form justified | complies | App. B calls bilayer fit empirical |
| P-39 | Correlated parameters | complies | App. B states correlation |
| P-40 | Residuals | departs | not shown; Topic 5 |
| P-41 | Fixed parameters | complies | Tc,2 tie stated |
| P-42 | Fit uncertainty origin | departs | not given |
| P-43 | Yield, best vs typical | departs | Topic 6 |
| P-44 | Independent preparations | not enough detail to tell | Topic 6 |
| P-45 | Variation related to properties | complies | areas and RT given for both devices |
| P-46 | Ageing and history | not enough detail to tell | not stated; no claim depends on it |
| AH-1 | TH estimated or model fit | departs | Topic 2; E-01, B-08 |
| AH-2 | Unique stable operating point | complies | C-11 recomputed load line |
| AH-3 | Amplifier figures of merit | departs | Topic 7; E-05 |

## Effect on verdicts

No verdict changed.
