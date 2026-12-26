# Group E

### E-01: Mean SNR improvement 6.1 dB

**Claim (verbatim).** "and a mean signal-to-noise ratio improvement of 6.1 dB across the same band."

**Internal evidence.** Fig. 5(d) smoothed values run 6.2 to 6.7 dB from 4.56 to 5.7 GHz and fall to 5.0 dB at 6.18 GHz; their mean is 6.1 ± 0.1 dB.

**Literature.** No outside value needed.

**Alternatives.** A changed receiver setting would bias the ratio; both branches use the same settings (IV C).

**Standard practice.** Raw trace shown; number of repeats K for the sweep and an uncertainty are not given (P-3).

**Strongest reading.** As written, referred to this chain (through-line system noise 13 photons at 5.5 GHz).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The smoothed trace in Fig. 5(d) averages to the quoted value over the band.

### E-02: Input attenuation from the qubit

**Check.** Recomputed: ħωΓ/8 = −131.3 dBm, A = 101.4 dB, A′ = 101.1 dB, nth = 2.9e-3 (45 mK). The method follows [41] [C-008]. The ±0.2 dB is mainly the unknown split of the circulator loss; switch-path differences and transmon-model systematics are not listed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008
- **Summary:** Calibration recomputes; only the dominant systematic is budgeted.

### E-03: Added noise 1.3 ± 0.1 photons

**Claim (verbatim).** "A qubit-based power calibration yields an added noise of 1.3 ± 0.1 photons near 5.5 GHz."

**Internal evidence.** Eq. (13) with 2.2, 13.0, Nin = 0.50 and G = 14.8 dB gives 2.2 − 0.50 − 12.5/30 = 1.29. The single-frequency ΔSNR is 13.0/2.2 = 7.7 dB (Fig. 5(e): 7.5 dB). But the swept ΔSNR of Fig. 5(d), smoothed over 200 MHz, is 6.47 dB at 5.489 GHz (read from the figure's vector path); the unsmoothed trace within a few MHz of that frequency scatters from about 4.7 to 7.5 dB, so the single-frequency 7.5 dB sits at the top of that scatter. With the through-line value of 13.0 and the swept true gain there (14.2 dB), 6.47 dB gives 13.0/4.44 − 0.50 − 0.47 ≈ 2.0 photons; the band-mean 6.1 and 13.4 dB give ≈ 2.1. These two estimates are this review's and assume the through-line noise does not vary across 4.6–6.2 GHz.

**Literature.** The calibration method is that of [41] [C-008]. A distributed-loss model evaluated in this review (parametric gain and loss uniform along the line, cold bath, G = 14.8 dB, loss 16.8 dB) gives 1.30 photons, so the single-frequency value is physically reasonable.

**Alternatives.** For the difference between the two ΔSNR values: a small pump or bias drift between sessions near the instability (the swept gain is 0.6 dB lower, too small to explain a 1.0–1.25 dB gap on its own), ripple (the single frequency may sit on a high point), or a different estimator: the sweep takes its variance with the tone on, over an unstated number K of repeats (Eqs. 10–12), while the calibrated system noise takes it with the tone off (App. J, Eq. J4). Noise that grows with the signal, or a small K, would lower the swept ratio. The paper does not discuss the difference.

**Strongest reply for the authors.** The claim is for the qubit frequency; the calibrated measurement and Fig. 5(e) agree there (7.7 and 7.5 dB), and Sec. IV B says these are single-frequency values; the sweep is used only for the band mean. This establishes the value at 5.489 GHz, not that it is typical of the neighbourhood of 5.5 GHz, and the paper does not reconcile the two measurements.

**Standard practice.** Added noise is normally reported across the band or with its frequency spread (P-17). The ±0.1 covers calibration and statistics at one point, not ripple or repeatability (P-4).

**Strongest reading.** At 5.489 GHz, at the operating point of that measurement, the added noise was 1.3 ± 0.1 photons; it is not shown to represent the neighbourhood or the band, where the swept data, if comparable with the calibrated measurement, imply about 2 photons.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(d), Fig. 5(e), Sec. IV C, Eq. (13)
- **Would settle it:** Added noise against frequency from the same calibration across 4.56–6.18 GHz, with repeats at 5.489 GHz.
- **Summary:** Holds at one calibrated frequency; the 200 MHz-averaged sweep there is about 1 dB lower, implying about 2 photons if the two measurements are comparable.

### E-04: Maxima of gain and SNR improvement

**Check.** Fig. 5(e) shows 14.8 and 7.5 dB at −47.5 dBm, then an abrupt drop at the next power.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from Fig. 5(e).

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
