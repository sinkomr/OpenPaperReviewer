# Group C: Pulse at the junction and time resolution

### C-01: two-photon photocurrent

**Claim (verbatim).** "inducing a photocurrent via a two-photon absorption process." (p. 5)

**Internal evidence.** Current flows at 515 nm (2.41 eV per photon), so two photons (4.8 eV) are needed to clear a silver work function of about 4.5–4.7 eV (recalled value). No power dependence is shown, and field-assisted emission at up to 10 V bias is not separated.

**Literature.** Not checked.

**Alternatives.** Thermally assisted or field-assisted one-photon emission.

**Standard practice.** Photocurrent against power, slope 2 (P-12).

**Strongest reading.** A light-induced, bias-dependent photocurrent; two-photon emission is likely.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** a power-dependence measurement.
- **Summary:** The process order is asserted without a power law.

### C-02: probe much shorter than the transient

**Claim (verbatim).** "the optical pump generates a short photocurrent burst, much shorter than the THz transient, which therefore samples the instantaneous THz field at the STM junction." (p. 6)

**Internal evidence.** The optical pulse is 350 fs (p. 5). The positive lobe of Fig. 4b is about 500 fs wide and a 0.6 THz period is 1.7 ps. For a Gaussian two-photon gate of 350/√2 = 247 fs, the transfer factor exp[-(π f T)²/(4 ln 2)] is 0.93 at 0.6 THz and 0.80 at 1 THz.

**Literature.** Not needed.

**Alternatives.** A shorter effective gate from higher-order emission would reduce the filtering.

**Standard practice.** State the gate width and its effect (P-12).

**Strongest reading.** The gate is shorter than the transient and smooths it moderately.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 3, 5, Fig. 4b
- **Would settle it:** a deconvolution with a measured gate width.
- **Summary:** The effective two-photon gate is about half the main lobe width, so "much shorter" overstates it.

### C-03: junction waveform

**Check.** The three traces share positions of peak, trough and ringing, and the FFT peaks at 0.67 THz with 0.17 THz bins. Relative lobe amplitudes change with bias (C-04), and tip-to-tip or height dependence is not shown; "robust" holds for shape and timing.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A single-cycle near field near 0.6 THz appears at all three biases.

### C-04: linear sampling

**Claim (verbatim).** "Under such conditions, the transient THz voltage modulates the photocurrent linearly, allowing the measured current modulation to be directly representing the THz pulse shape." (p. 6)

**Internal evidence.** The negative lobe is 0.33, 0.39 and 0.48 of the positive peak at 5.9, 7.9 and 9.9 V, a change of about 45 %, and the I–V curve is curved there. The paper says itself that nonlinearity can distort the waveform and points to this bias dependence.

**Literature.** Müller et al. use THz modulation of photocurrents for junction waveforms [C-001].

**Alternatives.** Bias-dependent nonlinearity of the emission.

**Standard practice.** Linearity in THz amplitude, both polarities (P-12).

**Strongest reading.** The traces approximate the near-field waveform, with lobe ratio uncertain by tens of per cent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a, b; C-001
- **Would settle it:** waveform against THz amplitude.
- **Summary:** Lobe ratio varies with bias, a caveat the paper states.

### C-05: cross-correlation width

**Claim (verbatim).** "A Gaussian fit to the cross-correlation trace yields a full width at half maximum (FWHM) of 410 fs." (p. 6)

**Internal evidence.** Digitizing the 43 points of Fig. 5 and refitting a Gaussian with offset gives 0.41 ps; a residual bootstrap gives ±0.02 ps (statistical, one trace, reading error not included). No uncertainty is quoted. A note: the trace has no resolved negative excursion, although the junction waveform on Ag (Fig. 4b) has a lobe of 0.33–0.48. With a short linear gate the trace should reproduce the weak waveform [C-002]; a strongly nonlinear gate, or a different tip-sample waveform, could remove the lobe. So 0.41 ps is the width under these settings (E1, Vb = 2.8 V, Au) and may not transfer to others.

**Literature.** THz-driven field-emission sampling uses a strong gate and a weak probe and extracts the waveform [C-002].

**Alternatives.** Nonlinear narrowing.

**Standard practice.** Repeat traces, an uncertainty and a linearity check (P-3, P-13).

**Strongest reading.** As written: the cross-correlation FWHM is 0.41 ps.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A refit of the plotted data reproduces 0.41 ps.

### C-06: electrons per pulse

**Claim (verbatim).** "reaches the value of ≈0.55 pA, corresponding to ≈0.45 electrons/pulse." (p. 6)

**Internal evidence.** At the caption's 5 MHz, one electron per pulse is 5e6 s^-1 × 1.602e-19 C = 0.801 pA. So 0.55 pA is 0.69 electrons per pulse, not 0.45 (which needs 0.36 pA or 7.6 MHz). If chopping halves the number of probe pulses, the figure per probe pulse would be 1.4, further from 0.45.

**Literature.** Not needed.

**Alternatives.** A different rate than captioned.

**Standard practice.** Recomputable numbers (P-9).

**Strongest reading.** About 0.7 electrons per pulse at 5 MHz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6, Fig. 5 caption
- **Would settle it:** the rate and lock-in normalization used.
- **Summary:** 0.55 pA at 5 MHz is 0.69 electrons per pulse.

### C-07: sub-electron detection

**Check.** Fig. 5 resolves a peak of 0.69 electrons per pulse above about 0.04 pA rms scatter; sub-electron detection at MHz rates has been reported [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The data show sub-electron-per-pulse signals well above noise.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
