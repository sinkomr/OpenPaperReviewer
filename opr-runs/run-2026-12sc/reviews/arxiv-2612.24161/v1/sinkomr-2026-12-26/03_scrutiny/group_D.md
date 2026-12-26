# Scrutiny, group D: Weak-signal sensing

### D-01: Detection of a 1.8 µV tone

**Claim (verbatim).** "detection of weak signals down to 1.8 microvolt RMS ... or 0.12 nanoampere RMS" (Abstract; Fig. 3c)

**Internal evidence.** Fig. 3c shows a line at 9993 Hz about seven times the typical noise in the 1.8 µV spectrum and none in the DC reference. 1.8 µV / 14.6 kΩ = 0.123 nA, consistent. The amplitude is a generator setting with nominal −60 dB attenuation; no calibration at the heater is described and R = 14.6 kΩ is not explained (P-5). Two unexplained lines (≈9992.4, ≈9994.35 Hz) reach about half the signal height.

**Literature.** Not applicable.

**Alternatives.** Direct pickup of the generator in the counter chain is not excluded by a run with the device bypassed (P-6); the DC reference has no AC drive.

**Standard practice.** Amplitude calibration, a drive-on/device-off control, amplitude series.

**Strongest reading.** A tone of nominal 1.8 µV is detected after 250 s integration.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** A clear line at the drive frequency; amplitude is nominal.

### D-02: Noise densities

**Claim (verbatim).** "with 92 nV/√Hz voltage noise or ... with 0.63 pA/√Hz current noise" (Abstract; Fig. 3c box)

**Internal evidence.** The two numbers are related by the stated R = 14.6 kΩ. 92 nV/√Hz / 14.6 kΩ = 6.3 pA/√Hz, ten times 0.63 pA/√Hz; 0.63 pA/√Hz × 14.6 kΩ = 9.2 nV/√Hz. They cannot both hold (P-12).

Neither agrees with Fig. 3c. With T = 250 s the resolution bandwidth is about 1/T = 4 mHz. The 1.8 µV line stands about 7 times above the typical noise, so e_n ≈ 1.8 µV × √250 s / 7 ≈ 4 µV/√Hz (about 0.3 nA/√Hz). Reading uncertainty and window or amplitude conventions change this by perhaps a factor of 2, not 40. The 1.1 µV trace (signal about 3 times noise) agrees. At 92 nV/√Hz that signal would stand ~200 times above noise, yet it is barely visible. The calculation behind the numbers, and the FFT window and normalisation, are not given (P-8).

**Literature.** Not needed.

**Alternatives.** A different R, a noise figure of one amplifier stage, or a different reference point might explain a number; the paper states none of these. Dividing a signal amplitude by √250 s gives numbers of this order (1.8 µV gives 114 nV/√Hz), but that is not a noise density: the floor in one frequency bin has to be multiplied by √T.

**Standard practice.** Noise density read from the calibrated spectrum floor, referred to one stated input.

**Strongest reading.** No noise density can be taken from the paper as stated.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: abstract; Fig. 3c
- **Would settle it:** The calibrated noise spectrum with window, bandwidth and input reference.
- **Summary:** The pair differ tenfold from R, and Fig. 3c implies a far higher noise floor.

### D-03: 1.1 µV signal

**Check.** In the 1.1 µV trace the value at 9993 Hz (≈5.0e-4) is about equal to nearby noise peaks (≈4.5-4.9e-4) and to the largest DC-reference peaks (≈5.6e-4). With the frequency known in advance it is suggestive; it is not a detection without repeats or a stated threshold (P-9, P-16). The abstract quotes 1.8 µV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** Repeats or longer integration showing the line above a stated detection threshold.
- **Summary:** The line is not distinguishable from noise peaks.

### D-04: Amplifier noise floor

**Check.** The estimate is only in the unavailable supplement; bandwidth is not stated.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** Supplementary section 4.
- **Summary:** Supplement not available.

### D-05: Suitability for spin-qubit readout

**Claim (verbatim).** "The shunted hTron enables the transduction of these low frequency, low amplitude signals into easily measurable oscillatory outputs, making it well suited for qubit readout applications" (p. 6)

**Internal evidence.** The only sensitivity data use a 9993 Hz tone and 250 s integration. No single-shot time, bandwidth, back-action or dissipated power is measured, and the noise figures are inconsistent (D-02).

**Literature.** The cited HBT readout work resolves spin states within microseconds, with input noise of 15-30 fA/√Hz and ≈6 µs integration [C-004]. Even the paper's lowest figure, 0.63 pA/√Hz, is over 20 times higher.

**Alternatives.** Not applicable.

**Standard practice.** A readout proposal compares noise, bandwidth and power with a qubit sensor's signal (P-19).

**Strongest reading.** The device turns a slow small signal into a rate change; suitability for qubit readout is a proposal not yet supported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-004
- **Would settle it:** Single-shot SNR at microsecond times with a sensor-like source, and dissipated power.
- **Summary:** No readout-relevant speed, noise or power is shown.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
