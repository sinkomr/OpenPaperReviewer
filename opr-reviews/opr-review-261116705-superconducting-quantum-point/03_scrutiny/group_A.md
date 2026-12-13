# Group A: Devices and normal-state characterization

Re-read: p. 2 text, Fig. 1 (rendered at 250 dpi), Figs. S1–S4, Methods.

### A-01: conductance plateaus at integer 2e²/h

**Claim (verbatim).** "Three conductance plateaus were observed (Fig. 1(c)). The zero-bias conductance plateaus correspond to integers of 2e²/h (Fig. 1(d))." (p. 2)

**Internal evidence.** Fig. 1(d) (700 mK, V_SD = 0) shows clear flat plateaus; read from the plot at about 1.0 (V_G ≈ −0.50 to −0.475 V), 2.0 (−0.545 to −0.51 V) and ≈3.05–3.1 × 2e²/h (−0.6 to −0.57 V). Fig. 1(c) shows the corresponding diamonds. Figs. S1(b)–S4(b) show one to two plateaus near 1 and 2 × 2e²/h for devices B and C and a second cooldown of device A (S2(b) and S3(b) less flat). The measurement is two-terminal voltage bias (Methods). The paper does not say whether any series or contact resistance was subtracted; with PtSiGe contacts normal at 700 mK, some contact resistance would be expected, and the plateaus sitting at or slightly above the integers without any stated correction is a point to clarify, not a contradiction.

**Literature.** QPC conductance quantization in Ge hole gases is cited ([41], [43]); not needed for a tier-1 observation.

**Alternatives.** Plateaus at non-integer values that are rescaled by a fitted series resistance would be the usual artefact (P-22); since no correction is stated, the raw values already sit near integers, which argues against it.

**Standard practice.** A careful QPC report states the series resistance subtracted and how it was obtained (P-22), and the terminal configuration (P-23). Both are missing; optional for the qualitative mode count the paper uses.

**Strongest reading.** Device A shows three conductance plateaus near 1, 2 and 3 × 2e²/h at 700 mK, as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c,d); Figs. S1–S4

### A-02: half plateaus and subband spacing

**Check.** Fig. 1(c) shows finite-bias plateaus between the integer ones, consistent with odd multiples of e²/h; the paper does not show a line cut, so the values are read from the colour scale only. ΔE = 2 meV is given without an uncertainty or the method (diamond-vertex bias is the usual one); the diamond closing near |V_SD| ≈ 1.5–2 mV in Fig. 1(c) is consistent with the order of magnitude (P-3).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: zero-bias enhancement at base temperature

**Check.** Fig. 1(e) at 7 mK shows a sharp zero-bias conductance peak across the whole gate range where the QPC conducts, absent at 700 mK in Fig. 1(c); the same is seen in Figs. S1(c)–S4(c). The temperature contrast across T_c (550 mK, Fig. 2(d)) makes superconducting transport the ordinary reading.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: finite zero-bias conductance attributed to phase escape

**Claim (verbatim).** "This prevents a reliable determination of the junction's switching current from its current–voltage characteristics alone, most likely due to a high phase escape rate at zero-bias." (p. 2)

**Internal evidence.** The finite zero-bias conductance ("above 50 · 2e²/h, yet remains finite") is stated; Fig. 1(e) saturates its colour scale at ~3·2e²/h, so the quoted value is not visible. "Most likely" is a hedge; the claim is offered as a reason for the measurement choice, not as a result.

**Literature.** Phase diffusion in small, weakly damped junctions is standard (the paper cites [71]–[74] later); not opened for this claim.

**Alternatives.** A finite resistance at zero bias can also come from lead or line resistance in a voltage-biased two-terminal setup, or from noise-induced phase diffusion; nothing in the paper separates these. The practical conclusion (I–V alone does not give I_SW) holds whichever applies.

**Standard practice.** Showing the zero-bias resistance on a scale where it can be read, and its temperature dependence, would test the escape interpretation.

**Strongest reading.** The SQPC's zero-bias conductance is large but finite, so its switching current cannot be read from the I–V. The cause is offered as likely, not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; Fig. 1(e)
- **Would settle it:** the temperature dependence of the zero-bias resistance compared with a phase-diffusion model, on a readable scale.

### A-05: reference junction switching current and normal resistance

**Check.** Fig. 1(f) shows a zero-resistance region whose boundary rises from zero near V_REF ≈ −0.19 V to ≈1.4 µA at −0.3 V, consistent with "zero to 1.5 µA" within reading. R_N ≈ 20 Ω is not visible in the plot (colour scale 0–200 Ω, region above switching ≈ 20–100 Ω) but is plausible. Note that in Fig. S9 the reference I_SW is ≈2.35 µA (different gate setting, not stated).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-06: 700 mK "well above" T_c

**Check.** With T_c = 550 mK from Fig. 2(d) and 560 mK for device C (Fig. S5), 700 mK is 27 % above T_c. Fig. 1(c) shows no zero-bias enhancement at 700 mK, so the leads are normal for the purpose used. "Well above" is generous, but no conclusion depends on it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01 (C-03, C-06, F-05), A-05 (C-01)
- Registry changes made in this phase: none
