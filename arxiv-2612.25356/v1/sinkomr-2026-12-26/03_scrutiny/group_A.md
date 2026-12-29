# Group A: samples, transport and measurement

### A-01: device dimensions

**Claim (verbatim).** "The resulting test structures had channel thicknesses of 10 nm - 100 nm and lengths of 1 µm to 15 µm." (p. 6)

**Internal evidence.** Section 4.1 lists length × width: 1 µm × 50 nm, 15 µm × 100 nm, 15.2 µm × 264 nm and 1.5 µm × 3.73 µm. Lengths span 1–15.2 µm, so the claim as quoted holds. Thickness is given only as a range, not per device.

**Alternatives.** Not applicable.

**Standard practice.** Per-device thickness, width and length are needed to compare noise levels and heating (P-17, P-24). Note also that the K0.3MoO3 channel is 2.5 times wider than long, so the title's and abstract's word "nanowire" does not describe that device.

**Strongest reading.** The stated ranges are consistent with the listed dimensions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ranges match the listed lengths; the 3.73 µm wide K0.3MoO3 channel is not a nanowire and no per-device thickness is given.

### A-02: different transition temperatures and band structures

**Check.** Figures 2a–5a show anomalies at the stated temperatures (the K0.3MoO3 derivative peak reads about 176 K against the label 179 K, within the breadth of the peak); Table I gives the literature parameters.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Resistivity anomalies and literature values show four distinct CDW systems.

### A-03: contact resistance separated

**Claim (verbatim).** "The contact resistance was separated from the channel resistance by comparing two-probe and four-probe measurements." (p. 6)

**Internal evidence.** Asserted only. No contact resistance, channel resistance or their ratio is given for any device. The noise conversion on p. 23 uses the differential resistance and voltage "of the device", which reads as a two-terminal noise measurement including contacts.

**Alternatives.** If contacts add noise or are non-linear, the measured SI/I² is a weighted mix of contact and channel noise, weighted by the squares of their resistance fractions, and the weights change with bias as the channel resistance falls. This could mimic part of the reduction.

**Standard practice.** Four-terminal noise, a length series, or at least contact fractions (P-25).

**Strongest reading.** Both transport configurations were available; the paper does not show what they gave.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, p. 23
- **Would settle it:** contact and channel resistances of each device against bias, and whether the noise was measured with two or four terminals.
- **Summary:** No contact values are shown although the noise result could depend on them.

### A-04: threshold fields

**Check.** 86 mV/1 µm = 860 V/cm; 14.4 mV/15 µm = 9.6 V/cm; 54 mV/15.2 µm = 35.5 V/cm; 38 mV/1.5 µm = 253 V/cm. The spectrum field labels in Figs. 2c–5c agree with V/L as well.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All four values recompute from VT and length.

### A-05: thresholds above bulk, scaling with cross-section

**Claim (verbatim).** "These values are above those reported for bulk devices, in agreement with the expected scaling with the nanowire cross-sectional area." (p. 13)

**Internal evidence.** No bulk value, reference, cross-sectional area or scaling law is given. One device per material cannot show a scaling.

**Alternatives.** Differences in impurity content, contacts or temperature also move VT.

**Standard practice.** Cite the bulk values and the scaling being invoked (P-12).

**Strongest reading.** Thresholds may be higher than bulk; this is asserted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 13
- **Would settle it:** bulk ET values with references and the thickness dependence used.
- **Summary:** No bulk values, references or areas are given.

### A-06: K0.3MoO3 commensurate at 100 K

**Claim (verbatim).** "Upon further cooling, the material enters a commensurate CDW phase at T = 100 K [49]." (p. 13)

**Internal evidence.** Table I of the paper gives qb = 0.748 at 100 K, which is not the commensurate value 0.75.

**Literature.** A review of the field states that 1 − qb reaches "an incommensurate value very near to 0.75 at 100 K, remaining constant below 100 K, without any detectable incommensurate-commensurate transition" [C-003]. Ref. 49 was not opened. The question has been discussed in the literature; some later work speaks of an approach to commensurability.

**Alternatives.** Not applicable.

**Standard practice.** Table and text should agree (P-3).

**Strongest reading.** q approaches 0.75 near 100 K and stops changing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; C-003
- **Would settle it:** the statement in ref. 49, set against later diffraction work.
- **Summary:** The paper's own qb = 0.748 and a review say the CDW stays incommensurate.

### A-07: NbS3 TP0 ≈ 470 K

**Claim (verbatim).** "TP0 ≈ 470" (Table I)

**Internal evidence.** A literature entry; nothing in the paper measures it.

**Literature.** Ref. 38, one of the three cited, read as its preprint, gives TP0 ≈ 620–650 K [C-005]. Refs. 39 and 40 were not opened; the value may come from a later revision in ref. 40.

**Alternatives.** Not applicable.

**Standard practice.** Say which reference gives which value.

**Strongest reading.** A value of 460 K is used elsewhere by overlapping authors [C-001]; its primary source was not read.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** the value and method in ref. 40.
- **Summary:** One cited source gives 620–650 K; the others were not opened.

### A-08: 10 Hz consistency check

**Claim (verbatim).** "The current-dependent noise trends and extracted scaling exponents were verified to be consistent with those obtained at a fixed frequency of 10 Hz." (p. 24)

**Internal evidence.** No 10 Hz data or exponents are shown.

**Alternatives.** A 4–25 Hz geometric mean of spectra with changing slope or Lorentzian bumps can give trends that depend on the window.

**Standard practice.** Show the comparison (P-16).

**Strongest reading.** The spectra in Figs. 2c–5c are consistent in order of magnitude with the panel d points at 10 Hz.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 24
- **Would settle it:** exponents from the 10 Hz data beside those from the band average.
- **Summary:** The check is stated but not shown.

## Group A summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
