# Phase 3: Group B, External strain

### B-01: 2.3° period matches theory

**Claim (verbatim).** "The moiré periodicity in the partially-reconstructed lattice (6.4 nm ± 0.05 nm) is similar to theoretical expectations." (p. 6, Fig. 2e)

**Internal evidence.** Fig. 2e draws the calculated period at 6.0 nm. The difference is 0.4 nm, 8 times the quoted 0.05 nm. An independent estimate, L = a1·a2 / sqrt((a1−a2)² + a1·a2·θ²), with a1 = 3.282 Å, a2 = 3.153 Å, θ = 0.0401 rad: denominator sqrt(0.01664 + 0.01667) = 0.1825 Å, L = 5.7 nm. Reaching 6.4 nm needs either θ ≈ 1.7° or a lattice mismatch near 3.0 % instead of 4.1 % (about 1 % differential strain).

**Alternatives.** Twist angle lower than 2.3° (SHG uncertainty not given), image-scale calibration error, or external strain. None is excluded.

**Standard practice.** P-5, P-26: calibration against hBN would separate these.

**Strongest reading.** The 2.3° region has a period much closer to its ideal value than the 0° region does. It is not shown to be strain free.

**Defence (Phase 7).** 'Similar' is not 'equal': the 0.4 nm excess (7 %) is a tenth of the 4 nm excess at 0° (p. 6, Fig. 2e), so the contrast the paper draws survives with a caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e (calculated line 6.0 nm)
- **Would settle it:** A calibrated period and local twist angle for the region used for EELS.
- **Summary:** Much closer to theory than at 0°, but 6.4 ± 0.05 nm is 0.4 nm above the paper's own 6.0 nm line; residual strain or twist error is not excluded.

### B-02: 0° period enlarged to 10 nm

**Claim (verbatim).** "in a reconstructed lattice, the experimentally observed moiré periodicity increases to 10nm ± 0.2 nm, beyond the theoretical limit of 8 nm" (p. 6, Fig. 2e)

**Internal evidence.** Fig. 2a sides are 10.4 and 9.2 nm; Fig. 2e spans 9.2–10.9 nm around 10.0 nm. The excess over 8 nm (25 %) is far larger than plausible scale errors. The ±0.2 nm reads as a standard error; individual cells vary by more, and N is not given.

**Alternatives.** A scale-bar error of 25 % would also shift the 2.3° data and is unlikely.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,e
- **Summary:** Cell sides of 9.2–10.4 nm are well above 8 nm.

### B-03: Nanobubbles corroborate strain

**Check.** Nothing in the main text shows bubbles.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6 (Fig. S6 not supplied)
- **Would settle it:** Fig. S6 with the EELS regions marked.
- **Summary:** The image is in the unavailable supplement.

### B-04: Layer strains 1% and 2%

**Claim (verbatim).** "The strain on WSe2 and WS2 layers is estimated to be 1 ± 0.5 % and 2 ± 0.25 %" (p. 6, Fig. 2f)

**Internal evidence.** A differential strain of 1 % takes the mismatch from 4.1 % to about 3.1 %, giving L ≈ 10.4 nm, consistent with Fig. 2e. Absolute strains depend on the STEM image scale, for which no calibration is stated; scan calibration errors of order 1 % are common (recalled, not checked). At 2.3° the box plots scatter over about ±2 %, so single-image precision is limited.

**Alternatives.** Scale error common to both layers shifts both strains equally.

**Strongest reading.** WS2 is strained about 1 % more than WSe2 in the 0° region.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e,f
- **Would settle it:** Strain referenced to the hBN lattice in the same images.
- **Summary:** The difference of about 1 % is consistent with the period; absolute values lack a stated calibration.

### B-05: Unequal strain lengthens the period

**Check.** Arithmetic in B-04 confirms it, provided the strain is larger on WS2, as reported. Equal strain on both layers would scale the period only by the strain itself.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e,f
- **Summary:** Holds for the reported unequal strains.

### B-06: Angular distortion

**Claim (verbatim).** "Additionally, the moiré unit cell undergoes an angular distortion (Fig S8) of 5-7% with different moiré diagonal lengths, suggesting the presence of heterogeneous shear and axial strains." (p. 6)

**Internal evidence.** Fig. 2a sides of 10.4 and 9.2 nm differ by 12 %, which supports anisotropic strain. The angle statistic cannot be checked.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Would settle it:** Fig. S8 with the number of cells.
- **Summary:** Unequal sides are visible; the 5–7 % angle figure is only in the supplement.

### B-07: Strain reduces reconstruction by 19%

**Claim (verbatim).** "The external strain reduces the reconstruction by 19%." (p. 6)

**Internal evidence.** The paper compares 2.5 ± 0.4 (unstrained) with a strained value. With 2.2 ± 0.5 the drop is 0.3 ± 0.64, or 12 %. With the BSe/W bar (≈2.03) it is 19 %, so the percentage uses a different number from the one quoted as the strained ratio. Neither difference is resolved.

**Alternatives.** Cell-to-cell scatter or hBN thickness differences between regions.

**Standard practice.** P-4: propagate the errors.

**Strongest reading.** No change of the area ratio with external strain is resolved.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** Area ratios from many strained and unstrained cells under matched imaging.
- **Summary:** 2.5 ± 0.4 against 2.2 ± 0.5 is not a resolved difference.

### B-08: Tilt pseudo-strain has the other sign

**Check.** Projection multiplies lengths by cos(tilt) ≤ 1, so apparent spacings can only shrink. This follows from geometry without the cited work.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6; projection geometry
- **Summary:** A tilted lattice projects shorter, so tilt cannot produce apparent expansion.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
