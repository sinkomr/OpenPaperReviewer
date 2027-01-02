# Phase 3: Group B, Single-channel and efficiency performance

### B-01: Dead time and recovery from g2

**Check.** The autocorrelation rises between about 7 and 10 ns as stated. Basis: paper: Fig. 2a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** The autocorrelation rises between about 7 and 10 ns as stated.

### B-02: Per-channel means

**Check.** Bar heights read from Fig. 2d give a mean jitter of 17.2 ps and mean SDE of 2.40% (reading uncertainty about 0.2 ps and 0.03%), in agreement. Channels 7 and 30 are outliers in jitter (≈ 27 and 24 ps); the text discusses only Channel 7. All 32 channels enter the means, including Channel 25.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Summary:** Bar heights read from the figure reproduce the means.

### B-03: 17.1 ps at low count rates

**Claim (verbatim).** "The fabricated detector system with 32 nanowires achieves an average timing jitter of 17.1 ps at low count rates" (Abstract)

**Internal evidence.** 17.1 ps is the mean of 32 individual-channel widths taken with a 20 MHz femtosecond laser and an oscilloscope (Sec. 2.2), with Channel 1 at 21 µA, close to its switching current. The system as operated (31 channels, 0.77 Isw, TDC readout) gives 49 ps measured and 28 ps after subtracting laser and TDC at 5 Mcps (Fig. 3b), and about 26 ps at 3 Mcps (Fig. 3c). The abstract's wording attaches 17.1 ps to the "detector system"; the conclusion's "average channel timing jitter" is accurate.

**Literature.** No citation.

**Alternatives.** The gap between 17 and 26–28 ps is what lower bias, TDC readout and channel misalignment would produce, as Sec. 2.3 itself argues.

**Standard practice.** A system figure is quoted under system operating conditions (P-17).

**Strongest reading.** Individual channels, measured alone near their switching current, average 17.1 ps FWHM; the array operating in parallel reaches about 26–28 ps at low rate after instrument subtraction.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b, 2d, 3b, 3c
- **Would settle it:** Quote the system jitter at low rate under parallel operating bias beside the single-channel mean.
- **Summary:** Mean of one-channel-at-a-time measurements; the operating system measured 28 ps at 5 Mcps.

### B-04: Maximum SDE 75.1%

**Claim (verbatim).** "reaches a maximum SDE of 75.1%" (Abstract; Fig. 2f)

**Internal evidence.** Fig. 2f shows the TE curve saturating near 75.1% at high bias; the TE condition is stated in its caption and in Sec. 2.2. Fig. 2d's per-channel values sum to about 76%, consistent with it. No calibration method (power reference, attenuation, reflections, dark-count subtraction) or uncertainty is given, and it is not said whether channels were read together or summed from individual runs.

**Literature.** For comparison, a 32-nanowire array study defines SDE at the cryostat input port and quotes 78% ± 4% [C-002].

**Alternatives.** Counting thermal-crosstalk events near switching current (Fig. A1b) could raise an apparent efficiency; the TE curve stays flat there, so no such excess is visible.

**Standard practice.** Definition, calibration chain and uncertainty (P-3, P-5, P-18) are missing.

**Strongest reading.** As written, as a maximum (not operating-point) value for TE light. The missing calibration and uncertainty are a note.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract, Sec. 2.2, Fig. 2d, 2f; C-002
- **Summary:** TE plateau of Fig. 2f reaches 75.1%, consistent with the per-channel sum; calibration method and uncertainty are not given.

### B-05: Weak polarization dependence and its cause

**Claim (verbatim).** "This relatively weak polarization dependence is attributed to the incorporation of the SiO dielectric layer, which mitigates polarization sensitivity in the multilayer detector structure" (Sec. 2.2, Fig. 2f)

**Internal evidence.** 75.1/62.6 = 1.20. No device without the SiO layer and no simulation is shown; the same sentence adds that the multimode fibre also scrambles polarization.

**Literature.** No citation for this device.

**Alternatives.** Mode mixing in the fibre and the curved, lensed coupling would also lower the measured ratio; the paper names the former.

**Standard practice.** An optical simulation or control stack.

**Strongest reading.** The measured TE/TM ratio is 1.2; the split between causes is not determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, Sec. 2.2
- **Would settle it:** Optical simulation or measurement of the stack with and without the SiO layer.
- **Summary:** Ratio 75.1/62.6 = 1.20 stands; the role of the SiO layer has no control.

### B-06: Background fraction

**Check.** 300 kcps / 1 Gcps = 0.03%. Basis: paper: Sec. 2.2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.2
- **Summary:** 300 kcps / 1 Gcps = 0.03%.

### B-07: Origin of dark counts

**Claim (verbatim).** "This background is primarily associated with blackbody radiation entering through the room-temperature end of the MMF." (Sec. 2.2)

**Internal evidence.** Only DCR against bias is shown (Figs. 2c, A1c); no measurement with the fibre disconnected or filtered.

**Literature.** [29] is cited for filtering; it was not opened.

**Alternatives.** Intrinsic dark counts and stray room light give the same bias dependence.

**Standard practice.** A blocked-input comparison.

**Strongest reading.** The array's dark count rate is about 300 kcps; its origin is plausible but untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2
- **Would settle it:** Dark counts with the fibre capped at the cold end.
- **Summary:** No blocked-fibre or filtered measurement is shown.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
