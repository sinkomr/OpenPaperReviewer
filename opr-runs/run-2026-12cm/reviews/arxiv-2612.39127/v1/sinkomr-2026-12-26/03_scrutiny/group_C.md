# Phase 3: Group C

### C-01: Time-domain measurement by IQ mixing

**Claim (verbatim).** "We show the time-domain measurements of the spontaneous mode using an IQ-mixing technique" (Abstract)

**Internal evidence.** Fig. 2a gives the circuit; Fig. 2b-d and Fig. 3 show records; the inset shows I and Q about 90° apart at the stated 1 MHz.

**Literature.** IQ imbalance affects sideband separation and needs calibration [C-002].

**Alternatives.** Feedthrough of the pump is addressed by filtering (C-03).

**Standard practice.** No imbalance or offset calibration is described (P-10); it affects amplitude and phase ripple at the percent-to-tens-of-percent level depending on the mixer, not the existence of the measurement.

**Strongest reading.** The mode is followed in the time domain.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3
- **Summary:** The records are shown.

### C-02: Phase formula

**Claim (verbatim).** "…𝜑(𝑡) = 𝜃(𝑡) − ΔIF𝑡 , where 𝜃(𝑡) = tan⁻¹[𝐼(𝑡)/𝑄(𝑡)]" (Sec. III)

**Internal evidence.** *Calculation.* With ΔIF in Hz the subtracted term must be 2πΔIF t. With I = r cos θ and Q = r sin θ, θ = atan2(Q, I); tan⁻¹(I/Q) is 90° − θ, which reverses the sign of the phase, and a two-quadrant arctangent cannot unwrap. The I/Q sign convention of the mixer is not stated, so the order may be intentional.

**Literature.** Not applicable.

**Alternatives.** Notation slip; the plotted φ(t) is bounded and smooth, as a correct computation would give.

**Standard practice.** State the convention (P-4).

**Strongest reading.** The method is standard demodulation, written loosely.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** Give φ = atan2(Q, I) − 2πΔIF t with the sign convention.
- **Summary:** The formula omits 2π and leaves the convention unclear.

### C-03: Pump removed by scope bandwidth limit

**Claim (verbatim).** "The pump signal … will be filtered by the oscilloscope by setting a low bandwidth." (Sec. III)

**Internal evidence.** Neither the bandwidth setting nor the sample rate is given, and no pump-only or LO-off record is shown. *Calculation:* the pump IF is |7.08 − 7.2493| GHz = 169 MHz and the pump output is about 5-7 dB stronger than the mode.

**Literature.** No source needed.

**Alternatives.** *Speculation:* a 1000 µs record on an instrument with of order 10⁴ points implies about 10 MS/s (an assumption about the record length, not stated in the paper); 169.3 MHz would then alias to about 0.7 MHz, near the 1 MHz signal. A 20 MHz single-pole limit would suppress it only about 18 dB; a steeper or lower filter would remove it.

**Standard practice.** Verify with the spontaneous mode absent (below threshold) or with an analog low-pass filter (P-4, P-11).

**Strongest reading.** Residual pump may be negligible; it has not been shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 2
- **Would settle it:** State sample rate and analog bandwidth, or show the IF spectrum.
- **Summary:** The filtering is asserted, not checked.

### C-04: High-frequency amplitude noise of the mode

**Claim (verbatim).** "The spontaneous mode has a high-frequency amplitude noise…" (Sec. III)

**Internal evidence.** Fig. 2c shows r(t) fluctuating by several mV about 16.5 mV. Sec. IV then says the fluctuation mainly comes from the equipment (D-10), and the pre-pulse floor in Fig. 3 is of similar size.

**Literature.** Not applicable.

**Alternatives.** Scope and mixer noise, or aliased pump (C-03), give the same trace.

**Standard practice.** A record with the pump off at the same settings (P-3).

**Strongest reading.** The measured r(t) is noisy; how much belongs to the mode is not separated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. 3c, Sec. IV
- **Would settle it:** Subtract a measured instrument-noise record.
- **Summary:** The paper later attributes the noise to the equipment.

### C-05: Cause of phase noise and drift

**Claim (verbatim).** "This is mainly due to the environmental change, such as mechanical vibration, and magnetic field drift." (Sec. III)

**Internal evidence.** Fig. 2d shows slow wander of about ±40° over hundreds of µs. No vibration, field or temperature measurement is offered.

**Literature.** [14] states the mode's phase is independent of the pump and attributes its linewidth to thermal noise [C-001] (preprint version), which is an intrinsic cause not discussed here.

**Alternatives.** Free phase diffusion of a self-sustained oscillator; relative drift of two signal generators (a shared reference is not mentioned); environmental field noise.

**Standard practice.** Lock the generators to one reference and compare with a CW tone through the same chain (P-3, P-13).

**Strongest reading.** The phase wanders; the cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-001
- **Would settle it:** Repeat with a shared 10 MHz reference and a reference-tone record.
- **Summary:** No test distinguishes environment from oscillator or generator drift.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
