# Phase 3: Group D, TES bias-line noise

### D-01: Sub-linear scaling with bias

**Claim (verbatim).** "Despite the five-fold increase in bias line voltage between the two measurements, we observe a 2.5x increase in the low-frequency noise at 0.01 Hz for 90 GHz detectors, and 3.8x for 150 GHz detectors." (§6.2; Fig. 10)

**Internal evidence.** From the fit labels: 65.40 × 100^0.40 = 413 against 49.87 × 100^0.26 = 165 (2.50×); 102.24 × 10 = 1022 against 28.14 × 100^0.49 = 269 (3.8×). The 0.1 V spectra are flat at 85 to 87 pA/√Hz above about 0.03 Hz, nearly the same as the 96 to 102 at five times the bias. A simulation made for this review (two independent 500 s white streams at 200 Hz, Welch with 2^15-point Hann segments, 50% overlap, root of the absolute difference, median over channels) leaves a floor of 0.64 times the true spectral density even when the bias adds nothing. With a superconducting total of about 135 pA/√Hz (117 from shunt Johnson noise at 100 mK, 68 readout) the floor would be about 86. The segment length is inferred from the roughly 0.006 Hz point spacing in Fig. 10; the paper does not state it or the sign handling.

**Literature.** Yu et al. [C-008] require bias-line noise below 50 pA/√Hz; a real 85 pA/√Hz at one tenth of operating bias would exceed it, which also favours a floor.

**Alternatives.** The flat level could be true white bias-line noise; its weak dependence on bias argues against this but does not exclude it.

**Standard practice.** P-14: a zero-minus-zero control is the usual check.

**Strongest reading.** At 0.01 Hz the measured excess grows by at most the factors quoted as fitted; how it scales is not settled.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 10; paper: §6.2
- **Would settle it:** Subtract two independent zero-bias streams in the same way; report the residue, and refit both bias levels with it removed or using cross-spectra.
- **Summary:** The fit ratios recompute, but at the low bias they are set partly by a subtraction floor, so the true scaling may be steeper.

### D-02: Five-fold reduction in operation

**Claim (verbatim).** "Assuming a two-fold increase in low-frequency bias line noise from doubling the bias line voltage from 0.5V0.5Rfrac —which would be an over-estimate given this measurement—this would predict a five-fold overall decrease" (§6.2)

**Internal evidence.** R_sh/(R_sh + R_TES) = 400/4400 = 0.091 at R_frac = 0.5; with strong electrothermal feedback (Z_TES near −R) the magnitude is 400/3600 = 0.11. Ten over two is five. Whether two is an over-estimate depends on D-01, but the factor holds for linear scaling.

**Literature.** Yu et al. [C-008] use the same current-division argument.

**Alternatives.** Excess noise faster than linear in voltage would break it; nothing suggests this.

**Standard practice.** Adequate as an estimate.

**Strongest reading.** A five-fold reduction is a reasonable estimate, not necessarily a conservative one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §6.2; C-008
- **Summary:** Divider attenuation of about ten and at most linear scaling give the five-fold figure.

### D-03: Predicted knee frequencies

**Claim (verbatim).** "this reduced low-frequency bias line noise would predict a knee frequency of O (100 µHz) at 90 GHz and O (1 mHz) at 150 GHz" (§6.2)

**Internal evidence.** (65.40/5/497.51)^(1/0.40) = 1.1e-4 Hz; (102.24/5/352.90)^(1/0.50) = 3.4e-3 Hz. Both lie below the 0.01 to 0.1 Hz fit range and rest on one bias line each of one UFM.

**Literature.** Not needed.

**Alternatives.** A steeper component below 0.01 Hz would raise the knee.

**Standard practice.** P-2: order-of-magnitude wording fits the precision.

**Strongest reading.** As written, per detector.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 10
- **Summary:** Recomputes to 0.11 mHz and 3.4 mHz, an extrapolation below the fitted band.

### D-04: Margin on knee frequency

**Claim (verbatim).** "which is several orders of magnitude below the knee frequency needed to enable the LAT’s multipole coverage" (§6.2)

**Internal evidence.** No required knee in Hz is stated.

**Literature.** McCarrick et al. [C-002] give a 0.1 Hz readout knee requirement. 0.1 Hz / 0.11 mHz = 900; 0.1 Hz / 3.4 mHz = 30.

**Alternatives.** A different multipole floor or scan speed changes the factor.

**Standard practice.** A margin claim should quote the number compared with.

**Strongest reading.** The predicted per-detector knees are well below 0.1 Hz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §6.2; C-002
- **Would settle it:** State the required knee in Hz and the scan speed used to convert multipole to frequency.
- **Summary:** Against a 0.1 Hz requirement the margin is about three orders at 90 GHz and only a factor of 30 at 150 GHz.

### D-05: Bias-line noise is negligible

**Claim (verbatim).** "This therefore shows strong performance of the DC signals output by the SMuRF systems’ RTMs, whose stability is not significantly contributing to low-frequency noise." (§6.2; §7)

**Internal evidence.** The zero-bias subtraction is a control, and the scaled fit lies a factor of several or more under the in-transition channel across the band; a subtraction floor can only overstate the noise. The evidence covers one UFM, one bias line per band and one representative on-sky channel each.

**Literature.** Yu et al. [C-008] identify bias-line low-frequency noise as the critical electronics term; this is a field measurement of it.

**Alternatives.** Bias noise is common to all channels on a line, so it does not average down over an array the way independent noise does; map-making common-mode removal may or may not absorb it. This is a caveat on array-level use, not on the per-detector statement.

**Standard practice.** P-15: a common-mode or cross-channel spectrum would be good to have.

**Strongest reading.** As written, per detector, for the lines measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 10
- **Summary:** Per detector the scaled bias noise is far below the measured in-transition noise; common-mode behaviour is not examined.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
