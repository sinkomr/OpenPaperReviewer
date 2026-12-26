# Group A: Device response and jitter

### A-01: saturated IDE

**Check.** Fig. 1a shows flat normalized PCR at 532–1550 nm; at 1550 nm it is within a few percent of its maximum from about 510 to 665 µA. A plateau is the accepted indicator of saturated IDE (the same criterion as ref. 14 [C-001]). The temperature of this measurement is not stated (P-9).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All four wavelengths reach flat plateaus over more than 100 µA.

### A-02: every absorbed photon clicks

**Claim (verbatim).** "In this saturated regime, every photon absorbed by the superconducting strip triggers a detection pulse." (p. 3)

**Internal evidence.** The only evidence is the normalized plateau. Counts are normalized to their own maximum, so the absolute value is not measured.

**Literature.** Reading a plateau as near-unity IDE is common practice (ref. 14 uses 'near-unity IDE' [C-001]).

**Alternatives.** A plateau at an IDE below one (for example, part of the illuminated width or the taper never firing) would look the same after normalization.

**Standard practice.** An absolute calibration would be needed for 'every photon' (P-2).

**Strongest reading.** The internal efficiency is saturated in bias current, and is plausibly near unity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a
- **Would settle it:** An absolute IDE measurement with calibrated absorbed flux.
- **Summary:** A plateau indicates saturation; it does not measure that IDE equals one.

### A-03: 13.2 and 20.4 ps jitter

**Claim (verbatim).** "slew-rate-corrected timing jitter of 13.2 ps at 532 nm and 20.4 ps at 1550 nm" (abstract; p. 4; Fig. 1b)

**Internal evidence.** Fig. 1b shows histograms whose fitted half-maximum widths read about 13.5 ± 0.5 and 21 ± 1 ps, consistent with the labels. The phrase 'slew-rate-corrected' is used in the abstract, p. 4 and the caption, but neither the text nor Methods says what was done. No instrument response, event number or uncertainty is given. The caption gives 645 µA; threshold, temperature and spot position are not given. The 532 nm data have a shoulder at +20 to +30 ps that the fit does not follow. The arXiv listing's abstract gives 20.5 ps where the PDF gives 20.4 ps. Uncorrected widths elsewhere are much larger (about 35 ps at −20 mV in Fig. 2b; 48.8 and 28.4 ps in Fig. 3), at conditions that may differ.

**Literature.** Ref. 14, on 20 µm WSi wires with a related readout, reports uncorrected system jitter of about 50 ps without rails and about 35 ps at the best rail current, and lists a time-tagger contribution of 13.6 ps [C-001]. Its setup differs, so this does not contradict the present values; it shows how strongly they depend on the unstated processing and electronics.

**Alternatives.** The narrow width could partly reflect the correction itself (for example, event-by-event time-walk removal or selection of one slew class). Nothing in the paper shows which.

**Standard practice.** Jitter claims normally give the IRF, the processing and both raw and corrected widths (P-8).

**Strongest reading.** With an undescribed slew-rate correction, latency histograms of about 13 ps (532 nm) and 21 ps (1550 nm) FWHM were obtained at 645 µA.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1b, pp. 4, 14
- **Would settle it:** The correction algorithm, the uncorrected histograms at the same bias, and the instrument response function.
- **Summary:** Figure shows these widths, but the correction that defines them is not described.

### A-04: comparable to narrower detectors

**Claim (verbatim).** "Despite its increased width and use of only room-temperature amplifiers, the slew-rate-corrected jitter remains sub-30 ps, rivaling the performance of much narrower devices." (Fig. 1b caption)

**Internal evidence.** Sub-30 ps follows from A-03. No narrower device or value is given.

**Literature.** Cryogenic-amplifier NbN nanowires reach a few ps (Korzh et al. [C-004]); 'rivaling' therefore needs the class of comparison to be stated.

**Alternatives.** Not applicable.

**Standard practice.** State the reference values compared against.

**Strongest reading.** The corrected jitter is below 30 ps with room-temperature amplification.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; C-004
- **Would settle it:** A table of comparable narrow WSi detectors with their widths, readout and jitter.
- **Summary:** Sub-30 ps follows from Fig. 1b; no narrower device is named for the comparison.

### A-05: high SNR from wide strips

**Check.** Bias currents of 400–660 µA (Fig. 1a) and clean ≈0.3 V pulses with a room-temperature amplifier (Fig. 2a, Methods) support this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Pulses of about 0.3 V with room-temperature amplification.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
