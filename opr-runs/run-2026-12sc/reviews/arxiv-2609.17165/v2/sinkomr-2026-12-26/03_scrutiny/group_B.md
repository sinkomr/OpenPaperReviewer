# Group B scrutiny: Gain and noise, voltage standard off and on

### B-01: Baseline with the JVS off

**Check.** Read from Fig. 2(c): peak 12.4 ± 0.3 dB, −3 dB width 81 MHz, noise 1.36–1.62 photons within ±15 MHz. No uncertainties are given. The off-resonance noise (about 0.6 photons at about 3.5 dB gain) agrees with the 1 − 1/G expected for a quantum-limited amplifier (0.55), a useful check on the calibration.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c)
- **Summary:** Read values are 12.4 dB, 81 MHz and 1.4–1.6 photons.

### B-02: JVS locks the Josephson frequency

**Claim (verbatim).** "Across the first Shapiro step–spanning approximately 11.95 GHz to 12.05 GHz–the signal frequency corresponding to the gain maximum becomes independent of the applied voltage fdc, indicating that the JVS rigidly locks the Josephson frequency to fJVS." (p. 3; Fig. 2(b))

**Internal evidence.** Fig. 2(a) shows the ridge at fS ≈ fdc/2; Fig. 2(b) shows it pinned near 6 GHz around fdc = 12 GHz. The on/off comparison is a direct control (P-6).

**Literature.** Standard Shapiro-step locking.

**Alternatives.** RF heating or leakage would not pin the ridge to fJVS/2 while leaving it free outside the window.

**Standard practice.** A dc I–V of the integrated JVS would show the step directly; it is shown only for the standalone device. Optional for this claim.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a,b)
- **Summary:** With the tone off the gain ridge follows fdc/2; with it on the ridge is pinned at 6 GHz over the step.

### B-03: No degenerate feature without the JVS

**Claim (verbatim).** "no particular feature signalling phase-dependent amplification is observed at exact degeneracy fS = fdc/2. This is expected when the phase ϕdc is sufficiently noisy to drift by more than 2π during the measurement time" (p. 2–3; S4 A)

**Internal evidence.** Fig. 2(c) has no feature at degeneracy. S4 A: a ≥ 5 MHz frequency spread gives a correlation time about 30 ns, 1000 times shorter than the 32.8 µs window (recomputed: 1/(2π·5 MHz) = 32 ns).

**Literature.** Earlier ICTA work reports bias-noise-limited linewidths of a few to tens of MHz [C-002].

**Alternatives.** Insufficient frequency resolution would also hide a narrow feature; the same setup resolves it with the JVS on.

**Standard practice.** A measured Josephson linewidth on this chip would confirm the number; optional.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); S4 A
- **Summary:** Phase averaging follows from the model; the linewidth value used is asserted but plausible against C-002.

### B-04: 14 dB more gain

**Claim (verbatim).** "The resulting low-phase-noise architecture yields a 14-dB enhancement in averaged gain" (Abstract; p. 3; Fig. 2(c,d))

**Internal evidence.** Read: 12.4 dB with the JVS off, 27.4 dB (average of 10 traces) with it on, both ± 0.3 dB, at the same nominal Ic. The difference, 15 dB read or 14 dB from the stated values, matches. The comparison holds only near degeneracy and at a narrower bandwidth (about 15 MHz against 80 MHz), which the paper states through the gain–bandwidth trade-off.

**Literature.** Voltage noise is known to reduce ICTA gain [C-002]; unstabilised ICTAs have reached about 20 dB with low-noise bias [C-002], so the gain of 27 dB is relative to this chip's own baseline.

**Alternatives.** (1) Phase-sensitive averaging: by Eq. S16, the phase average of |g|² is cosh 2r, against cosh² r for the phase-preserving gain, a factor 2 (3 dB) at large r that is not a noise reduction. (2) A change of EJ between runs: excluded by the stated constant Ic. (3) The free-running JVS adding noise in the "off" state: not tested; it would inflate the enhancement.

**Standard practice.** An uncertainty, and the averaging method (linear power or dB) (P-3, P-8). The control (tone off) is present.

**Strongest reading.** At exact degeneracy and fixed Ic, turning on the JVS raises the phase-averaged power gain by about 14 dB.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c,d); p. 3
- **Summary:** Peak gain rises from about 13 to 27 dB at the same Ic; about 3 dB of this comes from phase-sensitive averaging at exact degeneracy.

### B-05: Bandwidth at 27 dB

**Claim (verbatim).** "the stabilized gain (averaged over 10 traces with different squeezing angles) increases significantly to 27 dB (orange curve), while the bandwidth contracts to below 5 MHz." (p. 3; Fig. 2(d))

**Internal evidence.** Read from Fig. 2(d) at 900 dpi: at 3 dB below the 27.4 dB peak the orange trace spans about 18 MHz between its outer edges and about 11 MHz along the centre of its thick line, so the width is about 10–18 MHz. The same method gives 81 MHz for Fig. 2(c), matching the stated 80 MHz. The width is 2 or more times the stated upper bound. With 10–18 MHz, √G·B ≈ 22 × (10–18) = 220–400 MHz against 4.5 × 80 = 360 MHz at 13 dB, so the gain–bandwidth agreement the paper cites holds better with the plotted width than with the stated one.

**Literature.** Constant √G·B is standard for parametric amplifiers [C-002].

**Alternatives.** A different bandwidth definition (not given).

**Standard practice.** State the definition and the value (P-10).

**Strongest reading.** The bandwidth contracts to roughly 10–18 MHz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(d)
- **Would settle it:** The numerical −3 dB width of the Fig. 2(d) average trace.
- **Summary:** The −3 dB width of the plotted average trace is about 10–18 MHz, not below 5 MHz.

### B-06: Better noise performance

**Claim (verbatim).** "and better quantum-limited noise performance." (Abstract; p. 3; Fig. 2(c,d))

**Internal evidence.** Read from the purple traces, excluding ±2.5 MHz around 6 GHz: mean noise 1.48 → 1.15 photons within ±15 MHz and 1.39 → 1.19 within ±50 MHz. The traces come from the same chip and calibration chain, so a common calibration error largely cancels in the difference.

**Literature.** Voltage noise raises ICTA noise [C-002].

**Alternatives.** Drift of the Y-factor calibration between the two states: no repeat is shown. A higher device gain reduces the chain-noise contribution; the paper does not say whether the chain noise is subtracted with its uncertainty.

**Standard practice.** An uncertainty on the photon number, including the neglected attenuation between loads and switch (P-4).

**Strongest reading.** A modest improvement, about 0.2–0.3 photons, near degeneracy.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c,d)
- **Summary:** Noise near degeneracy falls from about 1.4–1.5 to about 1.2 photons; no uncertainty is given.

### B-07: Noise falls to about one photon

**Claim (verbatim).** "decreasing it from ∼ 1.5 photons shown in Fig. 2(c)) to an average of ∼ 1 photon." (p. 3)

**Internal evidence.** Fig. 2(d) reads 1.05–1.10 photons at 5.95–5.99 GHz and 1.25–1.39 at 6.01–6.05 GHz; the mean over ±50 MHz is 1.19. The two sides differ by about 0.25 photons, which is not discussed.

**Literature.** None needed.

**Alternatives.** The asymmetry may come from the reference calibration.

**Standard practice.** State the range over which the average is taken (P-8).

**Strongest reading.** Noise falls to about 1.2 photons.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d)
- **Would settle it:** The averaging window and the mean over it.
- **Summary:** The average near degeneracy is about 1.15–1.2 photons; values near 1 occur only on one side.

### B-08: 0.5 photons at degeneracy

**Claim (verbatim).** "we further show a non-averaged noise trace (purple curve in Fig. 2(d)) that approaches 0.5 photons at the degeneracy point, coinciding with the constructive-gain condition" (p. 3; Fig. 2 caption)

**Internal evidence.** The purple trace has a narrow dip, a few MHz wide, to about 0.65 photons at 6.000 GHz (read), with about 1.0–1.4 photons on either side. By the paper's Eq. S20 the output noise does not depend on the pump phase. The black (constructive) trace is at least 30 − 27.4 = 2.6 dB above the average there, a factor ≥ 1.8, and 1.2/1.8 = 0.66, which reproduces the dip. So the dip follows from the gain used to refer the noise to the input. The paper does not state that gain; "coinciding with the constructive-gain condition" indicates it.

A phase-averaged power spectrum divided by the best-phase gain is not the added noise of either quadrature. For an ideal amplifier in the paper's model it would give sinh² r / e^(2r) → 1/4 photon with the best-phase gain (calculation from Eqs. S12, S20). With the phase-averaged gain, cosh 2r, it would give 1/2; the authors could mean that, but the text ties the 0.5 to the constructive-gain trace, and neither ratio is the noise of a quadrature.

**Literature.** None needed.

**Alternatives.** A true narrow reduction of output noise at degeneracy: Eq. S20 predicts none, and no output spectrum is shown.

**Standard practice.** Noise of the amplified quadrature from a phase-locked (homodyne-type) measurement, divided by that quadrature's gain (P-18).

**Strongest reading.** The output noise at degeneracy, referred with the larger gain found there, is lower than beside it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d); Eqs. S12, S16, S20
- **Would settle it:** Quadrature-resolved output noise at degeneracy, referred with the gain of the same quadrature, with the raw output spectrum.
- **Summary:** The dip appears to come from referring a phase-independent noise spectrum with the larger gain at degeneracy; it is not a quadrature noise measurement.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-06
- Registry changes made in this phase: none
