# Phase 3: Group D

### D-01: Unequal MDC widths

**Check.** Fig. 4 widths at E_F range from 0.0052 to 0.0134 Å⁻¹ (vector data).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Visible directly in the curves.

### D-02: Weak energy dependence at 40 and 50% Te

**Check.** Fig. 5b, c: widths change by about 20% or less over 0.1 eV. "Not significant" for the left-right difference has no uncertainty behind it (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b, c
- **Summary:** The fitted widths are nearly flat.

### D-03: Left-right asymmetry at 24% Te

**Claim (verbatim).** "In the low-Te-concentration sample shown in panel (a), we observe a larger difference in the widths of the left and right bands, with the right band being approximately three times wider than the left."

**Internal evidence.** Fig. 5a (vector data): positive k 0.0154, negative k 0.0062 Å⁻¹, ratio 2.5. Fig. 4, also 24% Te at E_F, shows the opposite: negative k 0.0134, positive k 0.0053 Å⁻¹. The dispersions of Fig. 3 show both senses at two spots: right branch broader in (a) (0.015 against 0.009 Å⁻¹), left branch broader in (b) (0.015 against 0.007 Å⁻¹). Fig. 1d has the right branch broader.

**Literature.** No source is needed.

**Alternatives.** Which side is broader changing with the spot points to something local or instrumental (surface flatness, steps or misoriented domains under the beam, sample position relative to the analyzer focus) rather than a property of the 24% composition. A mislabelled legend in Fig. 4 or Fig. 5a would explain that pair but not Fig. 3a against 3b.

**Standard practice.** P-3: no check across spots or cleaves for the widths. P-6 departs. P-7.

**Strongest reading.** Some 24% spectra have one branch about two to three times wider than the other; which branch differs between spectra.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3a-b, 4, 5a
- **Would settle it:** MDC widths for both branches at every spot and cleave, and with the sample rotated by 180° in azimuth.
- **Summary:** The broader side is the right one in Fig. 5a and the left one in Figs. 4 and 3b.

### D-04: Excluding measurement non-uniformity

**Claim (verbatim).** "Since all momentum points were measured simultaneously in a single scan, this is unlikely to be a result of measurement non-uniformity."

**Internal evidence.** Simultaneous acquisition removes drift in time. It does not remove variation across the detector or lens focus, or across the illuminated area, which can affect the two sides differently. The reversal between Fig. 3a and 3b (D-03) is what such effects would produce.

**Literature.** No source is needed.

**Alternatives.** Detector or lens non-uniformity, sample tilt or curvature, several surface domains in the beam spot, k_z or matrix-element weighting of overlapping features: none excluded by a measurement.

**Standard practice.** P-3 departs.

**Strongest reading.** The asymmetry is not a time-drift artefact.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Sec. III, p. 3; Figs. 3a-b, 4
- **Would settle it:** Azimuthal rotation and several spots: an intrinsic asymmetry follows the crystal, an instrumental one stays with the analyzer.
- **Summary:** Single-scan acquisition does not exclude spatial or detector effects, and the sense reverses between spectra.

## Group D summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
