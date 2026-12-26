# Group A: Thermometer and calibration

### A-01: Kinetic inductance expression

**Check.** Eq. 1 is the standard local-limit expression; the paper itself says disorder in TiN may cause departures. The references were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II, Eq. 1
- **Summary:** Standard low-frequency Mattis-Bardeen result.

### A-02: Low-temperature inductance

**Claim (verbatim).** "yielding Lk(0) = 131 nH for the thermometer located at d = 0.2 mm" (Sec. II)

**Internal evidence.** The S11 dip near 692 MHz (Fig. 1c) with 407 fF gives L = 1/((2π × 692e6 s^-1)^2 × 407e-15 F) = 130 nH, matching the text. The curve in Fig. 1d, read from its vector path, starts at 123.2 nH, 6% lower. The inset frequency (697 to 699 MHz) gives 128 nH.

**Literature.** [23] reports 131 nH for one of its two film types [C-006], in a resonator with different capacitors.

**Alternatives.** A different Ctotal used for the plot (about 430 fF would give 123 nH), or a plotting offset. The paper does not say.

**Standard practice.** One value per quantity (P-8).

**Strongest reading.** Lk(low T) lies between 123 and 131 nH for the 0.2 mm device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II; Fig. 1d; C-006
- **Would settle it:** State the capacitance and frequencies used to draw Fig. 1d.
- **Summary:** Text says 131 nH; Fig. 1d plots 123 nH.

### A-03: Same behaviour in all three thermometers

**Claim (verbatim).** "yet all thermometers maintain identical qualitative thermal behaviour" (Sec. II)

**Internal evidence.** Figs. 1c, 1d and 2, the equilibrium calibration, are all for d = 0.2 mm. All three devices do respond to heater pulses in the same qualitative way (Figs. 3b-d, 4a, 5a). The text says they differ in coupling capacitance and in kinetic inductance (131 and 149 nH) but not which device is which, and the only calibration Sec. IV points to is Fig. 1d.

**Literature.** The cited source [23] assigns 149 nH to its "Type A" film with Tc = 0.75 K and 131 nH to "Type B" with Tc = 1.1 K [C-006]. If a thermometer here is the 149 nH variant, its Tc may be well below the 1.1 K the paper quotes for "the TiN film". That is a preprint about a different circuit on the same process.

**Alternatives.** Different Tc would change responsivity, noise, quasiparticle generation delay and the temperature scale with distance, all of which are then compared across devices (Figs. 3 to 5).

**Standard practice.** A calibration curve for each thermometer used (P-3).

**Strongest reading.** All three thermometers give qualitatively similar heating and cooling traces; their equilibrium fr(T), Lk and Tc are shown for the 0.2 mm device only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1, 2, 3b-d, 4a, 5a; C-006
- **Would settle it:** Show fr(T), Lk and Tc for all three thermometers and say which variant each is.
- **Summary:** All three respond alike to pulses, but only the 0.2 mm thermometer has a shown calibration.

### A-04: Monotonic response and depairing

**Claim (verbatim).** "our measured frequency response remains strictly monotonic over the investigated temperature range (T ≥ 100 mK), confirming that Cooper-pair thermal depairing is the dominant physical mechanism" (Sec. II)

**Internal evidence.** Above about 300 mK fr falls strongly and Lk rises as expected for depairing. Below 250 mK the plotted response is nearly flat (123.2 to 124.6 nH).

**Literature.** The divergence of Lk toward Tc is established (Eq. 1).

**Alternatives.** Two-level systems or readout-power effects could matter in the flat region; monotonicity alone does not exclude them.

**Standard practice.** A fit with residuals would show where depairing accounts for the shift.

**Strongest reading.** Depairing dominates the response above roughly 300 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Would settle it:** Residuals of an Eq. 1 fit from 25 to 300 mK.
- **Summary:** Depairing is shown where the frequency moves; monotonicity below 250 mK confirms little.

### A-05: Critical temperature from the fit

**Claim (verbatim).** "Fitting the data to Eq. 1 yields a critical temperature of Tc = 1.1 K." (Sec. III)

**Internal evidence.** I fitted the 35 plotted (T, Lk) points with Eq. 1, Δ0 = 1.764 kB Tc, Δ(t)/Δ0 ≈ tanh(1.74 sqrt(1/t − 1)), t = T/Tc, and a free prefactor. Best Tc = 0.955 K (T ≤ 600 mK), 1.00 K (≤ 800 mK), 1.03 K (all; rms 3%). With Tc = 1.1 K the predicted Lk(950 mK)/Lk(low) is 3.06 against 4.75 plotted. Tc = 1.1 K fits well only if Δ0/kB Tc is lowered to about 1.2 to 1.3. No fit curve, gap model or uncertainty is given.

**Literature.** [23] reports Tc = 1.1 K from resistance for its Type B film [C-006].

**Alternatives.** A non-BCS gap in disordered TiN, which the paper mentions; a different Δ(T) form (the paper's own sqrt(1 − T/Tc), used over the whole range, gives about 1.2 to 1.3 K); chip hotter than TMXC (that would not raise the fitted Tc much).

**Standard practice.** Fit curve, gap form and uncertainty (P-2).

**Strongest reading.** The film Tc is about 1.0 to 1.1 K; the value depends on the gap model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-006
- **Would settle it:** Show the fit on Fig. 1d and state Δ(T), Δ0/kB Tc and the fitted range.
- **Summary:** Tc near 1.1 K is plausible, but the plotted data do not give it from Eq. 1 with a BCS gap.

## Group A summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03, A-05
- Registry changes made in this phase: none
