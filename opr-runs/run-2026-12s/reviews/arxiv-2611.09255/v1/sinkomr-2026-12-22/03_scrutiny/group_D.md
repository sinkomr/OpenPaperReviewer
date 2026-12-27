# Group D

### D-01: no response function needed

**Claim (verbatim).** "…no additional temporal response function is required…" (p. 12)

**Internal evidence.** The argument: γ ≪ 1, so tunnelling follows the field instantly. Checked: with W ≈ 4.1 eV, f = 0.85 THz, E = 1 V/nm, γ = ω√(2mW)/(eE) ≈ 0.04. But emission is triggered by the probe laser (190 fs), so the sampled quantity is the field averaged over the emission gate, and the near field includes the tip antenna response.

**Literature.** Ref. 10 (abstract, C-008) treats the near field as the antenna-filtered waveform; that concerns the far-to-near relation, not the gate.

**Alternatives.** A 190 fs gate (shortened by multiphoton order) rolls off frequencies of a few THz.

**Standard practice.** P-7, P-14.

**Strongest reading.** Tunnelling lag is negligible; gate-width convolution is not addressed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 11–12
- **Would settle it:** Estimate the emission gate width and its transfer function.
- **Summary:** Instant tunnelling is justified; the finite laser gate is not discussed.

### D-02: consistent waveforms, broader spectrum

**Claim (verbatim).** "Although the two techniques yield consistent temporal waveforms…" (p. 13)

**Internal evidence.** Fig. 4b: main peaks agree, but side lobes are −0.29 and −0.13 (emission) against −0.48 and −0.51 (EO), a factor 1.7–4. The rectified trace is assembled from parts of two measurements and set to zero in places, which itself adds spectral content. Spectrum: emission is broader (Fig. 4c), about 0.15–1.6 THz at half maximum.

**Literature.** Not applicable.

**Alternatives.** The difference can come from the antenna response, the rectification construction, or EO bandwidth.

**Standard practice.** P-11.

**Strongest reading.** The central lobes agree and the emission-derived spectrum is broader.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c
- **Would settle it:** Compare each polarity trace directly with EO.
- **Summary:** Central lobes agree; side lobes differ by up to a factor of four.

### D-03: EO bandwidth causes narrow spectrum

**Claim (verbatim).** "The narrower EO spectrum results from the finite detection bandwidth imposed by the EO crystal…" (p. 13)

**Internal evidence.** No EO response function is shown. The two measurements are of different fields: far field at the EO focus and near field at a tip, which the paper itself says is modified by an "antenna effect" (p. 11).

**Literature.** Ref. 10 (abstract, C-008): the nanotip behaves as an antenna that sets the near-field waveform.

**Alternatives.** Antenna response; the 190 fs EO probe convolution (cited on p. 10); the rectification step.

**Standard practice.** P-6, P-14.

**Strongest reading.** EO detection limits may contribute.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 11, 13; C-008
- **Would settle it:** Model the EO response and antenna transfer function.
- **Summary:** Antenna response and probe convolution are not excluded.

### D-04: apex field 1.2 V/nm

**Claim (verbatim).** "…reaches a maximum field strength of 1.2 V/nm." (p. 13)

**Internal evidence.** Fig. 4a, in V/nm, never exceeds 0.8: the cyan and dotted peaks are 0.79 ± 0.03; magenta reaches −0.70. No curve or peak-to-peak of the rectified trace (0.79 + 0.23 = 1.0) gives 1.2. With 0.79, the unattenuated value is 0.79 × 5.88 = 4.6 V/nm, not "approximately 7 V/nm".

**Literature.** Not applicable.

**Alternatives.** A different calibration version of the figure may underlie the text; SI S5 is unavailable.

**Standard practice.** P-9, P-11.

**Strongest reading.** The figure supports about 0.8 V/nm attenuated, 4.6 V/nm extrapolated.

**Effect on conclusions.** 1.2 and 7 V/nm do not appear in the abstract or conclusions. That the apex field suffices for ion emission (p. 13) is shown directly by Figs. 5 and 6.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a; p. 13
- **Would settle it:** Publish the calibration and correct either the figure or the numbers.
- **Summary:** Fig. 4a peaks at 0.8 V/nm, not 1.2 V/nm, so the 7 V/nm apex field does not follow.

### D-05: enhancement about 500

**Claim (verbatim).** "…estimated to approximately 500" (p. 13)

**Internal evidence.** 7 V/nm / (0.017 V/nm × 0.84) = 490. With 4.6 V/nm it is 325; with 250 kV/cm instead of 170, 220. The origin of 170 kV/cm and whether it is the focused field at the tip (the beam is refocused inside the chamber by a spherical mirror) are not stated.

**Literature.** The paper says simulations in ref. 10 give the same order of magnitude; only the abstract was read, which states no enhancement value.

**Alternatives.** 170 kV/cm may refer to a lower-power setting (43 mW instead of 80 mW would scale 250 to about 180 kV/cm); the text does not say.

**Effect on conclusions.** The order of magnitude, and the direct demonstration of ion emission (Figs. 5, 6), survive; 500 is not in the abstract or conclusions.

**Standard practice.** P-3, P-10.

**Strongest reading.** An enhancement of order 10².

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: p. 13; p. 9; Fig. 4a
- **Would settle it:** State the incident focused field at the tip and its uncertainty.
- **Summary:** Order of magnitude only; inputs conflict with Fig. 4a and the other field values.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
