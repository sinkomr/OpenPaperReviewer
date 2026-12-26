# Group A: samples, methods, calibration

### A-01: sample preparation

**Check.** The transfer, substrate and anneal are stated (p. 2); Figs. 1, 3, 5 show three different flakes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard dry transfer, described well enough to follow.

### A-02: monolayer identity

**Internal evidence.** Selection by optical contrast on PDMS is the only check; the paper calls them candidates there and monolayer everywhere else.

**Alternatives.** Few-layer flakes; nothing shown excludes them (P-14).

**Standard practice.** Raman, PL or a calibrated contrast value is usual.

**Strongest reading.** Flakes chosen as likely monolayers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1
- **Would settle it:** Raman mode separation or PL on the three flakes.
- **Summary:** Flakes were selected as monolayer candidates by contrast; thickness is not verified.

### A-03: HOPG referencing

**Internal evidence.** The paper states the assumption that the probe is stable between sample and reference (Sec. 2.2). HOPG was measured once, afterwards. The adjacent Au, which should be a fixed reference if unironed, moves by +177.2, −6.9 and −259.1 mV in Samples 1-3 (−241.6 to −64.4; +7.1 to +0.2; +219.4 to −39.7). Two of these are as large as or larger than the reported MoS2 shifts (−178, −59, −218 mV). The paper itself names tip wear or contamination as a possible cause (Sec. 2.6).

**Literature.** KPFM values depend on mode and stray fields [C-001].

**Alternatives.** A real change of the Au (material smeared onto it, or a different Au location) is possible; either way the reference is not established. Nothing excludes tip change.

**Standard practice.** HOPG measured before and after each sample scan (P-3).

**Strongest reading.** Within one map, differences between regions cancel the tip term (A-04). Across maps, HOPG referencing is established only as far as the tip did not change; Sample 2 Au (7 mV) is consistent with that, Samples 1 and 3 are not.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.2; Sec. 2.6; Table 1
- **Would settle it:** HOPG readings bracketing every before and after map, with the same probe.
- **Summary:** One HOPG reading cannot be shown to apply to scans whose own Au means move by up to 259 mV.

### A-04: contrast cancels the tip term

**Check.** C = V_Au − V_MoS2 removes any additive offset common to one map (Eqs. 5-6). It does not remove a tip change during a scan.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A common offset cancels in a within-map difference.

### A-05: profiles come from the white rectangles

**Internal evidence.** Long sides of the white rectangles, converted with each panel's scale bar (reading uncertainty about ±0.03 µm), against the profile length on the distance axis:

| Panel | rectangle (µm) | profile (µm) | ratio |
|---|---|---|---|
| 1a | 1.06 | 1.47 | 1.39 |
| 1c | 1.41 | 1.47 | 1.04 |
| 3a | 0.88 | 1.20 | 1.36 |
| 3c | 0.81 | 1.20 | 1.48 |
| 5a | 0.74 | 1.21 | 1.64 |
| 5c | 0.68 | 1.21 | 1.78 |

Example, 5c: scale bar 379 px = 2 µm; rectangle 128 px; 128/379 × 2 = 0.68 µm. Column-averaging the colour-decoded heights inside the rectangles also gives traces unlike Figs. 2, 4 and 6 (8-bit images, no knowledge of the levelling, so this is only corroboration).

A second measurement from the vector coordinates of the rectangles in the PDF gives 1.04, 1.39, 0.89, 0.79, 0.74 and 0.67 µm, the same within the stated uncertainty.

**Alternatives.** Wrong scale bars (then the image dimensions are wrong), rectangles drawn schematically, or a wrong distance axis. A line along a rectangle's diagonal does not help in general: the diagonals are about 1.17 µm in 3a but 1.06, 1.03, 0.85 and 0.76 µm in 1a, 3c, 5a and 5c. The before and after rectangles of Sample 1 differ in length (1.04 and 1.39 µm) while both profiles are 1.47 µm. The paper does not say which.

**Strongest reading.** Each profile pair was taken from some part of these scans; which part is not established except perhaps for 1c.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1-6
- **Would settle it:** The Gwyddion files with the selection coordinates, or corrected panels.
- **Summary:** Marked rectangles are 0.68-1.06 µm long in five of six panels, shorter than the 1.2-1.47 µm profiles.

### A-06: MoS2 regions for the means

**Internal evidence.** Cyan squares mark Au only. Size, position, number of points and whether accumulations were included are not given. For Sample 2 the colour-decoded maps reproduce Table 1 when the white rectangle is taken as the MoS2 region (C-03), so the region may be that one there; in Samples 1 and 3 that choice does not reproduce it (C-02, C-04).

**Standard practice.** Mark every region used and show results are stable to the choice (P-6). The Au squares also differ in position between before and after (clearly in Sample 3: lower left, then lower right; Sample 1's before square lies inside the marked ironing box).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.2; Figs. 1, 3, 5
- **Would settle it:** Figures with the MoS2 regions marked, or the masks.
- **Summary:** The MoS2 regions behind every Table 1 value are neither marked nor described.

### A-07: ironing covered nearly the whole Sample 3 scan

**Internal evidence.** In Fig. 5(c) intact-looking raised features remain across the upper part and ridge lines outline a smaller trapezoid. The 'entire scan area' may mean a scan not shown.

**Strongest reading.** Ironing covered a large part of the lower scan.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 5
- **Would settle it:** The ironing coordinates relative to Fig. 5(c).
- **Summary:** Fig. 5(c) keeps raised features over its upper part and shows an inner treated outline.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03, A-05, A-06, A-07
- Registry changes made in this phase: none
