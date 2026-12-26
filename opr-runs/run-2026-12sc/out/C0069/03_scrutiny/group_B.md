# Phase 3: Group B, Instrument and data

### B-01: noise floor

**Claim (verbatim).** "with a noise floor down to 105 aT Hz−1/2" (Abstract; Methods "Data Collection", p.11)

**Internal evidence.** No amplitude spectral density is plotted. The reviewer checked it from Fig. 17: bin width 1/60 Hz, so (105 aT)²/60 = 184 aT² per bin, against a baseline of 180 ± 15 aT² read near 0.8 and 1 MHz.

**Literature.** Storm et al. [C-002] report about 150 aT/√Hz for a 45 mm coil in another room, the same order.

**Alternatives.** Uncertainty of the flux-to-field calibration is not given.

**Standard practice.** A spectral density plot with a calibration uncertainty would be usual (P-3). (P-3, P-10, P-17)

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 17; p.11
- **Summary:** The 1-min-file baseline in Fig. 17 (about 180 aT²) matches (105 aT)²/60 s = 184 aT².

### B-02: data taken

**Check.** 11 runs and 4,290 one-minute files (= 11 × 390) agree across sections. With the zenith axis at 52.5° N, vlab = 240 km/s and v0 = 220 km/s, the reviewer gets a min/max sensitivity ratio of about 0.56, matching Fig. 2a (0.55).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, p.4
- **Summary:** Consistent everywhere; the daily modulation depth in Fig. 2a was recomputed.

### B-03: frequency calibration

**Claim (verbatim).** "The frequency response is flat with a roll-off starting at around 1 MHz, which is consistent with the measured noise spectrum. At 4 MHz the response is reduced by ≈ 20%." (Methods "Data Collection", p.11)

**Internal evidence.** The search starts at 10 Hz; the test field starts at 10 kHz. The Fig. 17 baseline at 3.9 MHz (about 120 aT²) is 0.65 of that at 1 MHz, close to 0.8² = 0.64, so the plotted data are not corrected there. If the limits are not corrected either, those near 4 MHz are about 25% too strong in gae.

**Literature.** None needed.

**Alternatives.** The noise itself could fall by the same factor; the paper attributes the noise shape to the response.

**Standard practice.** A calibration curve is usual (P-5). (P-4, P-5)

**Strongest reading.** The response measured above 10 kHz is flat to about 1 MHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.11; Fig. 17
- **Would settle it:** State whether the limits divide by the response; give the calibration curve, its uncertainty, and the response from 10 Hz to 10 kHz.
- **Summary:** Calibration is stated from 10 kHz only, without uncertainty, and the paper does not say the roll-off is corrected in the limits.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
