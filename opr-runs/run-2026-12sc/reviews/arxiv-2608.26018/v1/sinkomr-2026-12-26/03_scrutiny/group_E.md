# Group E scrutiny

### E-01: Rabi oscillation form

**Check.** Fig. 4a: data follow the cos(π(A/Aπ)²) fit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fit follows the data.

### E-02: gain does not affect the g-f transition

**Claim (verbatim).** "…the Rabi oscillation amplitude and period remain the same, showing that the engineered gain does not affect the |g⟩ - |f⟩ transition." (p.29)

**Internal evidence.** Fig. S6b: traces overlap. But the pump Stark-shifts the transmon: Fig. 2b and Fig. S5 show the shift, and at 133 kHz the g-f shift is 4ggain/λ ≈ 7 MHz (λ = 0.0765 from χ and α). The sequences label the drive ωa − α/2. Overlapping traces with 120 ns pulses imply the drive was retuned, which is not stated.

**Literature.** Not needed.

**Alternatives.** The overlap reflects a compensated shift.

**Standard practice.** P-14.

**Strongest reading.** With whatever drive settings were used, the Rabi response is the same at all gains; the pump does shift the transition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5, Fig. S6, p.13
- **Would settle it:** State the drive frequency used at each ggain.
- **Summary:** The pump shifts g-f by megahertz; the compensation is not described.

### E-03: gate fidelity at 133 kHz

**Claim (verbatim).** "we measure F = 99.58 ± 0.01 % at ggain /2π = 133 kHz" (p.5)

**Internal evidence.** Fig. 4c gives one fidelity per gain. No decay curves, number of random sequences, sequence lengths, Clifford decomposition, or statement whether F is per Clifford or per pulse, in the main text or SI.

**Literature.** Randomized benchmarking infers the error from the fitted decay of the sequence fidelity [C-006].

**Alternatives.** Leakage and drive retuning can affect the decay shape; no data let a reader check.

**Standard practice.** P-26. The protocol is needed to interpret the number.

**Strongest reading.** An RB figure of about 99.6 % with a fall of about 0.17 points as gain rises.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-006
- **Would settle it:** Publish decay curves and the protocol.
- **Summary:** The value is shown, but its definition and decay data are not.

### E-04: lower bound on coherence-limited fidelity

**Claim (verbatim).** "Therefore, the numbers reported here are lower bounds of the coherence-limited fidelities." (p.5)

**Internal evidence.** No coherence limit is computed. Reviewer estimate, t/(3T2) with t = 120 ns: 0.53 % error with the averaged T2 = 7.49 µs, already more than the 0.42 % measured, and 0.17 % with 22.9 µs. The estimate is only indicative, since it depends on the pulse count per Clifford.

**Literature.** Not needed.

**Alternatives.** Which coherence time applies to RB is not settled.

**Standard practice.** P-26.

**Strongest reading.** Better calibration would probably raise F.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5, Table I
- **Would settle it:** Simulate the RB error from the measured noise.
- **Summary:** No coherence limit is calculated.

### E-05: compatible with high-fidelity operations

**Claim (verbatim).** "we show that this qubit is compatible with fast, high-fidelity operations." (Abstract)

**Internal evidence.** Fig. 4c: F stays above 99.55 % with 120 ns pulses up to 192 kHz; the error grows from about 0.27 % to 0.44 %.

**Literature.** Fidelity method as in [C-006].

**Alternatives.** An RB definition per Clifford or per pulse changes the number somewhat, not the conclusion.

**Standard practice.** P-26: protocol missing, see E-03.

**Strongest reading.** The claim as written, at the level of about 99.5 %.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** Single-qubit fidelity stays near 99.6 % with the gain on.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
