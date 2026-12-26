# Group B: Nyquist zones and loopback noise

### B-01: RF mode choice

**Check.** Calculation: at fs = 5 GSPS (inferred) the NRZ response |sinc(f/fs)| has a null at 5 GHz, while the mix-mode response sin^2(u)/u, u = pi f/(2 fs), is within 0.9 dB over 2.6 to 4.9 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1 left
- **Summary:** Follows from the DAC output transfer functions.

### B-02: which converter limits

**Claim (verbatim).** "When properly configured the D/A however is not the limiter in signal to noise for the readout system and is instead the A/D." (Sec. 2.2)

**Internal evidence.** No ADC-only or DAC-only noise measurement, level sweep or noise budget is shown. The loopback comparison changes DAC mode, band and RF path gain together, and the input levels at the ADC in the two modes are not given. A 1 dB difference is compatible with either converter limiting.

**Literature.** C-001 sets the requirement from ADC effective bits and says available ADC and DAC chips can meet it; it does not measure which converter limits.

**Alternatives.** The DAC or the RF chain noise could set the floor; programmable RF gain could hide a DAC power change. Nothing in the paper excludes these.

**Standard practice.** A level sweep at the ADC, or a budget of ADC, DAC and RF-board noise (P-6).

**Strongest reading.** Changing from NRZ to RF mode changes the median loopback phase noise by about 1 dB.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2, Fig. 1
- **Would settle it:** Loopback noise against ADC input level at fixed DAC output, in both modes.
- **Summary:** No measurement separates DAC noise from ADC noise.

### B-03: DAC response numbers

**Check.** Calculation at fs = 5 GSPS: mix-mode gain is -3.7, -2.8 and -3.7 dB at 2.6, 3.5 and 4.9 GHz (spread 0.9 dB, peak 2.8 dB below NRZ at DC). NRZ sinc droop from 0 to 2.5 GHz is 3.9 dB. Band-median to band-median the power difference is nearer 1.7 dB, which is worth saying.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.2, Fig. 1 left
- **Summary:** Agrees with the ideal transfer functions.

### B-04: noise agreement between modes

**Claim (verbatim).** "The median phase noise performance in white noise and 1/f knees are within 1 dB" (Sec. 2.2)

**Internal evidence.** Read from Fig. 1 right: high-frequency levels about -100.2 (FIRESS) and -99.3 dBc/Hz (PRIMAger), 0.9 dB apart. Raw spectra differ by about 0.8 dB at 1 Hz, 1.5 dB near 1.15 Hz and 1.8 dB near 1.9 Hz. A knee is a frequency, so a knee difference cannot be given in dB.

**Literature.** None needed.

**Alternatives.** Scatter of the median at low frequencies, where few spectral averages exist, could account for part of the 1 to 2 Hz difference.

**Standard practice.** Knee frequencies and white levels quoted separately with the number of averages (P-3).

**Strongest reading.** The median white levels of the two modes agree to about 1 dB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1 right
- **Would settle it:** Fitted white level and knee frequency for each curve, with uncertainties.
- **Summary:** White levels differ by about 1 dB; low-frequency raw spectra differ by up to about 2 dB, and a knee is a frequency.

### B-05: comparable flight performance

**Claim (verbatim).** "ensures the readout electronics will provide comparable performance for both instruments" (Sec. 2.2)

**Internal evidence.** Fig. 1 right is a warm front-panel loopback. It excludes the cryogenic chain, the flight tone count, tone-power spread and resonator loading.

**Literature.** C-001 writes the noise as a sum including tone count, crest factor and bias-power variation; these can differ between bands.

**Alternatives.** Band-dependent cable loss, amplifier gain or bias-power spread could separate the two instruments in flight.

**Standard practice.** Loopback through a representative cold chain at the flight tone count (P-13).

**Strongest reading.** In warm loopback at 410 tones the two modes have median noise within about 1 dB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1 right
- **Would settle it:** The same comparison at 1008 tones with each instrument's RF path and attenuation.
- **Summary:** Shown for warm loopback at 410 tones, not for flight operation.

### B-06: knee below 0.1 Hz

**Claim (verbatim).** "When removing the top three common modes from a principle component analysis the 1/f knee pushes below 0.1 Hz" (Fig. 1 caption)

**Internal evidence.** The bins in Fig. 1 right are spaced about 0.145 Hz and the first nonzero bin is at about 0.14 Hz; the line drawn left of it joins to the zero-frequency point. The 3-modes-removed curves are flat down to that bin, so they bound the knee at no more than about 0.14 Hz. A value below 0.1 Hz is not measured.

**Literature.** C-001 asks for 1/f sub-dominant above 5 Hz after common-mode removal, which the flat curves satisfy with a wide margin.

**Alternatives.** Drift could rise again below the first bin; the data cannot exclude it.

**Standard practice.** A record several times longer than the inverse of the lowest quoted frequency (P-14).

**Strongest reading.** After removing three common modes no 1/f rise is seen down to about 0.15 Hz.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1 right
- **Would settle it:** A spectrum from a longer record that resolves 0.01 to 0.1 Hz.
- **Summary:** The plotted spectra have no measured point below about 0.14 Hz.

### B-07: white noise level

**Check.** Read from Fig. 1 right: about -100.2 (FIRESS) and -99.3 dBc/Hz (PRIMAger). C-001 reports -105 dBc/Hz at 100 tones; scaling by 10 log10(4.1) gives -98.9 at 410 tones, consistent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1 right
- **Summary:** Both modes-removed curves sit at about -99 to -100 dBc/Hz.

### B-08: similar noise level

**Check.** Fig. 1 right shows median spectra for 410 tones in each mode, about 0.9 dB apart in the white region. As a statement about loopback levels this holds.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1 right
- **Summary:** The two median curves agree to about 1 dB at high frequency.

### B-09: meets the noise requirement

**Claim (verbatim).** "that meets the median noise requirements" (Sec. 4)

**Internal evidence.** The paper states no requirement value, tone count or margin anywhere. The measurement is at 410 tones.

**Literature.** C-001 (the paper's ref. [12]) requires digital system noise, without the bias-power-variation term, below -95 dBc/Hz, with each chain reading 1008 detectors, and gives noise rising as 10 log10(Ntones). The same source extrapolates its own 100-tone FIRESS loopback (-105) to -95 dBc/Hz at 1008 tones, at the requirement with no margin; the new data sit about 1.3 dB below that line. Applying the law here: 10 log10(1008/410) = 3.9 dB, so -100.2 becomes -96.3 dBc/Hz (FIRESS, 1.3 dB margin) and -99.3 becomes -95.4 dBc/Hz (PRIMAger, 0.4 dB margin), with about 0.2 dB reading uncertainty. The paper's own numbers therefore do not contradict the claim.

**Alternatives.** At the flight tone count the crest factor, quantization and tone power could depart from the 10 log10(N) law; the RF board may or may not have been in the loop (not stated). The median also leaves half of the tones noisier.

**Standard practice.** The requirement quoted beside the data, and a measurement at the flight tone count or a stated scaling (P-13).

**Strongest reading.** At 410 tones in loopback the median noise is -99 to -100 dBc/Hz; if it scales as ref. [12] assumes, it meets -95 dBc/Hz at 1008 tones, narrowly for PRIMAger.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1 right, Sec. 4; C-001
- **Would settle it:** Loopback spectra at 1008 tones plus blind tones in both modes, with the RF boards in the path, against the stated requirement.
- **Summary:** No requirement is stated; against the cited design's -95 dBc/Hz at 1008 tones, compliance rests on an unshown extrapolation with 0.4 to 1.3 dB margin.

### B-10: meets the 1/f requirement

**Check.** The claim continues the sentence on requirements. C-001 asks for 1/f below the white level above 5 Hz after common-mode removal; the black and red curves of Fig. 1 right are flat down to about 0.14 Hz. The requirement itself should be stated in the paper.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1 right; C-001
- **Summary:** After common-mode removal no 1/f rise is seen down to about 0.15 Hz, well inside the cited design's requirement.

## Group B summary

- Verdicts: 5 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-08
- Registry changes made in this phase: none
