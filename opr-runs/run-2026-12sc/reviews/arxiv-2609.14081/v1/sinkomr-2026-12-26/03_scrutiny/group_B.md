# Group B: Purcell-limited T1

### B-01: measured T1 near 35 µs

**Check.** Fig. 3 points lie mostly between about 10 and 80 µs, consistent with the Table I median of 34.2 µs over 4.4–5.6 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: Table I
- **Summary:** Fig. 3 scatter is consistent with the quoted 34.2 µs median.

### B-02: extracted T1,P agrees with simulation

**Check.** In Fig. 3 the orange points track the simulation from 4.25 to 5.63 GHz over about five decades, including both notches, with gaps at the peaks. No residuals or uncertainties are given. The agreement itself argues against large frequency-dependent errors in the drive power.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Points follow the simulated curve from about 1 µs to above 100 ms with one power calibration.

### B-03: one-point power calibration

**Claim (verbatim).** "The drive power P is then obtained from Eq. 3. Subsequently, we measure the Rabi strength through the readout port over a frequency range above the reset mode and extract the corresponding T1,P values." (Sec. III, Eq. (3))

**Internal evidence.** P is fixed at 4.22 GHz and applied from 4.25 to 5.63 GHz. The variation of the drive line with frequency is not reported. The drive passes attenuators, a filter and circulator (Fig. 5).

**Literature.** Sunada et al. use the same Γ = Ω²ħω/4P and state that they checked the wiring attenuation varied by under 0.6 dB over their range [C-001].

**Alternatives.** Frequency-dependent line transmission or reflections would scale T1,P in proportion to the error in P: 3 dB gives a factor of 2.

**Standard practice.** A measured or bounded transfer function (P-10).

**Strongest reading.** T1,P is correct up to the unmeasured variation of the line; near 5.0 GHz the 1 ms margin is above a factor of 10.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, Eq. (3); C-001
- **Would settle it:** Room-temperature or in-situ (Stark-shift) measurement of the drive line between 4.2 and 5.65 GHz.
- **Summary:** The method is established, but the frequency independence of the delivered power is assumed and not shown.

### B-04: 1 ms over 1.2 GHz, experimentally

**Claim (verbatim).** "We experimentally demonstrate Purcell-limited relaxation times exceeding 1 ms across a 1.2 GHz bandwidth" (Abstract; Sec. III "4.7–5.9 GHz"; Sec. V)

**Internal evidence.** The extracted T1,P crosses 1 ms at 4.71 ± 0.03 GHz and stops at 5.63 ± 0.02 GHz (about 3 ms), read from Fig. 3 at 400 dpi. The qubit's maximum frequency is 5.664 GHz (Table I), so Q1 cannot be tuned above it. The span 4.71–5.63 GHz is 0.92 ± 0.04 GHz. The simulation crosses 1 ms at about 5.85 GHz, so 1.2 GHz is the simulated width.

**Literature.** None needed.

**Alternatives.** The simulation may well be right above 5.66 GHz, since it matches the data below; that is a prediction, not a demonstration.

**Standard practice.** State measured and simulated ranges separately (P-7).

**Strongest reading.** The Purcell limit extracted for Q1 exceeds 1 ms over about 0.9 GHz; simulation extends this to about 1.15–1.2 GHz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: Table I
- **Would settle it:** Extraction with a qubit whose maximum frequency is above 5.9 GHz, or wording the 1.2 GHz as simulated.
- **Summary:** Extracted data exceed 1 ms from about 4.71 to 5.63 GHz; the rest of the 1.2 GHz is simulation.

### B-05: multiplexed readout bandwidth

**Claim (verbatim).** "supporting multiplexed readout with a bandwidth exceeding 300 MHz" (Sec. I)

**Internal evidence.** Fig. 1(c) shows several resonator dips inside the 7.1–7.4 GHz part of the passband. All qubit data are for Q1; no simultaneous readout or readout crosstalk is reported.

**Literature.** None.

**Alternatives.** Crosstalk between resonators on a shared filter could limit multiplexing.

**Standard practice.** Simultaneous readout with an assignment matrix (P-7).

**Strongest reading.** The passband is wide enough to hold several readout resonators.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c); paper: Sec. III, first paragraph
- **Would settle it:** Simultaneous single-shot readout of several qubits.
- **Summary:** Several resonator dips sit in the passband, but only one qubit is read out.

### B-06: oscillation period and its cause

**Claim (verbatim).** "The oscillatory features exhibit a common modulation period of approximately 110 MHz for both ΩR /2π and T1 . Notably, this periodicity coincides with the free spectral range of a standing wave along the 90-cm-long coaxial drive line" (App. C, Fig. 8)

**Internal evidence.** Rabi maxima in Fig. 8 are at about 4.655, 4.785, 4.905, 5.03, 5.155, 5.28, 5.41 and 5.525 GHz: (5.525 − 4.655)/7 = 124 MHz (reading uncertainty about 2 MHz). A 0.90 m line with εr = 2.1 (assumed PTFE) has c/(2L√εr) = 115 MHz, so the standing-wave reading survives for a length near 0.83 m.

**Literature.** Ref. [40] (preprint) reports circuit-admittance predictions of T1 and no Rabi-drive measurement, so it does not by itself show the drive–T1 anticorrelation it is cited for [C-006].

**Alternatives.** Another reflection pair of similar length.

**Standard practice.** Fit the period.

**Strongest reading.** T1 and drive strength oscillate in antiphase with a period near 124 MHz, consistent with a standing wave on a line of roughly this length.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8; C-006
- **Would settle it:** Fit of the period and a measurement with the infrared filter moved or replaced.
- **Summary:** The plotted period is about 124 MHz, not 110 MHz; the anticorrelation is visible.

### B-07: T1 limited by the drive line

**Claim (verbatim).** "These results indicate that the intrinsic T1 of this sample is limited by the drive-line-induced loss." (App. C)

**Internal evidence.** Reading Fig. 8, T1 ≈ 70 µs at Ω/2π ≈ 29 MHz (4.72 GHz) and ≈ 30 µs at ≈ 53 MHz (4.79 GHz), each ±20 %. With 1/T1 = Γ0 + kΩ² this gives Γ0 ≈ 0.006 µs⁻¹ against 0.014 µs⁻¹ total at the drive minimum: line loss is about half the rate there and more at the maxima.

**Literature.** None.

**Alternatives.** Dielectric or two-level-system loss makes up the frequency-independent part.

**Standard practice.** Remove or weaken the line coupling and remeasure (P-5).

**Strongest reading.** Drive-line loss causes the oscillating part of 1/T1, comparable with or larger than the rest.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** T1 with weaker XY coupling.
- **Summary:** The drive line explains the modulation and part of the loss, not the whole rate.

## Group B summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
