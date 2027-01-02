# Phase 3: Group A, Platform, mode structure and nonlinear coefficients

### A-01: Stable levitation in all six degrees of freedom

**Claim (verbatim).** "six distinct mechanical resonances, three of which are shown in Fig. 1(b), indicating stable confinement of all three translational and three rotational degrees of freedom" (p. 2; Fig. 1b; Fig. S4a)

**Internal evidence.** Fig. 1b shows γ (5.16 kHz), y-like (14.53) and x-like (16.44). The other three appear only in Fig. S4a, where y ≈ 11.3 and x ≈ 11.8 kHz (±0.3, read from the figure), with z ≈ 34, α ≈ 51.7, β ≈ 52.5 kHz. On the avoided crossing of Fig. 1c the splitting is at least 2g/2π ≈ 1.0 kHz at about 15 kHz, so S4a does not match this field range: it is another field, particle or cooldown, which is not stated.

**Literature.** Ref. [47] reports three-dimensional trapping of micromagnets over type-II superconductors [C-004].

**Alternatives.** S4a peaks could be another particle or cooldown; nothing states which.

**Standard practice.** P-6, P-7: one configuration and a stated sample count would be normal.

**Strongest reading.** The system shows six resonances in the data presented, not all demonstrably in the configuration used for the comb.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; paper: Fig. S4a
- **Would settle it:** State the field and particle for Fig. S4a, or show all six for the Fig. 1b configuration.
- **Summary:** Six resonances are shown, but Fig. S4a's x and y frequencies differ from Fig. 1b's, so they are not shown for one configuration.

### A-02: Mechanical quality factors

**Check.** Q = 2π × 16.44 kHz × 2.85 s = 2.94×10⁵, matching Q+. The fit is shown in Fig. S5a; the Q− ringdown is stated only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S5a
- **Summary:** Ringdown of 2.85 s gives Q ≈ 2.9e5, as quoted.

### A-03: Field tuning and avoided crossing

**Claim (verbatim).** "As Bext is varied, the mode frequencies ω± exhibit an avoided crossing [Fig. 1(c)], identifying the corresponding modes as hybridized eigenmodes of two linearly coupled in-plane degrees of freedom." (p. 2; Fig. 1c; Fig. S4c)

**Internal evidence.** Fig. 1c shows both branches and fit; Fig. S4c shows the orthogonal mode axes rotating through the crossing, an independent observable.

**Literature.** Standard two-mode hybridization.

**Alternatives.** A mere crossing without coupling is excluded by the finite splitting and axis rotation.

**Standard practice.** P-5: two independent observables.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c; paper: Fig. S4c
- **Summary:** Frequencies and mode directions follow a coupled-mode model.

### A-04: Coupling rate g

**Check.** 2g = 1.02 kHz is below the 1.91 kHz splitting at the 37 µT bias, as required. The fit assumes smooth uncoupled frequencies whose form is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Summary:** Consistent with the plotted splitting and the mode frequencies used.

### A-05: Softening Duffing response with hysteresis

**Claim (verbatim).** "Figure 1(d) shows the resulting softening Duffing response, characterized by a bent resonance curve and hysteresis between upward and downward frequency sweeps." (p. 2; Fig. 1d)

**Internal evidence.** Fig. 1d: peak Ax ≈ 0.36 µm about 1.0 kHz below ω+, with jumps that differ by sweep direction. Fig. S5b shows the frequency falling with Ax².

**Literature.** Standard driven Duffing behaviour.

**Alternatives.** Heating shifts would not give this bistable shape as naturally; sweep-direction hysteresis supports nonlinearity.

**Standard practice.** P-8.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d; paper: Fig. S5b
- **Summary:** Bent resonance and hysteresis are shown directly.

### A-06: Duffing coefficient of the x-like mode

**Claim (verbatim).** "we extract an effective Duffing coefficient λx /(2π)2 = −1.5(3)×1022 Hz2 /m2" (p. 2; SI 3b; Fig. S5b)

**Internal evidence.** From Eq. (S.26), (ω_eff/ω)² = 1 + 3λx Ax²/(4ω²). Fig. S5b has slope ≈ −0.75 µm⁻² = −7.5×10¹¹ m⁻². So λx/(2π)² = slope × 4f²/3 = −7.5×10¹¹ × 4 × (1.644×10⁴ Hz)²/3 = −2.7×10²⁰ Hz²/m². Independent check with Fig. 1d and Eq. (S.25), δf = 3[λx/(2π)²]Ax²/(8f): δf = −1.0 kHz at Ax = 0.36 µm gives −3.4×10²⁰. The quoted −1.5×10²² would predict δf ≈ −44 kHz at that amplitude, larger than the mode frequency itself and unlike the measured ≈ −1 kHz. λx without division by (2π)² would be −1.1×10²², closer to the quoted number, so a 4π² convention error is a possible reading.

**Literature.** Eqs. (S.25)–(S.26) are the standard Duffing results.

**Alternatives.** An amplitude calibration error would need Ax wrong by about 7 times; Fig. 1d and S5b share that calibration, so it cannot be excluded from them, but it would then contradict the 494 nm readout scale in Fig. S3.

**Standard practice.** P-8, P-2.

**Strongest reading.** The mode is softening with a coefficient of order −3×10²⁰ Hz²/m² on the paper's amplitude scale.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S5b; paper: Fig. 1d; paper: Eqs. (S.25), (S.26)
- **Would settle it:** Recompute λx from the Fig. S5b fit and state the convention.
- **Summary:** The paper's own Fig. S5b and Fig. 1d give about −3e20 Hz²/m², roughly 55 times smaller.

### A-07: Duffing coefficient of the y-like mode

**Claim (verbatim).** "An analogous measurement of the predominantly y-like lower eigenmode yields the corresponding Duffing coefficient λy /(2π)2 = −0.5(1) × 1022 Hz2 /m2." (p. 2–3; SI 3b)

**Internal evidence.** No figure or amplitude data for the y mode. The value is obtained by 'the same analysis' as λx, which does not reproduce from Fig. S5b (A-06).

**Literature.** —

**Alternatives.** The y value may be correct if the error is specific to x; nothing shows it.

**Standard practice.** P-2, P-8.

**Strongest reading.** The y mode is stated to soften; the number is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI 3b
- **Would settle it:** Show the y-mode (ω_eff/ω)² against Ay² and recompute.
- **Summary:** No y-mode data are shown, and the same procedure gave an x value about 55 times too large.

### A-08: Cross-mode coupling coefficient g2

**Claim (verbatim).** "we extract the effective nonlinear coupling coefficient g2 /(2π)2 = −0.5(1) × 1022 Hz2 /m2 , which incorporates the mode hybridization." (SI 3d; Fig. S5d)

**Internal evidence.** Eq. (S.36): g2 = (δωy/δωduff) 3λx ωy/(2ωx) = 0.225 × 1.5 × (14.53/16.44) λx = 0.30 λx. With λx/(2π)² = −1.5×10²² this gives −0.45×10²², the quoted value; with the −2.7×10²⁰ that Fig. S5b gives it is −8×10¹⁹ Hz²/m². The slope 0.225 itself is measured and shown.

**Literature.** —

**Alternatives.** As for A-06.

**Standard practice.** P-8.

**Strongest reading.** Cross-mode pulling is observed with δω−/δω+ = 0.225; g2 is about −8×10¹⁹ Hz²/m² on the paper's amplitude scale.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (S.36); paper: Fig. S5b; paper: Fig. S5d
- **Would settle it:** Recompute g2 with a corrected λx.
- **Summary:** g2 is derived from λx through Eq. (S.36), so it inherits the factor of about 50.

### A-09: Cross-mode frequency pulling

**Check.** Fig. S5d shows δω− linear in δω+ with slope 0.225 for |Δ+|/2π < 600 Hz, which the text states as the range.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S5c,d
- **Summary:** Linear pulling of the undriven mode is shown.

### A-10: Displacement sensitivity and independent calibration

**Claim (verbatim).** "This value is consistent with the estimated displacement sensitivity from an independent calibration." (SI 1e)

**Internal evidence.** The shot-noise estimate (0.4 nm/√Hz at 1 Mcps) recomputes from Eq. (S.2): √(1.4×10⁵ nm²/10⁶ s⁻¹) = 0.37 nm/√Hz. The independent calibration is absent.

**Literature.** —

**Alternatives.** —

**Standard practice.** P-2: the amplitude scale underlies A-06 to A-08.

**Strongest reading.** The optical estimate alone.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI 1e
- **Would settle it:** Describe the independent calibration and give its value.
- **Summary:** The independent calibration is not shown or described.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03, A-05, A-06
- Registry changes made in this phase: none
