# Phase 3: Group E, Temperature dependence and β mechanism

### E-01: Selection energy

**Claim (verbatim).** "These two points give an apparent selection energy ΔE = 1.07 ± 0.16 eV" (Sec. III.E, p.13; abstract; Sec. V)

**Internal evidence.** Arithmetic is right: (0.66 + 2.63)·k/(1/773 − 1/973 K⁻¹) = 1.07 eV; ±0.35 per point gives ±0.16. Two points leave no degree of freedom, and each is one film. The inputs disagree with Fig. 4: from Fig. 4b,c the log ratios are +1.25 and +0.34, giving ΔE ≈ 0.30 eV. Using the Fig. 5 single-line values (59/33 and 9/79) gives ≈0.9 eV. The Fig. 4b row at 500 °C itself looks wrong (C-06); keeping the text's 0.66 at 500 °C and Fig. 4c at 700 °C gives ≈0.1 eV. The ±25 % behind the error bar is itself contradicted (C-10).

**Alternatives.** Run-to-run scatter; a non-Arrhenius, threshold-like transition; either figure being wrong.

**Standard practice.** At least three or four temperatures in the mixed-phase window, with replicates (P-2, P-10).

**Strongest reading.** β/α(110) at the highest dose falls between 500 and 700 °C; the energy scale is not determined (about 0.1–1.1 eV across the paper's own figures).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 8; Fig. 4b, 4c
- **Would settle it:** Correct the areas for the two films, then add films at 550, 600, 650 °C.
- **Summary:** A two-point fit whose inputs conflict with the paper's own Fig. 4.

### E-02: Link to oxygen diffusion

**Claim (verbatim).** "is comparable to the activation energy for oxygen diffusion in Ta, consistent with oxygen transport influencing phase selection." (Abstract)

**Internal evidence.** 1.10 eV matches the source abstract [C-006]. ΔE is undetermined (E-01). The model that retained oxygen scales as 1/D, and that the phase ratio tracks it with exponent one, is assumed, not tested. No second O₂ flux in the β window, no oxygen measurement.

**Literature.** Oxygen stabilises β and slows β→α transformation [C-007], which supports a role for oxygen but not this energy.

**Alternatives.** Other activated processes near 1 eV (surface diffusion, grain-boundary motion, desorption), substrate-controlled nucleation; the paper names these in Sec. IV.B.

**Standard practice.** P-5.

**Strongest reading.** A large oxygen dose favours β, less so at higher temperature.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Blocked by:** E-01
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; C-006
- **Would settle it:** Arrhenius series at two high O₂ doses with O profiles; the diffusion picture predicts a dose-shifted boundary with the same energy.
- **Summary:** Rests on an undetermined ΔE; agreement of two energies would not identify the process.

### E-03: Kinetic interpretation

**Claim (verbatim).** "this agreement supports a kinetic interpretation in which oxygen accumulation at the growth front favors β-Ta formation." (Sec. V, p.18)

**Internal evidence.** No measurement of oxygen at the growth front.

**Alternatives.** As E-02.

**Standard practice.** P-5.

**Strongest reading.** Accumulation is a hypothesis compatible with the dose dependence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Blocked by:** E-01
- **Confidence:** Medium
- **Basis:** paper: Sec. V; Sec. IV.B
- **Would settle it:** As E-02.
- **Summary:** The supporting agreement depends on E-01.

### E-04: Diffusion lengths

**Check.** D₀ = 2.03×10⁻⁵ cm²/s, Eₐ = 1.10 eV, t = 67 s give 5.4 nm, 96 nm, 0.52 µm, 1.6 µm. D₀ itself was not verified against [C-006] (abstract only). The extrapolation is flagged by the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B
- **Summary:** Recomputes from the stated D₀ and Eₐ.

### E-05: Bounds agree with fit

**Check.** Predictions 6.25 and −4.80 satisfy the bounds. Each bound admits any more extreme value, and both rest on an assumed floor area of 1.2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** Tabulated fit results for the films concerned.
- **Summary:** Consistent, but one-sided bounds test little and depend on the assumed threshold.

### E-06: Trace-dose ratio flat in temperature

**Claim (verbatim).** "Pα111/Pα110 remains approximately 130–200 (ln ratio ≈ 5), corresponding to |ΔE| ≲ 0.1 eV" (Sec. III.E, p.14)

**Internal evidence.** Fig. 4, 2.5×10⁻⁹ Torr: C222/mean(C110, C220) ≈ 87/4.5 = 19 (300 °C), 149/1.9 ≈ 76 (500), 149/2.0 ≈ 76 (700). Small denominators make these uncertain by perhaps a factor of 2: at 500 and 700 °C that nearly reaches the quoted range, but at 300 °C (19) it does not, so the flatness with temperature fails in Fig. 4. Fig. 5a shows C110 ≲ 1, which would allow large ratios.

**Alternatives.** Figure inconsistency as in C-02.

**Standard practice.** Uncertainty on a ratio with a near-zero denominator (P-2).

**Strongest reading.** α(111) greatly exceeds α(110) at all three temperatures.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a–c
- **Would settle it:** Fitted areas.
- **Summary:** Fig. 4 gives about 19, 76 and 76.

### E-07: Enhancement factors

**Claim (verbatim).** "this trace dose increases Pα111/Pα110 by approximately 10³, 5 × 10³, ≥ 10⁴, and ≥ 2 × 10² at 300, 500, 700, and 900 °C" (Sec. III.E, p.14)

**Internal evidence.** No undosed ratios are tabulated; Fig. 4 shows C222 = 0, so the finite factors cannot be checked.

**Alternatives.** Detection-floor choice sets the factors.

**Standard practice.** Give the undosed ratios or limits.

**Strongest reading.** The dose raises the ratio by a large, unquantified factor.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.E
- **Would settle it:** Table of areas and floors.
- **Summary:** The undosed α(111) values needed are not given, and Fig. 4 shows zero.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-06
- Registry changes made in this phase: none
