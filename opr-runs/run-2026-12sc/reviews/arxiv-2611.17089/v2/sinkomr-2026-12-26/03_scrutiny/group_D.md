# Group D: Two-module prototype

### D-01: five resonances resolved

**Check.** Fig. 5 shows five dips at 871–928 MHz with the listed Q; five resonators are expected from the four devices.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** visible in the transmission scan.

### D-02: linewidth allows 60 resonators

**Claim (verbatim).** See registry. (Sec. V)

**Internal evidence.** Lowest Q = 33k at 881 MHz gives 26.7 kHz. 200 MHz / 60 = 3.3 MHz spacing, about 125 linewidths.

**Literature.** [16] [C-007] not opened.

**Alternatives.** The practical limit is scatter of fabricated frequencies and collisions, and loss along the line; linewidth is a necessary condition only. The paper mentions line loss but not frequency placement.

**Standard practice.** Measured versus design frequencies.

**Strongest reading.** Linewidths do not limit 60 resonators in 200 MHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V, Fig. 5
- **Would settle it:** design-to-measured frequency scatter across chips.
- **Summary:** linewidth is not the binding constraint on channel count.

### D-03: coincidence and single rates

**Claim (verbatim).** See registry. (Sec. V)

**Internal evidence.** No coincidence window, pairing, threshold or histogram of time differences. It is unclear which channels enter "coincident".

**Literature.** None.

**Alternatives.** Accidentals (small if rates are tens per second and the window is milliseconds, but the window is not given); phonons shared between two KIDs on the double-KID wafer; electrical crosstalk.

**Standard practice.** State the window and show the time-difference distribution (P-13).

**Strongest reading.** Coincident signals are frequent.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V
- **Would settle it:** the coincidence definition and Δt histogram.
- **Summary:** rates quoted without the definition that sets them.

### D-04: multiplexed operation demonstrated

**Claim (verbatim).** See registry. (Sec. V)

**Internal evidence.** Besides the scan, the paper reports coincidences between KIDs viewing one crystal, which requires simultaneous readout, and spectra from one channel. Identification of resonances alone would not show operation; the coincidences do. No per-channel noise or crosstalk figure is given.

**Literature.** Not needed.

**Alternatives.** Crosstalk producing coincidences: not quantified; the source peak and background lines show that at least the plotted channel sees crystal light.

**Standard practice.** Noise of each channel alone and multiplexed (P-13); optional for a first demonstration.

**Strongest reading.** Five KIDs on a chained feedline were read out together at prototype scale.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** simultaneous readout is evidenced, though channel performance is shown for one channel only.

### D-05: 40K and 208Tl features

**Check.** Fig. 6 shows bumps at the marked energies in both runs, with a scale fixed only at 662 keV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** both lines visible.

### D-06: resolutions from background-subtracted fits

**Claim (verbatim).** See registry. (Sec. V)

**Internal evidence.** In Fig. 6 the black curve runs along the unsubtracted source histogram. A refit of the digitized spectra agrees with the inset Gaussian (σ = 67.9 keV equivalent) plus the background histogram (rms difference 0.012 counts), so it is consistent with the text (a free Gaussian matches nearly as well, rms 0.014); the caption does not say that background is included. Subtracted-spectrum Gaussian fits over 600–740 to 540–820 keV give FWHM/μ = 23–27 %, around the quoted 24.14 %. Fig. 3 is subtracted as stated.

**Literature.** Not needed.

**Alternatives.** Fit directly to the source spectrum: would give about 27–34 % and does not match the inset.

**Standard practice.** State fit range and what the curve shows (P-5).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the inset values fit the subtracted spectrum; the fit-range systematic (about ±2 points) exceeds the 0.55 quoted.

### D-07: about 120 keV despite larger crystals

**Claim (verbatim).** See registry. (Sec. V)

**Internal evidence.** 122 keV is the best of five channels, a narrow-feedline design not used in the small-crystal test (90 keV, BGO, standard device). The paper says "preliminary" and "best-performing". No noise value or other channel is given.

**Literature.** Not needed.

**Alternatives.** Light yield in a 10 cm bar depends on position; a source-calibrated keV scale is an average over illuminated positions, so the threshold for events at the far end can be higher.

**Standard practice.** All channels, and the threshold against position (P-13).

**Strongest reading.** One channel reaches a nominal 122 keV for the calibration geometry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** stated with "nominal", and the section says it is the best channel.

### D-08: conclusion on the prototype

**Claim (verbatim).** See registry. (Sec. VI)

**Internal evidence.** Figs. 5 and 6. The conclusion drops "best-performing channel": "the larger prototype ... reconstructs the 137Cs photopeak with an estimated threshold of 122 keV". Table III and Sec. V carry that restriction. No other channel is shown, no system (OR or summed) threshold, no efficiency.

**Literature.** Not needed.

**Alternatives.** Other channels may be much worse; position dependence as in D-07.

**Standard practice.** Performance of every channel or of the combined module (P-6, P-13).

**Defence.** The restriction is stated in Sec. V ("best-performing light detector"), the Fig. 6 caption and the Table III caption, and the closing sentence of Sec. VI claims only feasibility. The omission in Sec. VI is a wording point.

**Strongest reading.** All five resonances are seen, and the best channel reconstructs the photopeak with a nominal 122 keV threshold.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** true of the best channel, as Sec. V, Fig. 6 and Table III state; the conclusion should repeat that restriction.

## Group D summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-04, D-08
- Registry changes made in this phase: none
