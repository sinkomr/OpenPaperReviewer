# Phase 3: Group D, Timing jitter, time walk, crosstalk

### D-01: System jitter at three rates

**Claim (verbatim).** "The resulting intrinsic SNSPD-system timing jitter, expressed in FW50%M, is 28, 40, and 79 ps, respectively." (Sec. 2.3, Fig. 3b)

**Internal evidence.** With 30 ps and 27 ps, √(49² − 30² − 27²) = 27.8, 40.2 and 79.3 ps: the values reproduce, so widths were subtracted in quadrature. That is exact for Gaussian parts only, while the paper calls the distributions non-Gaussian and says the laser has an asymmetric tail. Both instrument widths are approximate and given without uncertainty.

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** Measured widths, a measured instrument response and its uncertainty (P-4, P-16). The measured widths are given, which keeps this a caveat.

**Strongest reading.** Measured 49, 57, 89 ps; the detector-system share is estimated at about 28, 40, 79 ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3, Fig. 3b
- **Would settle it:** Measure the laser-plus-TDC response and deconvolve it, or propagate its uncertainty.
- **Summary:** Arithmetic reproduces, but quadrature subtraction of approximate widths is an estimate.

### D-02: Causes of excess over single-channel prediction

**Claim (verbatim).** "The predicted timing jitter is substantially lower than that measured during parallel operation, indicating additional timing degradation associated with multichannel operation. Several factors contribute to this discrepancy." (Sec. 2.3, Fig. 3c)

**Internal evidence.** Fig. 3c shows the gap (about 49 against 79 ps at 1 Gcps). Refined alignment lowers 89 to 83 ps (Fig. 4c), which supports residual misalignment as one part. The prediction's procedure is described in one sentence, and its single channel is among the better ones.

**Literature.** DSOC lists crosstalk and pulse shifts as rate-dependent causes [C-003].

**Alternatives.** Channel-to-channel spread (channels 7 and 30) would also separate a Channel 1 prediction from the array.

**Standard practice.** One-factor tests at matched bias.

**Strongest reading.** Parallel operation is worse than the Channel 1 extrapolation; misalignment contributes, bias probably does.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3, Fig. 3c, Fig. 4c
- **Would settle it:** Repeat the single-channel prediction at 0.77 Isw with each channel's own data.
- **Summary:** The excess is shown; the share of each cause is not measured.

### D-03: No electrical crosstalk

**Claim (verbatim).** "no significant electrical crosstalk was observed in the present measurements." (Sec. 2.3; App. A)

**Internal evidence.** Neither Sec. 2.3 nor App. A shows data or a bound.

**Literature.** Not cited.

**Alternatives.** Small induced pulses below threshold would not be counted but could shift timing.

**Standard practice.** A cross-correlation or induced-amplitude measurement.

**Strongest reading.** None noticed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3, App. A
- **Would settle it:** Report the induced amplitude or cross-correlation between neighbouring lines.
- **Summary:** No electrical-crosstalk measurement or bound is shown.

### D-04: Time-walk correction works per channel

**Claim (verbatim).** "All channels exhibit an improvement in timing jitter, although the degree of improvement varies among channels." (Sec. 2.3, Fig. 4b)

**Internal evidence.** In Fig. 4b all 31 channels narrow and end within a few ps of the no-pile-up reference. **Literature.** The method follows [37], which reports reduced high-rate jitter [C-009]. **Alternatives.** Calibrating and evaluating on the same records could flatter a fit; with a single smooth curve per channel and the independent no-pile-up comparison the effect is small. **Standard practice.** The data split is not stated (P-20). **Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b; C-009
- **Summary:** Every plotted channel narrows, to near its pile-up-free reference.

### D-05: 47 ps at 1 Gcps

**Claim (verbatim).** "maintains 47 ps timing jitter at an aggregate count rate of 1 Gcps" (Abstract; Fig. 4c)

**Internal evidence.** The measured combined width is 83 ps raw and 62 ps after offline time-walk correction. 47 ps = √(62² − 30² − 27²), FW50%M. It depends on the approximate instrument widths: with the laser at 35 ps it is about 44 ps, at 25 ps about 50 ps. Timestamps were recorded one channel at a time (2 s each) with all 31 channels operating, then corrected and combined offline, because the TDC cannot transfer the full rate. A fine alignment at 1 Gcps was also applied. The abstract gives none of these conditions.

**Literature.** The cited 46 ps benchmark at 1 Gcps is itself an estimate, from single-nanowire data [C-002].

**Alternatives.** Slow drifts between channels during sequential recording would not appear in this combination.

**Standard practice.** State measured and derived widths together, and tail widths, since FW50%M ignores the tails the paper describes (P-16).

**Strongest reading.** With all 31 channels live at 1 Gcps total, offline-corrected per-channel records combine to 62 ps FW50%M including laser and TDC; subtracting their approximate widths suggests about 47 ps.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.3, Fig. 4c, App. C
- **Would settle it:** Measure the combined histogram at 1 Gcps with real-time correction and an instrument response measured with its uncertainty.
- **Summary:** Measured width is 62 ps; 47 ps is an offline, instrument-subtracted estimate from channels recorded in turn.

### D-06: Residual tail from laser

**Claim (verbatim).** "control measurements indicate that this residual asymmetry originates from the pulsed laser source rather than the SNSPD system." (Sec. 2.3)

**Internal evidence.** The controls are not shown.

**Literature.** Not cited.

**Alternatives.** Detector tail or reflections.

**Standard practice.** Show the laser response.

**Strongest reading.** Cannot be judged; the tail is also present in the pile-up-free data, so it is not from pile-up.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3
- **Would settle it:** Show the laser pulse measured with an independent fast detector.
- **Summary:** The control measurements are not in the paper.

### D-07: Thermal crosstalk below 1%

**Claim (verbatim).** "the thermal crosstalk probability falls below 1% when the normalized bias current is set to 0.77" (App. A, Fig. A1b)

**Internal evidence.** Fig. A1b reaches about 1% or less at 0.77. **Literature.** Operating below switching to limit crosstalk is described in [C-010]. **Alternatives.** The probability's definition is not given. **Standard practice.** Measured at the operating bias (P-19). **Strongest reading.** As written for the tested target and neighbours.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. A1b
- **Summary:** Fig. A1 shows the delayed peak vanishing at 0.77 Isw.

### D-08: Crosstalk delay

**Claim (verbatim).** "delayed by approximately 2-5 ns, arises from false detection events triggered by thermal crosstalk" (App. A, Fig. A1a)

**Internal evidence.** In Fig. A1a the photon peak is near −2.7 ns and the crosstalk maxima near −1.85 ns (Isw), −1.4 ns (0.90) and −1.0 ns (0.81), delays of about 0.9–1.7 ns (±0.2). Tails extend past 3 ns.

**Literature.** Not cited.

**Alternatives.** The quoted range may describe tails or other data.

**Standard practice.** Text matches figure (P-13).

**Strongest reading.** A broad delayed feature from about 1 ns to a few ns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. A1a
- **Would settle it:** State how the delay range was defined.
- **Summary:** Plotted peaks sit about 0.9–1.7 ns after the photon peak; only tails reach further.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
