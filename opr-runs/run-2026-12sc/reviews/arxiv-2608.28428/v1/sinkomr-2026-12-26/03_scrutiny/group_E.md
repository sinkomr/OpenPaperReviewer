# Phase 3: Group E, two junctions and amplifier

### E-01: two-junction data at zero bias of the other junction

**Check.** Fig. 3 shows the same shapes as Fig. 2. K and g3 were taken at different gate settings, so they are not a joint operating map.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Same shapes as single-junction data.

### E-02: additivity of the two junctions

**Claim (verbatim).** "we find that the measurements are well described by the sum of the individual junction contributions." (p.5 and conclusion)

**Internal evidence.** The offsets add as claimed: φ1 = π moves K(φ2) down by about 72 kHz (Fig. 3b), and biasing at a g3 peak raises g3(φ2) by about 90 kHz (Fig. 3d). In detail there are misses: in Fig. 3b at φ1 = π the data reach about +20 kHz where the summed curve reaches 0, and at φ2 = 0.8π the data are near −50 kHz against a curve near −83 kHz. The curves use parameters fitted to the double-junction data, separately for K and g3 (Table S2), not taken from the single-junction fits.

**Strongest reading.** To within a few tens of kHz the offsets are additive.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Table S2
- **Would settle it:** Data minus the sum of the two measured single-junction curves at the same gate voltages.
- **Summary:** Offsets add; the line shape at φ1 = π differs by up to about 35 kHz.

### E-03: benefits of the second junction

**Claim (verbatim).** "biasing JJ1 close to the maxima of |g3 (φ1 )| maintains a large cubic nonlinearity over a broad range of φ2 , enabling amplification across a wider frequency range while reducing the pump power required to reach a given gain." (p.5)

The first part is shown: |g3| stays near 90 kHz over most of φ2 (Fig. 3d). Wider amplification range and lower pump power are expectations; neither gain against frequency across φ2 nor pump power against bias is reported.

**Strongest reading.** The large g3 plateau is measured; the benefits are plausible and untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** Pump power for fixed gain and operating frequency against φ2.
- **Summary:** Large g3 shown; the amplifier benefits are not measured.

### E-04: 25 dB at the optimized point

**Claim (verbatim).** "After maximizing g3 and minimizing K, in the double junction configuration, we obtain an on-off gain of 25 dB" (p.5–6, Fig. S5)

**Internal evidence.** Fig. S5c peaks at 24.4 ± 0.2 dB on-off (vector marker positions); Fig. S5a,b show about 22 dB. The operating point (V1 = 0.25 V, V2 = 0.5 V, φ ≈ 0.8π, 0.75π) is neither of the gate settings of Fig. 3, and no K or g3 value is reported there. Sec. E cites Fig. S5b for the 25 dB; the trace is S5c.

**Strongest reading.** About 24 dB on-off at a tuned point; that K is minimized there is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5; Supp. Sec. E
- **Would settle it:** K and |g3| measured at the amplifier operating point.
- **Summary:** Gain shown; K at that point is not.

### E-05: compression point

**Check.** Fig. S5b shows the 1 dB roll-off near −139 dBm from a plateau near 22 dB. The absolute power scale carries the stated uncertainty of a few dB, and the text says the chain is not calibrated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Roll-off shown; uncertainty stated by the paper.

### E-06: amplifier bandwidth

**Claim (verbatim).** "we obtain a maximum on-off gain of 25 dB with a bandwidth of approximately 2 MHz" (Supp. Sec. E)

**Internal evidence.** From a 600 dpi crop of Fig. S5c (axis 83 px per MHz): the width 3 dB below the 24 dB peak is 0.35 ± 0.1 MHz (0.33 MHz from the vector marker positions). The width is about 1.4 MHz at the 10 dB level, so 2 MHz corresponds to a level some 17 dB below the peak or more, not to the usual 3 dB bandwidth.

**Order of magnitude.** A single-mode parametric amplifier has √G × B ≈ κ/2π. The bare Ql = 2.2 × 10³ gives κ/2π ≈ 3.0 MHz, so B ≈ 3.0/16 = 0.19 MHz at 24 dB (more if the junctions add loss). B = 2 MHz would need κ/2π ≈ 32 MHz [C-001].

**Consequence.** The quoted performance figure is wrong by about a factor of six unless another definition is meant. The abstract and conclusions do not quote it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5c; C-001
- **Would settle it:** The fitted 3 dB linewidth of the gain curve.
- **Summary:** Fig. S5c shows a 3 dB bandwidth near 0.35 MHz, not 2 MHz.

### E-07: signal-to-noise improvement

**Claim (verbatim).** "a signal-to-noise improvement of ∆SNR = 20 dB" (Supp. Sec. E)

**Internal evidence.** ΔSNR is formed as pump-on over pump-off (Sec. E), so it shares the reference of the on-off gain. Any dip of the pump-off reflection at resonance (about 7 dB in the configuration of Fig. 1f; not shown for S5) enters the figure.

**Strongest reading.** The output-chain signal-to-noise ratio at the resonance is up to 20 dB better with the pump on than off; relative to a signal reflected without loss the improvement is smaller by the dip depth.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Sec. E, Fig. 1f
- **Would settle it:** The pump-off trace at the S5 operating point, referenced to the off-resonance level.
- **Summary:** Referenced to the lossy pump-off state.

### E-08: two-level systems excluded

**Check.** The conclusion holds. The stronger reason is that the pump-on signal exceeds the off-resonance level (C-01), which loss saturation cannot do.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Gain above the incident level excludes loss saturation.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
