# Group D

### D-01: layout discretisation

**Check.** Fig. 10 shows layout, Cu-fraction and κ maps at 500 nm cells. The text names the EMT model, but the expression, the per-cell w and the treatment of vias are not stated; it cites Fig. 7 for parameters that appear in Fig. 8 (P-5).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 10
- **Would settle it:** The cell-level equation and parameters.
- **Summary:** The workflow is outlined but the per-cell formula and parameters are not given.

### D-02: intra-layer distribution model

**Internal evidence.** Fig. 10 gives 2D maps for M1-M5; "three-dimensional" means their stack. Reviewer colour readings of predicted medians: M1 1.56, M2 1.00, M3 1.04, M4 1.07, M5 1.06 W/m-K, with 5-95% spreads of 0.06-0.11.
**Alternatives.** The maps mainly reflect Cu fraction through a fit whose parameters are not fixed (B-03).
**Standard practice.** Point-by-point comparison (P-8).
**Strongest reading.** A layout-based procedure that yields modest spatial variation of unverified accuracy.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 10; paper: Fig. 11
- **Would settle it:** Co-registered predicted and measured maps with residuals for every layer.
- **Summary:** Per-layer maps are produced; levels are compatible with measurement for some layers only, and spatial contrast is not shown to match.

### D-03: maps agree with TDTR

**Internal evidence.** The ~20 µm stripe spacing appears in both. Fig. 11(c) goes from about 1.4 between stripes to about 1.1 in them, while predicted M1 spans about 1.53-1.59 (5-95%). Colour-read medians (±0.1), M1 to M5: 20x 1.33, 0.93, 0.91, 0.89, 0.62 (M5 has about 38% black pixels, off the colour bar); 5x 1.47, 1.22, 1.18, 1.13, 0.97; predicted 1.56, 1.00, 1.04, 1.07, 1.06. For M2-M4 the prediction lies between the two lenses.
**Alternatives.** Stripes follow power-rail Cu fraction, so any Cu-fraction map reproduces the spacing. Caveats: predicted M1 and the Fig. 11(a,b) maps are read with the shared colour bars.
**Strongest reading.** The geometry of the low-κ stripes in M1 is reproduced.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 10; paper: Fig. 11
- **Would settle it:** Predicted and measured line profiles on one axis for all layers.
- **Summary:** Stripe spacing matches and M2-M4 levels fall between the two lenses, but M1 contrast is far weaker and only M1 is compared in detail.

### D-04: mapping as validation

**Internal evidence.** Median colour readings, 20x then 5x (±0.1 W/m-K): M5 0.62 and 0.97, M4 0.89 and 1.13, M3 0.91 and 1.18, M2 0.93 and 1.22, M1 1.33 and 1.47. The 5x maps are 11-31% higher for M1-M4 and over 50% for M5 (20x partly off scale). Differences for M1-M4 are comparable to the ~±25% bars of Fig. 6(c). The 20x M5 map is below the 20x point value of 0.73.
**Alternatives.** Spot size, focus drift, surface tilt or roughness, single-delay noise. The mapping method is not described.
**Standard practice.** Describe the inversion and verify spot-size independence (P-3).
**Strongest reading.** Maps show relative patterns; absolute levels differ between lenses.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 11(a,b); paper: Sec. III
- **Would settle it:** Map one region with both lenses and report spot-by-spot differences.
- **Summary:** The two objectives give systematically different map levels, so the validation data are not mutually consistent.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
