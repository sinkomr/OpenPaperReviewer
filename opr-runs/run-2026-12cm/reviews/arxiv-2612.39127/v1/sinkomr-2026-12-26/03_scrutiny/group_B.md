# Phase 3: Group B

### B-01: Three output tones

**Check.** Fig. 1c shows lines at about 6.91, 7.08 and 7.25 GHz above a floor near −103 dBm. The text frequencies obey 2 × 7.08 − 7.2503 = 6.9097 GHz. Fig. 1d labels 7.25203 GHz, 1.73 MHz higher, a difference that leaves the observation intact but is not explained (P-6).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** All three tones are visible.

### B-02: Four-wave-mixing assignment

**Claim (verbatim).** "…two magnons at 𝑓pump … are converted to one spontaneous magnon mode with twice the wavevector (2𝑘p) and another idler magnon mode with nearly zero wavevector" (Sec. II)

**Internal evidence.** Energy balance holds for the text values. The delayed onset (Fig. 3) shows an instability, not a linear spur. Wavevectors are not measured.

*Calculation (this review).* Damon-Eshbach dispersion with exchange, f = (γ/2π)√[H(H+μ0M) + (μ0M/2)²(1 − e^(−2kd))], H = B + (2A/Ms)k², d = 100 nm. The formula is a standard textbook form written from memory, and A = 3.6 pJ/m and Ms = 140 kA/m are assumed. Solving f(kp) = 7.08 GHz and evaluating 2fpump − f(2kp) gives an idler of 6.88-7.03 GHz for B = 0.17-0.175 T and μ0M = 0.175-0.185 T (6.88-6.94 GHz at 0.17 T), against 6.91 GHz observed. kp ranges from about 0.6 to 4.7 rad/µm, so it is very sensitive to μ0M and B.

**Literature.** [14] reports the same assignment on a YIG delay line, with phase-locking evidence linking idler and spontaneous mode [C-001] (preprint version).

**Alternatives.** Instrument intermodulation or a generator spur would not show a ~0.5 µs delay after pump turn-on (Fig. 3). Three-wave splitting would give tones near fpump/2, which the plotted span does not cover, but it cannot produce a tone above the pump by itself.

**Standard practice.** Threshold and pump-frequency dependence (P-12) are in [14], not here.

**Strongest reading.** A 4WM instability with 2fpump = fspon + fidler; the wavevectors are a consistent inference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c, 3; C-001
- **Summary:** Energy balance, delayed onset and earlier work support it.

### B-03: "Only 10 dB lower" and 20%

**Claim (verbatim).** "…the spontaneous mode power is only 10 dB lower than the pump mode, yielding a power conversion efficient of 20%." (Sec. II)

**Internal evidence.** *Calculation.* A 10 dB difference is a ratio of 10%, not 20%. Fig. 1d and the Fig. 1c pump label give −45.9 − (−38.9) = −7.0 dB = 20%, and Sec. IV says 7 dB. The line in Fig. 1c itself is near −56 dBm, 17 dB below the pump (about 2%).

**Literature.** Not applicable.

**Alternatives.** A typing error (10 for 7) explains the text but not Fig. 1c.

**Standard practice.** P-6, P-9.

**Strongest reading.** The sentence's 10 dB is wrong; see B-04 for the ratio itself.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c, 1d; Sec. IV
- **Would settle it:** State the two peak powers from one trace.
- **Summary:** 10 dB disagrees with 20% and with both panels.

### B-04: Up to 20% of pump output power by SA

**Claim (verbatim).** "…up to 20% of the pump output power measured by SA" (Sec. VI)

**Internal evidence.** The 20% is the Fig. 1d label (−45.9 dBm, narrow zoom, 2 kHz RBW) divided by the Fig. 1c label (−38.9 dBm, wide sweep). In Fig. 1c the spontaneous line tops out near −56 ± 1 dBm (read from the embedded image), 10 dB below the Fig. 1d peak; the pump line in the same panel reaches its labelled value. From Fig. 1c alone the ratio is about 10^(−1.7) = 2%. The paper does not mention or explain the difference. No pump peak is given at the Fig. 1d settings. See figures/fig1cd_overlay.png.

**Literature.** [14] quotes its ratio as integrated spontaneous power against measured pump output, up to 5% [C-001] (preprint version).

**Alternatives.** (i) The wide sweep under-reads a line much narrower than its bin spacing or bandwidth (detector or sampling effect), while the pump happened not to be under-read. (ii) The two panels were taken at different times or settings; their frequency labels differ by 1.7 MHz from the text value. (iii) Rendering of a one-pixel line lowered its tip. Nothing in the paper decides among these.

**Standard practice.** Both peaks from the same sweep settings, or integrated band powers (P-2, P-6).

**Strongest reading.** A ratio near 20-26% of the pump output is supported by the Fig. 1d label and independently by the time-domain amplitudes (Fig. 3c); it is not supported by the Fig. 1c trace as drawn.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, 1d; Fig. 3c
- **Would settle it:** Re-measure pump and spontaneous peaks with identical RBW, detector and span, and state both.
- **Summary:** The two SA panels disagree by about 10 dB on the mode power.

### B-05: Linewidth below 2 kHz

**Claim (verbatim).** "The spectral linewidth is less than 2 kHz with CW excitation." (Sec. VI)

**Internal evidence.** The Fig. 1d trace lies on the drawn 2 kHz RBW filter shape down to about 25 dB below the peak, so the line is not resolved. *Calculation:* for Gaussian shapes, measured width² ≈ RBW² + Δf²; agreement to within 10% implies Δf ≲ 0.9 kHz. The phase record agrees: the drift in Fig. 2d, about 70° in 250 µs, is an offset of under 1 kHz. The abstract's "down to 2 kHz" should read as an upper bound.

**Literature.** [14] measured 23.5 kHz at its own conditions with RBW 200 Hz [C-001], so this is a narrower line, under other conditions.

**Alternatives.** A generator-locked spur would also be RBW-limited; the delayed onset (Fig. 3) and pump-power tuning (Fig. 4) argue against that.

**Standard practice.** RBW well below the linewidth is needed to quote a width (P-8); one single sweep, no repeats (P-7).

**Strongest reading.** The linewidth is at most about 2 kHz, probably below 1 kHz.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, Fig. 2d; C-001
- **Summary:** Supported as an upper bound, which is what the conclusion states.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
