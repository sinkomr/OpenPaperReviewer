# Group B: signal response

### B-01: ~1 ns position-dependent delay

**Check.** Fig. 4 insets show the far-from-readout bins arriving later, by up to about 1 ns in the two 0.41 µm sensors. Waveforms are selected by track position, which indexes distance along the wire because meander legs run along the long axis. A travelling-wave estimate with kinetic inductance would give longer delays than 1 ns over ~10 cm unless turns couple; this is a flag, not a finding, since the line capacitance is unknown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** delay visible in Fig. 4

### B-02: longer delay for longer wires

**Check.** Fig. 4: the separation of the four curves is clearly larger for the 12.2 cm wires than for the 5.0 cm wire.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** visible in Fig. 4 and consistent with Table 1

### B-03: distortion near readout end

**Check.** Fig. 4: the 0–25 µm bin of both 0.41 µm sensors has a shoulder on the leading edge and a peak about 10 mV (top left) to 30 mV (bottom right) smaller than the farthest bin.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** visible in Fig. 4

### B-04: attribution to reflection

**Claim (verbatim).** "These features are also observed and modeled in [34], attributing these distortions to the interference of the original pulse with its electrical reflection off the grounded end" (§4.1 p. 8)

**Internal evidence.** No model or time-domain simulation of these devices is given. The position dependence in Fig. 4 is what an echo would give.

**Literature.** [34] (C-003) models a 5 mm-long large-area SNSPD as a mismatched, shorted microwave line and reproduces position-dependent, slower rise for hits near the readout end; it supports the mechanism for a nanowire device, not for 5–12 cm microwires.

**Alternatives.** Coupling between neighbouring meander legs, or amplifier bandwidth, could also shape the edge; nothing in the paper separates these.

**Standard practice.** A circuit simulation with the measured L_k and line length would normally back the attribution; optional here since no conclusion depends on it.

**Strongest reading.** The distortions resemble those that [34] explains by reflections.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-003
- **Summary:** cited model gives the same kind of position dependence; stated as attribution from [34]

### B-05: amplitude linear in bias

**Check.** Peak centres read from Fig. 5 give slopes of about 6 mV/µA (5 nm) and 7–8 mV/µA (10 nm); with three biases per pixel and ±3–5 mV reading error this is linear to roughly 20 %. No fit is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** approximately linear within reading precision

### B-06: bimodal amplitude peak

**Check.** Fig. 5 shows two humps for both 0.41 µm sensors at the highest bias and not for 1 µm, matching the two waveform populations of Fig. 4. "Consistent with" is as far as it goes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figs. 4 and 5 agree

### B-07: 5 mV threshold removes baseline noise

**Claim (verbatim).** "The 5 mV threshold allows us to eliminate baseline noise while maintaining high efficiency for signals collected at the smallest bias settings." (§4.2 p. 8)

**Internal evidence.** In every panel of Fig. 5 the baseline-noise peak is centred near 5 mV and extends to about 13 mV (top panels) and 30 mV (10 nm at 34.8 µA). A 5 mV level therefore lies inside the noise distribution. §4.1 says signal events are selected by a separate, higher amplitude cut, whose values are not given.

**Literature.** No source needed.

**Alternatives.** Fig. 5 amplitude may be computed differently from the waveform sample that crosses 5 mV; the paper does not say so.

**Standard practice.** Thresholds are normally quoted in units of the baseline noise (P-14, P-16).

**Strongest reading.** The 5 mV crossing defines the time stamp; noise rejection rests on the amplitude cut.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; §4.1–4.2 p. 8
- **Would settle it:** State the amplitude cut per pixel and bias, and the baseline r.m.s.
- **Summary:** Fig. 5 puts the noise peak at about 5 mV, so that level cannot remove it

## Group B summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
