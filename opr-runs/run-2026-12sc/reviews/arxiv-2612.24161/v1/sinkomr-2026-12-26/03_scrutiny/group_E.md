# Scrutiny, group E: Frequency mixing

### E-01: Signal mixing

**Claim (verbatim).** "the same device operates as a signal mixer enabling frequency multiplication" (Abstract; conclusion)

**Internal evidence.** Fig. 4b shows the output following the input sine only while the heater square wave is low, and staying near ±10 µA otherwise: heater-controlled gating of a signal, which is a switching mixer. The spectrum (Fig. 4c) conflicts with those time traces (E-04), and its main lines are all odd multiples of the lowest one, so as drawn they do not separate mixing products from harmonics of a distorted input (P-18). No control with the heater drive off is shown (P-6).

**Literature.** Mixing in a shunted nanowire oscillator was reported earlier by a different mechanism [C-001].

**Alternatives.** Nonlinear distortion or capacitive feedthrough would add lines; gating is nonetheless visible in time.

**Standard practice.** State drive frequencies, use incommensurate ones, report conversion loss.

**Strongest reading.** A heater square wave gates a sinusoid carried by the nanowire. Frequency multiplication and product identification are not established. Use of the same physical device as in Figs. 2-3 is stated, not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Spectra at stated incommensurate frequencies, with heater-off control.
- **Summary:** Gating is visible; the spectral evidence for mixing products is flawed.

### E-02: Gated output

**Check.** Fig. 4b shows the measured current following the sine in the heater-low windows, with a smaller residual elsewhere. The residual is larger than 'ripples' suggests (≈±10 µA against peaks of ≈±35 µA), but the description holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the time traces.

### E-03: Product-frequency formula

**Check.** The formula holds for a 50 % duty square wave. The square wave drawn in Fig. 4b is high for about 75 % of each period, which has even harmonics and a mean value, so terms at fs and fs ± 2f□ are also expected (P-12). With fs half of f□, as here, these fall on the same frequencies as the odd-harmonic products, so no new lines appear in this setting. A caveat or general formula is needed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6; Fig. 4b
- **Would settle it:** The duty cycle used for the theoretical spectrum.
- **Summary:** Odd-only harmonics requires 50 % duty, which Fig. 4b does not have.

### E-04: Spectrum of the mixed signal

**Claim (verbatim).** "This can also be seen in the Fourier Transform of the signal in Fig. 4c." (p. 6; Fig. 4c)

**Internal evidence.** In Fig. 4b the sine repeats every ≈200 ns (fs ≈ 5 MHz) and the square wave every ≈100 ns (f□ ≈ 10 MHz); the output repeats every ≈200 ns. Its spectrum can have lines only at multiples of 5 MHz, with |fs ± f□| = 5 and 15 MHz. Fig. 4c shows lines at 10, 30, 50, 70 and 90 MHz and none at 5 or 15 MHz: every frequency is twice what panel b allows. The labels fit fs = 10, f□ = 20 MHz. The frequencies are never stated in the text. One of the two axes, or the pairing of the panels, is wrong (P-12, P-18).

**Literature.** Not needed.

**Alternatives.** The dashed theory curve has the same line positions, so a common factor-of-two slip in the time or frequency axis would explain both; the mixing would then survive with relabelled axes. Panel c could also come from a different run; the caption and text present it as the transform of the signal.

**Standard practice.** State drive frequencies and transform the plotted record.

**Strongest reading.** A spectrum with odd-multiple lines was obtained, but it is not the transform of the traces shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b; Fig. 4c
- **Would settle it:** Raw record and drive settings for both panels.
- **Summary:** Line frequencies are twice those allowed by the time traces.

### E-05: Delta-sigma analogy

**Check.** A rate that follows the input (Fig. 3a, 3c) is pulse-density encoding; the paper states that there is no feedback or noise shaping. As a descriptive analogy it holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Accurate description with its limits stated.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
