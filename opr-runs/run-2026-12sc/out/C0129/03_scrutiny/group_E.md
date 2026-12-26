# Phase 3: Group E (Spread and uniformity)

### E-01: Outliers attributed to the test setup

**Check.** No count of opens and shorts, no retest after re-probing and no inspection is reported. Opens and shorts can also be real fabrication failures. Removing them without evidence leaves yield unknown (P-6).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 11
- **Would settle it:** Report opens and shorts per chip and retest a sample of them.
- **Summary:** Cause of opens and shorts is asserted and their number not given.

### E-02: Spread of 2.0 to 3.9 percent on central chips

**Claim (verbatim).** "The most central chip on each wafer had the lowest variation, achieving standard deviations within the range of 2.0% - 3.9% in the distributions of 1/RN(295 K) for all wafers measured" (p. 12)

**Internal evidence.** The number is stated in text with no histogram, table, junction count or uncertainty. It is a MAD-based estimate for the chip with the lowest variation. Calculation: 28,500 junctions / (26 reticles × 16 chips) ≈ 68 per chip; if spread evenly over six sizes, about 11 junctions of 0.4 μm² per chip. The relative standard error of a MAD scale estimate is about 1/√(2·0.37·(n−1)), using its 37% Gaussian efficiency [C-010]: about 37% for n = 11 and 14% for n = 68. The allocation is an assumption the paper does not let a reader check.

**Literature.** Kreikebaum et al. report under 3.5% relative standard deviation of Ic over 49 cm² on 150 mm wafers for Al junctions, and 1.8% within 1 cm² [C-009]; the present figure is of that order.

**Alternatives.** Choosing the lowest of many noisy chip estimates biases the quoted minimum downward. Outlier handling by MAD hides a non-Gaussian tail.

**Standard practice.** Spread is normally given with N, yield, a map or histogram, and for all sites (P-15).

**Strongest reading.** On the best central chips, the robust spread of 1/RN is a few per cent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 12; C-009; C-010
- **Would settle it:** Per-chip histograms and a wafer map with junction counts and yield.
- **Summary:** Best-chip robust estimate with no counts, yield or distribution.

### E-03: No difference in spread between seeds

**Check.** No per-seed values, test or counts are given; with few junctions per chip a modest difference would not be detectable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 12
- **Would settle it:** Tabulate spread by wafer and seed with counts.
- **Summary:** No numbers are shown for either seed.

### E-04: 2.0 percent across 20 x 20 mm

**Claim (verbatim).** "For 0.4 µm2 junctions, we found junction spreads as low as 2.0% across the 20 x 20 mm chip relevant for device performance." (Conclusions, p. 13; listing abstract)

**Internal evidence.** The results section says the MAD was computed for each 5 × 5 mm chip, that the most central chip had the lowest variation, and that these central chips gave 2.0–3.9% (p. 12). The conclusion (p. 13) and the arXiv listing abstract say "as low as 2.0% across the 20 x 20 mm chip". A 5 × 5 mm chip is one sixteenth of the 20 × 20 mm reticle (p. 19). No spread for a full 20 × 20 mm area is reported.

**Literature.** Kreikebaum et al. show that spread depends on the window over which it is taken [C-009].

**Alternatives.** None: this is a difference between two statements of the paper.

**Standard practice.** Area and N belong with a spread value (P-10, P-15).

**Strongest reading.** A spread estimate as low as 2.0% on one central 5 × 5 mm chip.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 12 against p. 13; p. 19
- **Would settle it:** Report the spread over a whole reticle, or correct the area.
- **Summary:** 2.0% is for a 5 x 5 mm central chip, not 20 x 20 mm.

### E-05: Uniformity over foundry length scales

**Claim (verbatim).** "these measurements demonstrate the uniformity of the TaOx barriers produced by our plasma oxidation process across in-plane length scales relevant for an industrial foundry" (p. 12)

**Internal evidence.** The evidence is area scaling on unspecified devices and the best-chip spread. The paper says other chips varied more but gives no values, so uniformity across a reticle or wafer is not quantified.

**Literature.** Comparable studies report wafer-wide variation [C-009].

**Alternatives.** Barrier thickness gradients across the wafer would leave the central chip tight and others wide; no map excludes this.

**Standard practice.** Wafer map of resistance with yield (P-15).

**Strongest reading.** Small local spread on central chips; conductance rises with area in all series.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 11-12; C-009
- **Would settle it:** A wafer map of median RN and spread for all chips.
- **Summary:** Only central-chip numbers are reported for length-scale uniformity.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
