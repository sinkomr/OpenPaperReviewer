# Group A: Device and normal state

### A-01: Gate-defined QPC with one superconducting electrode

**Check.** Fig. 1b gives the geometry; Fig. 1c,d show quantized conductance; Fig. 2c,d show gap features that vanish with field. One device is shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Quantized plateaus and field-suppressible gap features establish the device.

### A-02: Parallel resistance of 5 kΩ

**Claim (verbatim).** "pinch-off is not achieved in this device, and a residual conductance corresponding to a parallel resistance of approximately R∥ = 5 kΩ remains." (p. 2)

**Internal evidence.** No raw trace is shown; Figs. 1c and 2 are already corrected. The value conflicts with two other parts of the paper. (i) The model triangles of Fig. 3 require G = N·4e²/h + G0 with G0 ≈ 385 µS (R ≈ 2.6 kΩ), not 200 µS (calculation in D-03). (ii) Calculation: at V_CG = 11 V, the current-biased switching current is about 822 nA (Fig. 3) and the QPC-only switching current in Fig. 4a is about 567 nA at V_sd ≈ 525 µV; the difference, 255 nA, divided by 525 µV is 485 µS (≈ 2.1 kΩ). Estimate (ii) assumes that the series drop is negligible and that both measurements switch at the same point; neither is stated.

**Literature.** Overweg et al. subtract a stated series resistance of 150 Ω for a similar device family [C-011].

**Alternatives.** The parallel path may differ between cooldowns, between voltage and current bias, or the correction may involve a series resistance that is not stated. Any of these would reconcile the numbers; none is described.

**Standard practice.** The raw two- or four-terminal conductance and the series value are normally given (P-12, P-13, P-19).

**Strongest reading.** A residual parallel path of a few kΩ exists.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2; Fig. 3; Fig. 4a
- **Would settle it:** the uncorrected G(V_CG) with the series and parallel values, and the G used for Fig. 3.
- **Summary:** The value is shown only in a missing supplement and conflicts with Figs. 3 and 4a.

### A-03: Plateaus close to 4Ne²/h at 1.7 K

**Check.** Fig. 1c reads 3.5, 6.8, 11.2, 15.4, 19.1, 23.7, 28 e²/h (±0.3) against 4, 8, …, 28: within 15 % at the lowest steps and 5 % higher up. Fourfold steps have precedent in bilayer-graphene split-gate devices [C-011]. The values depend on the corrections of p. 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c; C-011
- **Summary:** Plateaus sit close to the fourfold values after the stated correction.

### A-04: Ballistic operation

**Check.** The transconductance lines in Fig. 1d run continuously from B = 0 to the quantum Hall regime and split in pairs, as expected for one-dimensional subbands. This supports ballistic transport through the constriction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Subbands are resolved down to zero field.

## Group A summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
