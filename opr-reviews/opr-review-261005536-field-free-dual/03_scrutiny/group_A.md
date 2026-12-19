# Group A: Device, characterisation and drive calibration

### A-01: Fabrication

**Check.** Standard double-angle Al/AlOx/Al shadow evaporation [29], with the SEM in Fig. 1e. One inconsistency in the barrier figure: Methods give "R□ ≈ 10 kΩ · µm2" while SI Eq. 6 gives RN·A ≈ 160 Ω × 16 µm² = 2560 Ω·µm², a factor of ~4 apart (P-3). Neither value is used in any conclusion. Oxidation pressure and time are not stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Undriven junction parameters

**Check.** Fig. 1f and Ext. Fig. 5a show symmetric switching at about ±1.6 µA, a normal-state slope consistent with ~160 Ω, and retrapping near ±50 nA (Ext. Fig. 5a inset). The Fraunhofer maximum at B = 0 (Ext. Fig. 5b) confirms the zero-field point. No uncertainties or sweep statistics are given (P-21), which is ordinary for these characterisation values.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Gap and subgap resistance at the Fraunhofer minimum

**Check.** Fig. 1f (blue) shows a flat subgap region and gap edges near ±380 µV, i.e. 2Δ/e ≈ 378 µV for Δ ≈ 189 µeV, typical of thin Al. The Fraunhofer pattern (Ext. Fig. 5b) has a minimum near 17 mT with Ic ≈ 0 there. The 0.5 MΩ subgap resistance is not visible at the plotted scale but is plausible for a high-quality junction.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: Underdamped regime and retrapping estimate

**Claim (verbatim).** "yields βC ≈ 200 ≫ 1, confirming that the junction operates in the strongly underdamped regime. In this limit, classical RCSJ theory … predicts a retrapping current Ir ≈ … 0.09 Isw ≈ 144 nA consistent with the measured Ir ≈ 50 nA." (SI Sec. 1, p. 15)

**Internal evidence.** Recomputed: βC = (2π/Φ0)·Isw·RN²·C = 3.04×10¹⁵ × 1.6×10⁻⁶ × 160² × 1.6×10⁻¹² ≈ 199, agreeing with the paper. Ir ≈ 4Isw/(π√βC) = 0.090 × 1.6 µA ≈ 144 nA, agreeing. The hysteresis in Ext. Fig. 5a confirms underdamping directly. But 144 nA vs 50 nA differ by a factor of ~2.9; this is not "consistent" except at order-of-magnitude level, and the paper offers no reason for the difference (subgap resistance, frequency-dependent damping or the assumed C could account for it). C itself rests on an assumed 100 fF/µm² from [30], not measured.

**Literature.** [30], [31] not opened in this run; the formulas used are textbook RCSJ expressions and were recomputed here, not taken on trust.

**Alternatives.** Not applicable beyond the damping model choice.

**Standard practice.** An estimate of this kind normally states the assumed capacitance and its range; done. Calling a factor-of-3 mismatch consistent is overstated (P-4).

**Strongest reading.** The junction is strongly underdamped (βC ≫ 1), with a retrapping current of the order predicted by RCSJ but about 3× smaller.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Sec. 1, Eqs. 7–8, Table 1; Ext. Fig. 5a
- **Would settle it:** a measured junction capacitance (e.g. from the plasma resonance or Fiske steps) and an RCSJ fit using the subgap resistance as damping.

### A-05: Plasma frequency

**Claim (verbatim).** "This yields a zero-field Josephson plasma frequency of ωp /2π = … ≈ 23 GHz." (SI Sec. 1, p. 15)

**Internal evidence.** With the paper's own values, ωp = √(2eIc/ħC) = √(2 × 1.602×10⁻¹⁹ × 1.6×10⁻⁶ / (1.055×10⁻³⁴ × 1.6×10⁻¹²)) = 5.5×10¹⁰ s⁻¹, so ωp/2π ≈ 8.8 GHz. The printed expression √(eIsw/πħC) evaluates to 2.2×10¹⁰ and is not ωp/2π (it omits a factor 1/√(2π)). The value 23 GHz in the text and Table 1 is therefore inconsistent with the paper's own Isw and C.

**Literature.** Standard RCSJ definition; no source needed.

**Alternatives.** A different C could change the number, but the paper states C ≈ 1.6 pF.

**Standard practice.** Not applicable.

**Strongest reading.** ωp/2π ≈ 9 GHz from the paper's values, still well above the 1.4 and 2.8 GHz drive tones, so no conclusion changes.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Sec. 1 formula and Table 1 values (Isw = 1.6 µA, C ≈ 1.6 pF)
- **Would settle it:** a corrected formula and value in SI Sec. 1 and Table 1.

### A-06: Amplitude calibration from subgap closing

**Claim (verbatim).** "We calibrated the effective AC voltage drop across the junction using standard monochromatic photon-assisted tunneling measurements (Supplementary Information Section 3)." (p. 5)

**Internal evidence.** Supp. Fig. 10a (Device 1, 1.405 GHz, B = 17 mT) shows the subgap window closing linearly in √Pmw, as Eq. 9 predicts semiclassically, which is a sound in-situ calibration of the f tone. Three problems: (i) the 2.81 GHz map (Supp. Fig. 10b) is on Device 3 (A = 11.6 µm², RN ≈ 700 Ω), so no calibration of the 2f tone on the main device is shown, although each tone needs its own coupling factor; (ii) the text quotes one constant "P*mw = 0.23 W", whereas in Supp. Fig. 10a the green line reaches zero window at √Pmw ≈ 0.23 √W, i.e. P*mw ≈ 0.05 W; (iii) no uncertainty on the conversion is given (P-21, P-22).

**Literature.** The subgap-closing calibration is the standard Tien-Gordon practice [32]; [C-005] was reached at metadata level only, so this rests on the paper's own Eq. 9.

**Alternatives.** Heating-induced gap suppression would also narrow the subgap window with power and is not separated from the photon-assisted shift; the linearity in √P argues against strong heating at f.

**Standard practice.** Calibrating each tone separately on the measured device, stating which generator power or attenuation each calibration refers to (P-23, P-41). Partly done.

**Strongest reading.** The f-tone amplitude on Device 1 is calibrated in situ; the 2f amplitude on Device 1 and the quoted calibration constant are not established by what is shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Sec. 3, Supp. Fig. 10a,b and caption, Eq. 11
- **Would settle it:** the 2.81 GHz subgap-closing map for Device 1, with the conversion constant and its uncertainty for each tone.

### A-07: Optimal harmonic ratio k = 0.5

**Check.** Recomputed: f(x) = sin x + k cos 2x = −2k sin²x + sin x + k; for k ≥ 1/4, max = k + 1/(8k), min = −1 − k, A(k) = (1 − 8k)/(4k + 1)², dA/dk = (32k − 16)/(4k + 1)³ = 0 at k = 0.5, A(0.5) = −3/9 = −1/3. All agree with Eqs. 12–15. This is a property of the waveform's extrema only, which is the relevant asymmetry in the semiclassical picture (SI Sec. 6).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-08: Amplitudes fixed at V1 = 2V2

**Claim (verbatim).** "To maximize waveform asymmetry, the amplitudes of the two harmonics were fixed at V1 = 2V2 = Vac (Supplementary Information Section 4)." (p. 5)

**Internal evidence.** Setting V1 = 2V2 at the junction requires calibrating both tones on Device 1; only the f tone is shown (A-06). The paper's own model fit to the ideal-diode trace (Supp. Fig. 12) uses V1 = 291 and V2 = 58 (printed as mV, evidently µV), i.e. V2/V1 = 0.20, not 0.5. The ideal-diode condition is placed at max|Vdrive| = 2Δ/e in the text (B-02), which with V1 = 2V2 implies V1 ≈ 1.33Δ/e, while figures label it Vac = 2.10Δ/e and the fit uses V1 ≈ 1.54Δ/e. These three values cannot all describe the same drive. SI Sec. 4 shows only that k = 0.5 is optimal, not that it was realised.

**Literature.** None needed.

**Alternatives.** The ratio at the generator may have been 2:1 while the ratio at the junction differs because coupling of the open-ended coax and of the 2–10 GHz splitter (outside band at 1.405 GHz) is frequency dependent; this would explain the fit's 0.2.

**Standard practice.** Separate in-situ calibration of each tone (P-41) and fit parameters consistent with stated settings (P-30). Not done.

**Strongest reading.** The generator amplitudes were set in a fixed ratio; the junction-level ratio is not established, and the paper's own fit suggests about 0.2.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-06
- **Basis:** paper: p. 5; Supp. Fig. 10b caption (Device 3); Supp. Fig. 12 parameters; Fig. 2 caption
- **Would settle it:** in-situ calibration of the 2f tone on Device 1, and a Tien-Gordon fit with V2/V1 fixed at the calibrated ratio.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (B-01), A-06 and A-08 (B-02, E-02)
- Registry changes made in this phase: none
