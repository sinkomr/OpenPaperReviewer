# Scrutiny, group E: Microwave loss

### E-01: High-power quality factors

**Check.** The highest-power points give 4.8 and 7.47. Q is still rising with power, so these are values at the maximum drive, not TLS-saturated values; the qubit-chip mean includes one point that drops to about 4 ×10⁶.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Reproduced from the highest-power points.

### E-02: Single-photon quality factors

**Claim (verbatim).** "Single-photon microwave characterization yields internal quality factors of Qint = (1.93 ± 0.40) × 106 for resonators on the qubit chip and Qint = (0.90 ± 0.11) × 106 for the control chip" (Sec. VI; Sec. V; Fig. 3)

**Internal evidence.** The lowest-power points give 0.90 ± 0.11 (four) and 1.93 ± 0.40 (six), population standard deviations. They sit near n ≈ 0.1, below one photon.

**Literature.** McRae describes single-photon power sweeps as the relevant regime for qubits [C-009].

**Alternatives.** Qi much above Qc (5×10⁵) makes circle fits sensitive to line mismatch; the consistency of ten resonators argues against a large error.

**Standard practice.** Fit uncertainties are said to be below marker size; systematic ones are not discussed.

**Strongest reading.** As stated, for one module.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Reproduced from the lowest-power points of Fig. 3.

### E-03: Agreement with thick-indium literature

**Check.** Norris reports ≈1×10⁶ for 10 µm wide resonators in its indium process [C-002]. Wang [8] was not opened [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Norris reports about 1×10⁶ at 10 µm width.

### E-04: Qubit-chip environment has lower loss

**Claim (verbatim).** "the higher Qint of the qubit-chip resonators over the full measured photon-number range indicates that the qubit-chip process yields a lower microwave-loss environment than the control-chip process." (Sec. V)

**Internal evidence.** At the lowest power the two sets do not overlap (≥1.2 against ≤1.06 ×10⁶). At the highest powers they overlap.

**Literature.** None needed.

**Alternatives.** Coupling to a feedline on the other chip for the qubit-chip set, or one pair of wafers being better than the other.

**Standard practice.** One module; more wafers would separate process from wafer.

**Strongest reading.** On this module, resonators on the qubit chip have lower low-power loss.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** At low power all six qubit-chip resonators exceed all four control-chip ones.

### E-05: Cause of the difference

**Claim (verbatim).** "These measurement results support the conclusion that the higher internal quality factor results from the absence of additional fabrication steps on the qubit chip, such as the patterning of resist-based spacers and the deposition of a thick indium layer." (Sec. V)

**Internal evidence.** The wafers differ in spacer lithography, an added oxidation and BOE, hard bakes, thick resist, hot stripper, thick indium, and are separate Nb depositions (two Tc values, App. D).

**Alternatives.** Wafer-to-wafer niobium or interface variation.

**Standard practice.** Split-wafer control with one step added at a time.

**Strongest reading.** The pattern is consistent with extra processing adding loss.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V, App. A
- **Would settle it:** Resonators from one wafer split before the control-chip steps.
- **Summary:** Several differences between the two wafers change together.

### E-06: Reference resonators

**Check.** 0.97 ± 0.22 against 0.90 ± 0.11. The reference data are not plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. V
- **Summary:** Overlaps 0.90 ± 0.11.

### E-07: Three-parameter loss fit

**Claim (verbatim).** "The least-squares fit yields δcontrol = (9.19 ± 2.76) × 10−7, δqubit = (3.01 ± 2.19) × 10−7 and δIn = (0.54 ± 0.42) × 10−7, with R2 = 0.68." (Sec. V, Eq. (1), Fig. 3d,e)

**Internal evidence.** The x values are not printed. Solving the plotted model curve for x gives 0.19, 0.79, 0.38, 0.67, 0.47, 0.61; refitting the Fig. 3d points with these returns 9.19, 3.30, 0.52 (±2.7, 2.1, 0.42) ×10⁻⁷ and R² = 0.68, matching within reading error.

**Literature.** The loss-versus-element-count regression follows Bruckmoser et al. [C-010].

**Alternatives.** Resonator-to-resonator scatter, which the paper names.

**Standard practice.** Print x for each resonator.

**Strongest reading.** The fit values are as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** Reproduced by refitting values read from Fig. 3d.

### E-08: Loss bound per transition

**Claim (verbatim).** "within 1σ, the indium loss tangent is bounded by δIn < 1 × 10−7 per indium transition." (Sec. V; Sec. VI)

**Internal evidence.** 0.54 + 0.42 = 0.96 ×10⁻⁷. With three degrees of freedom a one-sided 95 % limit is 0.54 + 2.35×0.42 = 1.5 and a two-sided 95 % upper end is 1.9 ×10⁻⁷. Leaving one resonator out of the reviewer's refit moves δIn between 0.15 (without nc = 5) and 1.15 ×10⁻⁷ (without nc = 2). Sec. VI repeats the bound without the 1σ qualifier.

**Literature.** None needed.

**Alternatives.** δIn is also consistent with zero at about 1.3σ.

**Standard practice.** Quote a 95 % limit.

**Strongest reading.** δIn is of order 10⁻⁷ or below, with a 95 % upper limit near 2×10⁻⁷.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V fit errors
- **Would settle it:** More resonators per nc, or resonators with larger nc.
- **Summary:** A 1σ figure; the 95 % limit is about 1.5-1.9×10⁻⁷ and rests on leverage points.

### E-09: Low-loss interconnects

**Claim (verbatim).** "Using electrical and microwave measurements, we demonstrate low-resistance and low-loss indium interconnects" (Abstract)

**Internal evidence.** Even nc = 6 has Qint ≈ 1.1×10⁶ at low power, as high as the reference resonators (0.97×10⁶). This bounds the added loss without the fit.

**Literature.** Rosenberg found bump interconnects adding series resistance with a normal-metal underbump layer [C-003]; this design has none.

**Alternatives.** Part of each transition resonator lies on the lower-loss qubit chip, which offsets some added loss; the fit accounts for this.

**Standard practice.** Adequate for the qualitative statement.

**Strongest reading.** As stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c-e
- **Summary:** Six transitions still give Q near 10⁶, like the control-chip references.

### E-10: Loss dominated by the control chip

**Claim (verbatim).** "This comparison indicates that the measured loss is dominated by the control-chip microwave environment rather than by the indium transitions." (Sec. V)

**Internal evidence.** At nc = 6 the central transition loss is 6×0.54 = 3.2 ×10⁻⁷ of about 9-10 ×10⁻⁷, a minority; at the 95 % limit it could be most of it. The "order of magnitude" comparison is per single transition.

**Alternatives.** Fit degeneracy between the three terms.

**Standard practice.** Propagate to the total at each nc.

**Strongest reading.** One transition adds little compared with the control-chip loss.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V fit values
- **Would settle it:** A 95 % bound on nc·δIn.
- **Summary:** True per transition and at central values; at large nc the data allow a comparable share.

## Group E summary

- Verdicts: 7 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
