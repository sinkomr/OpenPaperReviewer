# Phase 3: Group B: Receiver and characterization

### B-01: Image rejection

**Check.** The image band for RF 239–247 GHz is 223–231 GHz, where the purple curve in Fig. 3 lies near or below −24 dB, and near −40 dB at 227 GHz (image of 242.95 GHz), consistent with the 39.35 dB quoted in Sect. 4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3 shows image-band transmission to the USB port below the bound; 10^-2.4 = 0.40%.

### B-02: Filter scheme advantage

**Check.** Hasegawa et al. [C-011] report IRR ≥ 25 dB with no fluctuation above 1 dB over a season; Asayama et al. [C-012] report > 25 dB at 110 GHz. Only abstracts were read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Abstracts of the cited works report ≥25 dB, stable rejection.

### B-03: LO frequency accuracy

**Check.** 4e-8 × 235 GHz = 9.4 kHz. The line spans about 160 kHz, so even a several-fold worse reference would not matter. The data sheet [C-013] could not be opened, and the analyzer's own reference is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 4e-8 × 235 GHz = 9.4 kHz, small against a ≈160 kHz line.

### B-04: Effective aperture

**Check.** π(3.55 mm)² = 39.6 mm²; 18.4/39.6 = 46.5%. The simulation is compared with a measured beam (B-05). Measured points stop near ±9°, so the shoulders of the simulated E-plane pattern are not tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with 7.1 mm aperture; beam checked by measurement.

### B-05: Beam validation

**Check.** From the printed values: E 0.5/12.3 = 4.1% (0.5/12.8 = 3.9%), H 0.3/13.4 = 2.2%. Unrounded widths could give 4.3%. Fig. 4 shows measurement and simulation overlapping.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Printed widths give about 4%, compatible with rounding.

### B-06: Gain and noise temperature

**Check.** Read from Fig. 4: G = 1.65–1.93e6 (62–63 dB, 'approximately 60 dB'), T_rx ≈ 141 ± 3 K. The loads' position relative to window and plate is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4 shows G ≈ 1.8e6 (62.6 dB) and T_rx ≈ 141 K.

### B-07: Comparison with amplifiers

**Claim (verbatim).** "It is substantially lower than the noise temperatures of the commercial amplifiers, such as that in Ref. [12]." (Sect. 3)

**Internal evidence.** 140 K against the quoted >860 K would be a factor of 6.

**Literature.** The comparison rests wholly on [12] [C-009], which could not be opened.

**Alternatives.** Cooled InP amplifiers would be a closer comparison than a room-temperature module; the paper does not discuss them.

**Standard practice.** A like-for-like comparison would state operating temperatures and reference planes.

**Strongest reading.** The measured 140 K stands (B-06); the comparison is unchecked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sects. 1, 3
- **Would settle it:** Open [12] and state its operating temperature.
- **Summary:** Depends on the unopened vendor figure; also compares a cooled receiver with a room-temperature part.

### B-08: Isolator

**Claim (verbatim).** "The isolator suppressed standing waves between the SIS mixer and the HEMT amplifier." (Sect. 2)

**Internal evidence.** Asserted; no comparison is shown.

**Literature.** Using an isolator for this is ordinary practice.

**Alternatives.** A smooth passband could also come from the 20 kHz rebinned span being much narrower than any standing-wave period.

**Standard practice.** A purpose statement needs no control; 'was included to suppress' would be fully supported.

**Strongest reading.** The isolator was installed for this purpose.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sect. 2
- **Would settle it:** Passband ripple with and without the isolator, or wording it as design intent.
- **Summary:** No measurement with and without the isolator is shown.

## Group B summary

- Verdicts: 6 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-06
- Registry changes made in this phase: none
