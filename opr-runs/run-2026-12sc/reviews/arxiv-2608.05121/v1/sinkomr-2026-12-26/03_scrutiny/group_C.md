# Group C: Detector arrays, noise and trimming

### C-01: Flat noise of the witness resonator

**Claim (verbatim).** "the noise measured on a witness chip fabricated alongside the array shows no significant 1/f noise down to 0.1 Hz even under dark conditions" (Sec. 2.4, p. 7; Fig. 5)

**Internal evidence.** Fig. 5: white fit 1.0×10⁻¹⁷ /Hz; the fitted 1/f term is about 4×10⁻¹⁸ /Hz at 0.1 Hz. From the two read points (slope ≈ -0.5) it would equal the white level near 0.015 Hz. The claim is for one resonator on one witness chip; no spread across resonators and no readout power is given.

**Literature.** None needed.

**Alternatives.** Readout power can suppress TLS noise; not stated.

**Standard practice.** Several resonators and the drive level would be normal (P-15).

**Strongest reading.** That resonator shows little 1/f excess down to 0.1 Hz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** For the one resonator shown, the spectrum is nearly flat down to 0.1 Hz.

### C-02: Capacitor geometry and 1/f noise

**Claim (verbatim).** "increasing the capacitor geometries appears to have reduced the 1/f noise" (Sec. 2.4, p. 7)

**Internal evidence.** The comparison is a 0.5 Hz knee quoted for the 280 GHz detectors against one dark witness-chip resonator here. Conditions of the 280 GHz value are not given in this paper.

**Literature.** The 280 GHz source [C-006] could not be opened. Larger electrodes reducing TLS noise is a recognised design lever.

**Alternatives.** Different readout power, loading, bath temperature, chip environment or ordinary resonator-to-resonator spread; none is controlled or excluded.

**Standard practice.** A matched comparison (P-7).

**Strongest reading.** The new resonator is quiet; the cause is a plausible hypothesis, which the hedged wording ("At first look", "appears") partly acknowledges.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4, Fig. 5
- **Would settle it:** Noise spectra of 6 µm and 10 µm capacitor resonators from the same process, at matched bath temperature, loading and drive power, over several resonators each.
- **Summary:** One witness-chip resonator against a literature knee, with no matched control.

### C-03: Collided fraction before trimming

**Check.** Fig. 7, 5 linewidths before trimming: 0.42 at Qi = 40,000 and 0.39 at 50,000; higher at lower Qi.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Summary:** Fig. 7 shows about 39-42% collided at 5 linewidths before trimming for the expected Qi.

### C-04: Cause of the radial pattern

**Claim (verbatim).** "Large radial deviation likely results from inductor linewidth variation across each wafer." (Fig. 6 caption, p. 7)

**Internal evidence.** The left panel of Fig. 6 shows ring-like deviations reaching the ends of a ±0.2 scale. This indicates a radial fabrication gradient. No linewidth or thickness measurement is shown.

**Literature.** Not tested against a source.

**Alternatives.** Aluminium film thickness (kinetic inductance), etch-dependent capacitor gap width, or SOI device-layer variation can also be radial.

**Standard practice.** Metrology to assign the cause (P-8). Not needed for the trimming result.

**Strongest reading.** A wafer-radial process variation, possibly inductor width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** Linewidth metrology across a wafer set against the frequency deviation map, with film-thickness and capacitor-width maps.
- **Summary:** The radial pattern indicates a wafer-scale process gradient; inductor width is not isolated from other causes.

### C-05: Targeting after editing

**Check.** Left panel strongly patterned; right panel nearly uniform apart from isolated outliers. Fig. 7 shows the matching fall in collisions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6, Fig. 7
- **Summary:** The strong radial pattern disappears after editing and collisions fall.

### C-06: One-percent frequency targeting

**Claim (verbatim).** "with less than a 1 percent deviation from the newly designed values" (Fig. 6 caption, p. 7)

**Internal evidence.** The right panel of Fig. 6 contains a few dozen elements coloured at or near -0.2 (yellow, concentrated in one array) and a few near +0.2, i.e. deviations of order 10-20%. For all other resonators a 1% difference is 1/40 of the colour range and cannot be judged by eye. No histogram or percentile is given.

**Literature.** None needed.

**Alternatives.** The outliers could be mis-assigned in LED mapping or unedited resonators excluded from the statement; the caption mentions no exclusion.

**Standard practice.** Quote a standard deviation or percentile with the outlier count (P-18).

**Strongest reading.** Most resonators land close to their new targets; a small number do not, and the typical precision is not quantified.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6, right panel, p. 7
- **Would settle it:** A histogram of fractional deviation after editing, with its width and the number of resonators outside 1%.
- **Summary:** The figure shows isolated resonators at the ends of the ±0.2 scale, and the scale cannot resolve 1% for the rest.

### C-07: Collision reduction

**Claim (verbatim).** "the collided fraction is reduced from 39% to 15% for a 5 linewidth separation and from 23% to 8% for a 2.5 linewidth separation" (Fig. 7 caption, p. 8)

**Internal evidence.** The values match the curves at Qi = 50,000; at 40,000 they are about 42→17% and 25→8.5%, so the quoted figures are the favourable end of the stated range. Yields recompute: 0.961×(1-0.39) = 0.59 (quoted 58%), 0.958×(1-0.15) = 0.81, 0.961×0.77 = 0.74, 0.958×0.92 = 0.88. These are projections: the loaded Qi of 40,000-50,000 is expected, not measured, and the Qc treatment is only briefly described.

**Literature.** None needed.

**Alternatives.** Lower on-sky Qi would give more collisions; Fig. 7 shows the dependence.

**Standard practice.** Stating the model and Qc used (P-9).

**Strongest reading.** As written, as a projection for the expected Qi.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Table 2
- **Summary:** The curves give these values at Qi = 50,000, and the quoted yields recompute from Table 2.

### C-08: Equivalent of a fourth array

**Claim (verbatim).** "a substantial increase in the number of usable low cross talk detectors that is comparable to the gain that would be obtained by adding a fourth array" (Sec. 2.4, p. 7)

**Internal evidence.** A fourth array adds 4/3 = ×1.33. Fig. 7 caption: 81/58 = 1.40 at 5 linewidths and 88/74 = 1.19 at 2.5 linewidths.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Name the criterion.

**Strongest reading.** Comparable to a fourth array when a 5-linewidth separation is required.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7 caption
- **Would settle it:** State the collision criterion the comparison refers to.
- **Summary:** True for the 5-linewidth criterion (×1.40 against ×1.33), not for 2.5 linewidths (×1.19).

### C-09: Editing losses

**Check.** 12 + 19 + 4 = 35; 35/9942 = 0.35%. Table 2 prints 0.34%, which is 35/10,344, while the per-array percentages use the before-trimming count.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2
- **Summary:** Table 2 shows 35 of 9942 resonators lost (0.35%).

### C-10: Scalability of editing

**Check.** Three arrays, about 10,000 resonators, 0.12-0.57% loss each. The wording ("supports") is proportionate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2; Fig. 7
- **Summary:** Three arrays edited with sub-percent losses support it.

## Group C summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07
- Registry changes made in this phase: none
