# Phase 3: Group D, Measured short acquisitions, C1

### D-01: C1 beats direct calculation on bare TLG

**Claim (verbatim).** "At Racq = 10 (0.25 s × 3 accumulations), the MAE was 0.0141 ± 0.0019 for direct calculation and 0.0100 ± 0.0015 for C1" (Section 3.2, p. 10; abstract)

**Internal evidence.** Fig. 3b agrees with the text. 10× follows from 1.5 s × 5 against 0.25 s × 3. The 28.9% and 20.8% follow from the rounded values within rounding.

**Literature.** No outside source is needed.

**Alternatives.** The baseline is one fixed recipe (61-point smoothing, then Eq. 1). From the representative flake's maps, a 3×3 average of the Direct map gives MAE about 0.010 at R=10, so the margin over a simple spatial filter is smaller than over Direct; C1 itself uses no neighbours, so this does not undo the claim.

**Standard practice.** Paired per-flake comparison on measured noise, a sound design (P-18); stronger baselines would be expected (P-17).

**Strongest reading.** As written: C1 has lower MAE than this direct recipe.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** measured short acquisitions, 11 flakes, lower for every flake

### D-02: C1 beats direct calculation on stacks

**Claim (verbatim).** "At Racq ≈ 10 (1.66 s × 3 accumulations), the MAE was 0.0148 ± 0.0026 (mean ± SD) for direct calculation and 0.0097±0.0018 for C1" (Section 3.2, p. 11; abstract)

**Internal evidence.** Fig. 3d agrees; 34.4% and 30.8% recompute within rounding; 50 s against 4.98 s is 10.0×.

**Literature.** No outside source is needed.

**Alternatives.** C1 also compresses the range (slope 0.58 against 0.69, p. 11), and on a narrow distribution compression alone lowers MAE. The claim is about MAE and is true; what it means for stacking is taken up under E-03.

**Standard practice.** As for D-01.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** numbers agree with Fig. 3d; lower for all 11 stacks

### D-03: C1 reproduces spatial features better

**Check.** For the displayed bare flake at R=10, correlation with the reference rises from 0.68 (Direct) to 0.80 (C1); at R=75 from 0.41 to 0.72 (decoded from the embedded maps). The displayed stack improves too (0.36 to 0.50) but from a weak level. One flake per type, selection rule not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** decoded pixel values confirm higher correlation than Direct

### D-04: High-skewness locations survive at 75×

**Claim (verbatim).** "representative C1 maps retained the approximate locations of high-skewness regions observed in the high-S/N reference maps" (Section 3.2, p. 11; also p. 13 and Conclusions)

**Internal evidence.** I decoded the raster maps of Figs. 3 and 4 through their colour bars. Bare flake, R=75: correlation with the reference 0.72 (C1) and 0.78 (C3). Stack flake, R≈75.8: 0.37 (C1), 0.44 (C3). Pixel for pixel, the share of the reference's top fifth also in the predicted top fifth is 0.18 (C1, chance 0.20); after 3×3 averaging of both maps, which allows for "approximate" locations, it is 0.36. The very high upper-right corner is retained.

**Literature.** No outside source is needed.

**Alternatives.** Much of the pixel-level agreement on the stack comes from edge pixels: on interior pixels alone the correlation is 0.21 (C1, R≈75.8). The reference is itself noisy (repeatability MAE 0.0073, about two thirds of this map's standard deviation of 0.011), so exact-pixel overlap would be modest even between two reference maps.

**Standard practice.** A quantitative overlap or classification score over all flakes (P-9, P-14).

**Strongest reading.** On the bare flake, high-skewness regions survive 75× shorter acquisition; on the displayed stack only the extreme corner and a weak large-scale trend do. The paper words this cautiously ("may still provide useful spatial information", p. 11; "broad spatial features", p. 17), so a caveat on the stacks suffices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c, 4b
- **Would settle it:** Per-flake overlap of high-skewness pixels for all 22 validation samples.
- **Summary:** clear for the bare flake; weak for the displayed stack, beyond its extreme corner

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: splits or merges, or none: none
