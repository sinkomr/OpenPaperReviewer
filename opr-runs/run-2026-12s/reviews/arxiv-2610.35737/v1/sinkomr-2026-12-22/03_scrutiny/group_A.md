# Group A: Sensor and measurement principle

### A-01: Effective area 0.080 µm² is a third larger than the SEM 0.06 µm²;

**Claim (verbatim).** "in good agreement with the geometrical area of the device as obtained from SEM imaging" (Sec. 2, p. 3)

**Internal evidence.** Φ0/(Bosc sin 66°) = 2.068e-15 Wb / (0.0283 T × 0.9135) = 8.0e-14 m² = 0.080 µm², as printed. Against 0.06 µm² this is 33% larger. No uncertainty is given on either area.

**Literature.** None needed.

**Alternatives.** Flux focusing by the Nb electrodes and London penetration normally enlarge the effective area of a nano-SQUID; this would explain the difference, but the paper does not say so.

**Standard practice.** An uncertainty on the SEM area and tilt angle (P-2).

**Strongest reading.** The period corresponds to an effective area of 0.08 µm², of the order of the geometric area.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2, p. 3
- **Would settle it:** Uncertainties on both areas, or an estimate of flux focusing.
- **Summary:** Effective area 0.080 µm² is a third larger than the SEM 0.06 µm²; agreement is only rough.

### A-02: Plateaus fall at nΦ0f within reading precision, as the AC Josephson

**Claim (verbatim).** "The resulting Shapiro steps provide a direct measure of the microwave frequency" (Introduction, p. 3; Fig. 1c)

**Internal evidence.** At 2.873 GHz, Φ0 f = 5.94 µV; the plateaus in Fig. 1c sit on the grey lines at about 6, 12 and 18 µV. They are rounded and sloped, so precision from the IV curves is perhaps a few percent; the paper quotes none.

**Literature.** The AC Josephson relation is established; [31] reads frequencies the same way [C-001].

**Alternatives.** A different frequency assignment (subharmonic steps) would need plateaus at fractions of Φ0 f, not seen.

**Standard practice.** A measurement of an unknown tone and a stated frequency precision would be normal; the tone here is known in advance. The resonance spectroscopy of Fig. 2d reads frequency from the source, not from the steps.

**Strongest reading.** Shapiro steps identify the drive frequency when the drive is strong enough to resolve them.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c, Fig. 6
- **Summary:** Plateaus fall at nΦ0f within reading precision, as the AC Josephson relation requires.

### A-03: The coupled drive is obtained as an effective SQUID current; the paper

**Claim (verbatim).** "and a means to quantify the coupled microwave power, using only low-frequency electrical readout" (Introduction, p. 3)

**Internal evidence.** Ic suppression grows with drive amplitude (Fig. 1d). The paper states that the coupling factor between waveguide field and SQUID current is "a priori unknown" (p. 5) and obtains Iµw by matching to RSJ. Fig. 8 shows that the coupling varies strongly with frequency. No uncertainty is given.

**Literature.** [31] also extracts received power by fitting a junction model and reports an attenuation coefficient for its system [C-001].

**Alternatives.** The Ic suppression could include a heating part at high power; the persistence of sharp steps argues that it is small.

**Standard practice.** A calibration of SQUID current against a known field or power at each frequency (P-9).

**Strongest reading.** At a fixed position and frequency the readout measures the microwave drive coupled into the SQUID, as an effective current from the RSJ model. The paper states that the conversion from waveguide field is "a priori unknown" (Sec. 2, p. 5) and claims no calibration of it here.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, p. 5; paper: Fig. 1d; paper: SI 7.3, p. 13
- **Summary:** The coupled drive is quantified as an effective SQUID current; the paper states that its relation to the field at the sample is unknown.

### A-04: The junction timescale allows 1–20 GHz; the assembled probe was shown

**Claim (verbatim).** "the device is ideally suited for probing the 1–20 GHz frequency range targeted in many of the aforementioned applications" (Sec. 2, p. 4)

**Internal evidence.** Vc/Φ0 = 199 µV / 2.068e-15 Wb = 96.2 GHz, as printed. Data exist at 2.873 GHz, about 4.10 GHz and a 2 to 6 GHz sweep (Fig. 8).

**Literature.** [47] is a book and was not opened.

**Alternatives.** The limit of the usable band is set by probe and wiring coupling (Fig. 8), not by fc.

**Standard practice.** A transfer function over the claimed band.

**Strongest reading.** The junction itself is not the bandwidth limit below about 20 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, p. 4; paper: Fig. 8
- **Would settle it:** A response calibration from 1 to 20 GHz.
- **Summary:** The junction timescale allows 1–20 GHz; the assembled probe was shown to respond only at a few frequencies up to 4.1 GHz.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
