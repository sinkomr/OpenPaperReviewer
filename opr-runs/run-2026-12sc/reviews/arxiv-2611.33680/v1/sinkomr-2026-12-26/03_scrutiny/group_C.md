# Group C: Remote in situ measurement and calibration

### C-01: Input-port reflection from on/off-resonance powers

**Claim (verbatim).** "|Γin| = √(𝑃pm / 𝑃pm^off)" (Eq. 5-6, p. 4)

**Internal evidence.** Algebra of Eqs. 5-6 is correct if on- and off-resonance paths differ only by |Γ|. The measured signal also contains leakage through the circulator and re-reflections, which add coherently with the cavity reflection. With leakage amplitude e relative to the reflected signal, |Γ_meas| = |Γ+e|/|1+e|. For e = 0.1 (20 dB, no line loss) a truly matched port (β = 1) reads β between 0.80 and 1.25 (derivation in Topic 2).

**Literature.** Holzbauer et al. show directivity and circulator re-reflection bias RF-power Q0 measurements [C-003].

**Alternatives.** High isolation (≥40 dB above line loss) would make the term about 1 %; no part data are given.

**Standard practice.** State isolation and directivity and propagate them (P-9).

**Strongest reading.** A scalar estimate of |Γin| subject to unquantified systematics.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 5-6; C-003
- **Would settle it:** Measure Γ with a short, open and matched load at the cold end, or publish the leakage budget.
- **Summary:** Correct for ideal components; circulator leakage and mismatch terms are omitted.

### C-02: Coupling from reflection magnitude

**Claim (verbatim).** "(1 + |Γin|)/(1 − |Γin|) … > 1 for the overcoupling … (1 − |Γin|)/(1 + |Γin|) … < 1 for the undercoupling" (Eq. 7, p. 4)

**Internal evidence.** Both expressions are the standard ones. The magnitude |Γ| alone cannot tell which applies, and the paper gives no procedure.

**Literature.** Powers: the operator must determine the coupling state, typically from the reflected-power transient [C-001].

**Standard practice.** State the discriminator, such as the reflected-pulse shape or VNA phase (P-10).

**Strongest reading.** β* follows from |Γ| once the coupling state is known.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 7; C-001
- **Would settle it:** Describe the discrimination step.
- **Summary:** The two branches are correct, but no method to choose between them is given.

### C-03: Equal gain and attenuation on and off resonance

**Check.** Cable and amplifier response changes little over a detuning of many cavity bandwidths; Powers uses a detuning of 10–20 kHz for the same purpose [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** A sound assumption for a nearby detuned point; standard detuned calibration.

### C-04: Circulator enables remote output reflection

**Claim (verbatim).** "This design now allows remote in situ |Γout| measurement without disconnecting, connecting, or reconnecting the relevant components." (Sec. 2.2, p. 4; Fig. 1)

**Internal evidence.** Fig. 1 shows a source path through a variable attenuator and circulator to the output port and back to a power meter, so the RF topology exists. No |Γout| value, calibration load test or comparison is reported, and the OP/CAL selector in Fig. 2 is a front-panel toggle. Accuracy matters for a weak port: β = (1−Γ)/(1+Γ), so a 0.01 dB power-ratio error gives ±6 % at β_out = 0.01 and ±58 % at 0.001.

**Literature.** A circulator and power meter for two-way cable loss inside a cryostat is in Powers [C-001].

**Alternatives.** Stable leakage largely cancels for a weak port (Topic 2), so the method can work; uncorrelated power errors do not cancel.

**Standard practice.** One demonstration on a known termination or resonator, against an independent VNA value (P-3, P-11).

**Strongest reading.** A hardware path for remote output-port reflection measurement has been built.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1, Fig. 2, Sec. 2.2; C-001
- **Would settle it:** |Γout| of a known load measured through the installed path and compared with a VNA.
- **Summary:** The topology gives a path for the measurement; no measurement or validation is shown.

### C-05: Value of measuring β_out in situ

**Claim (verbatim).** "The resulting 𝛽*out value is crucial for correctly estimating 𝛽out and, subsequently, 𝑄0 in conduction-cooling systems" (Sec. 2.2, p. 4)

**Internal evidence.** From Eq. 1, δQ0/Q0 = δβ_out/(1+β_in+β_out). With β_in ≈ 1 and β_out = 0.01, even a 50 % error in β_out moves Q0 by 0.25 %. It does enter Qout = Q0/β_out and hence Eacc as ½ δβ_out/β_out.

**Literature.** Established practice obtains the probe Q from a decay measurement [C-001, C-002].

**Standard practice.** Compare with the decay-method probe Q.

**Strongest reading.** β_out is needed for Qout; Q0 is insensitive to it when the pickup is weak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1, Eq. 2; C-001
- **Would settle it:** An uncertainty budget for Q0 and Eacc.
- **Summary:** For a weak pickup, β_out matters strongly for Qout and Eacc but hardly for Q0.

### C-06: Calibration by matching the variable attenuator

**Claim (verbatim).** "By adjusting 𝐿var to match 𝐿hot, we can obtain 𝑃out from the relation 𝑃out = 𝑃out^uncal |Γout| √(𝑃sg/𝑃pm)" (Sec. 2.3, Eq. 9-10, p. 5)

**Internal evidence.** Eq. 9 with Lvar = Lhot gives Psg/Ppm·|Γ|² = (Lcold Ltocirc Lhot)², so Eq. 10 follows. But Lhot (circulator to power meter, through a filter and couplers) must be known to set Lvar, and the paper does not say how it is measured; a single round-trip reading fixes only Lcold²Ltocirc²·Lvar·Lhot. Note also that substituting Eq. 6 (for the output port) into Eq. 10 cancels |Γout|: Pout = Puncal √(Psg/Ppm^off). The variable attenuator in Fig. 2 appears as a front-panel knob.

**Literature.** Powers measures the one-way loss of the accessible section separately and the two-way loss of the in-cryostat cable, then adds half of each [C-001].

**Alternatives.** Lhot may have been measured on the bench once; it is not reported.

**Standard practice.** Describe the Lhot measurement and verify Pout against an independent calibration (P-11).

**Strongest reading.** The algebra is right if Lhot is known independently.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 8-10, Fig. 1; C-001
- **Would settle it:** The Lhot procedure and one Pout calibration compared with a direct cable-loss measurement.
- **Summary:** No way of knowing L_hot is given, and no calibration result or check is shown.

### C-07: What the in situ output calibration calibrates

**Claim (verbatim).** "in situ 𝑃out measurements in conduction-cooling systems are particularly necessary and desirable because they effectively correspond to in situ 𝐿cold calibrations" (Sec. 2.3, p. 5)

**Internal evidence.** The reflected signal passes Lvar, Ltocirc, Lcold twice, Ltocirc and Lhot, so it isolates Lcold only with the other factors known and fixed. Changes in the round trip do then track changes in Lcold, assuming forward and reverse losses are equal. No size of drift is given.

**Literature.** Single-ended calibration of the in-cryostat section is standard [C-001, C-009].

**Strongest reading.** Repeated round-trip readings can monitor in-cryostat cable loss.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 8-9; C-001
- **Would settle it:** A logged round-trip loss against cryostat temperature.
- **Summary:** A round-trip reading tracks changes in Lcold only if the other losses are stable or known.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06
- Registry changes made in this phase: none
