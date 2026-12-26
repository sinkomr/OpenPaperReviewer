# 03 Scrutiny, group E: Comparison with ref. 1

### E-01: Smallest prediction

**Check.** w² = 4Dτ gives 0.313-0.317 µm for all six rows of ref. 1 Table ST9 [C-001], inside the paper's 0.30-0.34 µm. Slope −0.49% per µW divided by P/(πw²) gives 1.39-1.78% per kW/cm² for w = 0.30-0.34 µm (1.54 at 0.315 µm); times 561/485 gives 1.60-2.06 (1.78). A smaller w gives a smaller slope per intensity, so 0.30 µm is a conservative choice. This holds in the P/(πw²) convention and with the absorbance ratio of E-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; paper: p. 6
- **Summary:** Table ST9 gives w ≈ 0.315 µm; 0.30-0.34 µm gives 1.4-1.8% at 485 nm, times 1.16.

### E-02: Absorbance ratio

**Claim (verbatim).** "The conversion also incorporates the absorbance ratio between 561 nm and 485 nm, ∼1 (Extended Data Fig. 1a of ref. 1)" (p. 6)

**Internal evidence.** Asserted.

**Literature.** In ref. 1 Extended Data Fig. 1a the deoxycholate curve is about 0.35 at 561 nm (flank of the 575 nm band) and about 0.26 at 485 nm, a ratio near 1.3, range 1.2-1.5 from reading a small image [C-001].

**Alternatives.** The authors may have compared other curves or wavelengths.

**Standard practice.** Measure or tabulate the ratio (P-22).

**Strongest reading.** The ratio is above 1. Using 1.3 raises the smallest predicted slope to about −2.1% per kW/cm², which strengthens the paper's case and offsets part of B-05.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** An absorbance spectrum of the tracked dispersion.
- **Summary:** The cited spectrum gives about 1.3 for deoxycholate tubes.

### E-03: Upper prediction

**Check.** π^1.5 w² z = 1.5 fl with z ≥ w gives w ≤ 0.65 µm. Ref. 1's supplement also quotes ω0 ≈ 0.48 µm for a simulation [C-001], which the paper does not mention; it would give about 4% per kW/cm².

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** 1.5 fl allows w up to about 0.65 µm if the axial radius is not smaller than the lateral.

### E-04: Predicted decreases over the range

**Claim (verbatim).** "Over our intensity range, this smallest prediction amounts to a decrease of 8-10% for the shorter nanotubes and 4-5% for the longer ones." (p. 4)

**Internal evidence.** 1.6-2.0% × 4.85 = 8-10%; × 2.5 = 4-5%.

**Literature.** Inputs from ref. 1 [C-001].

**Alternatives.** At the tubes the range is 0.45-0.69 of nominal (B-05) and the absorbance ratio about 1.3 (E-02), giving roughly 5-9% and 2-5%. Ref. 1's lowest FCS power is near 3.2 kW/cm², so this extrapolates its line below its data.

**Standard practice.** Carry calibration uncertainty into predictions (P-4).

**Strongest reading.** Predicted decreases of a few percent to 9%, depending on calibration.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-001
- **Would settle it:** As for B-05.
- **Summary:** Arithmetic is right in nominal intensity only.

### E-05: Prediction excluded

**Claim (verbatim).** "This is inconsistent with the decrease of at least 1.6% per kW cm-2 implied by the reported dependence." (Abstract; p. 4)

**Internal evidence.** In nominal units (0.2 + 1.6)/0.5 = 3.6 SE.

**Literature.** Table ST9 and the waist follow ref. 1 (E-01) [C-001].

**Alternatives.** Put both studies at the intensity the tubes see. Multiply the measured 0.2 ± 0.5 by k = 1/0.69 to 1/0.45 and set the prediction p to 1.6 (ratio 1) or 2.1 (ratio 1.3):

| k | p = 1.6 | p = 2.1 |
|---|---|---|
| 1.0 (as printed) | 3.6 SE | 4.6 SE |
| 1.45 (beam peak) | 2.6 SE | 3.3 SE |
| 2.2 (field mean) | 1.9 SE | 2.3 SE |

The authors' best reply is that their inputs are cautious: at the tabulated w = 0.315 µm and an absorbance ratio of 1.3, p is 2.3, and the margin is 3.6 SE at k = 1.45 and 2.5 SE at k = 2.2. So the inconsistency survives these corrections, with less margin than the same inputs would give at nominal intensity (5.0 SE). "At least" also leans on w, on the 50% transmission (higher transmission strengthens exclusion) and on the SE (C-03). The FCS weighting convention adds further uncertainty. Ref. 1's own D is about 1 µm²/s for 600 nm tubes against 2.45 here for about 1 µm tubes, so the two may not observe the same population.

**Standard practice.** Calibrated intensity on both sides and a positive control (P-5, P-22).

**Strongest reading.** The data disfavour the smallest extrapolated FCS slope at roughly 2-3.5 per-track SE; larger waists are excluded more strongly.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4-6; C-001
- **Would settle it:** Measured local intensities, clustered SE, and both instruments on one sample.
- **Summary:** The exclusion survives at roughly 2-3.5 SE after intensity and absorbance corrections, but lacks calibrated intensity and replicate-level errors.

### E-06: Ref. 1 tracking extrapolation

**Check.** Ref. 1 Table ST6 gives 0.75 and 0.52 µm²/s [C-001]; the line reaches zero at 0.263 kW/cm². Two points at an intensity of undefined convention carry little weight.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Line through 0.75 at 0.10 and 0.52 at 0.15 kW/cm² reaches zero at 0.26.

### E-07: Equivalent top intensity

**Claim (verbatim).** "our highest intensity corresponds to 5.9 kW cm-2 at 485 nm. This is ∼1/5 of their highest FCS intensity." (p. 6-7)

**Internal evidence.** 5.1 × 1.16 = 5.9; ref. 1 at 90 µW with w = 0.316 µm is 28.7 kW/cm².

**Literature.** [C-001].

**Alternatives.** With B-05 and a ratio of 1.3 (E-02) the value is about 3.5-5.3 kW/cm², or 1/8 to 1/5. Ref. 1's lowest FCS power corresponds to 3.2 kW/cm².

**Standard practice.** As B-05 (P-22).

**Strongest reading.** The ranges overlap only near the bottom of ref. 1's FCS range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: p. 6-7
- **Would settle it:** As for B-05.
- **Summary:** Nominal value; at the tubes it is about 3.5-5 kW/cm², near ref. 1's lowest FCS point.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
