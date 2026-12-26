# Phase 3: Group B, readout characterization

### B-01: Qi unchanged from 100 to 10 mK

**Check.** Fig. 3 left shows overlapping distributions, about 1.0e5 to 5.0e5, all above the 1e5 requirement the paper cites [14] (not opened). Resonator-by-resonator ratios would test a shift of 10-20%, which the histograms cannot exclude; that does not affect the noise requirement (P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3 left
- **Summary:** The two histograms overlap and all entries are above 1e5.

### B-02: White readout noise of 34 pA/√Hz

**Claim (verbatim).** "The median white noise level is 34 pA/√Hz" (Sec. III, p. 3; Fig. 3 right)

**Internal evidence.** The five visible traces level off between about 30 and 37 pA/√Hz. The caption's 3.8 µΦ0/√Hz with 34 pA/√Hz implies an input mutual inductance of 3.8e-6 × 2.07e-15 Wb / 34e-12 A = 231 pH, matching the 227 pH design value of [9] [C-009] (calculation).

**Literature.** [9] reports 45 pA/√Hz for the same chip family.

**Alternatives.** A gain error would rescale the noise; the agreement with the design inductance argues against a large one.

**Standard practice.** The number of channels behind the median, the averaging time and an uncertainty are not given (P-2, P-7). The measurement used the 4.8-5 GHz chip with TESs disconnected, not the 4.5-4.7 GHz chip used for Sec. IV.

**Strongest reading.** As claimed, for that chip with inputs disconnected.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3 right; Sec. III
- **Summary:** Plotted white levels of about 30-37 pA/√Hz and the quoted flux-noise equivalent agree.

### B-03: Noise minimum at 7.1 kHz ramp rate

**Check.** Only the 7.1 kHz spectra are given. The statement matters because Sec. V takes about 7 kHz as the limit on sample rate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III; no data shown
- **Would settle it:** Median white noise against ramp rate.
- **Summary:** Noise at other ramp rates is not shown.

### B-04: Noise comparable to earlier systems

**Check.** [5] [C-005] gives a median of 65 pA/√Hz per channel and [7] [C-007] 3.4 µΦ0/√Hz; the measured 34 pA/√Hz (3.8 µΦ0/√Hz) is at or below these.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005; C-007
- **Summary:** McCarrick et al. report 65 pA/√Hz and Szypryt et al. about 3.4 µΦ0/√Hz.

### B-05: Readout performs as expected

**Claim (verbatim).** "these measurements demonstrate that the readout system as implemented in our R&D setup maintains expected performance" (Sec. III, p. 3)

**Internal evidence.** Qi above 1e5 (B-01) and 34 pA/√Hz white noise (B-02).

**Literature.** Consistent with [5] and [9] [C-005, C-009].

**Alternatives.** Performance could differ with TESs and wiring attached; the pulse data show that the chain works then, but no noise spectrum with TESs connected is given.

**Standard practice.** Adequate for a functionality check.

**Strongest reading.** As claimed, for resonators and open-input noise.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Resonator Q and input noise match published values for this chip family.

## Group B summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
