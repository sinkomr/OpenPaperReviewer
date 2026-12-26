# Phase 3: Group E, Area fraction and parallel-conduction model

### E-01: trend with area fraction

**Claim (verbatim).** "we did not find a clear correlation, although there is a general positive trend, as shown in Fig. 6." (Sec. III.E; Fig. 6)

**Internal evidence.** Points read from Fig. 6 (area fraction, ΔMR %): (0.055,107), (0.091,174), (0.148,147), (0.155,273), (0.170,247), (0.193,161), (0.212,66), (0.373,152). Pearson r = −0.05, Spearman −0.07. Including the (0,0) marker gives r = +0.33.

**Literature.** Not needed.

**Alternatives.** A positive impression comes from the origin, which is not one of the eight stated samples.

**Standard practice.** Eight points with volume fraction unknown cannot resolve a weak trend (P-12).

**Strongest reading.** Crystals with visible inclusions show a large ΔMR that does not scale measurably with surface area fraction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Would settle it:** Volume fraction by X-ray tomography.
- **Summary:** Over the eight measured crystals there is no trend (Pearson r ≈ −0.05).

### E-02: two-channel fit quality

**Claim (verbatim).** "We found that this simplest model can fit the experimental data nearly perfectly" (Sec. IV; Fig. 7; Table II)

**Internal evidence.** From Table II: R(0) = (13.25 × 1.919)/15.169 = 1.68 mΩ; at 9 T R_inc = 3.74 Ω, R_int = 13.37 mΩ, total 13.32 mΩ, as plotted. No residuals, weights or parameter uncertainties.

**Literature.** Parallel-resistor description is elementary.

**Alternatives.** With six free parameters and one channel unobserved, a close fit is expected.

**Standard practice.** Residuals and uncertainties (P-2, P-6).

**Strongest reading.** A two-channel form describes one curve.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Table II
- **Summary:** The plotted curve follows the data, and Table II reproduces its endpoints.

### E-03: model explains the cusp

**Claim (verbatim).** "We employ a parallel conduction model to explain the observed cusp-like feature in the low-field magnetoresistance under the influence of metallic Bi-rich inclusions." (Abstract; Sec. IV)

**Internal evidence.** Table II implies the inclusion carries 13.25/15.17 = 87 % of the current at zero field, 19 % at 0.4 T and 3 % at 2 T, so the host takes over within a fraction of a tesla. R_inc(H) is fitted, not measured; its MR is about 100-fold at 1 T. The paper calls this the simplest model and says the real transport is more complicated.

**Literature.** Very large magnetoresistance of Bi is established [C-005, C-006]; neither source was used to check the fitted exponent 1.36.

**Alternatives.** Current redistribution in a composite; interference in the host (excluded for the large cusp by size, see C-04). The fit does not separate these.

**Standard practice.** Measuring an extracted inclusion or Bi droplet would constrain R_inc (P-15). Optional for the qualitative explanation.

**Strongest reading.** As written, as a phenomenological explanation; the fitted parameters are not independent measurements of either channel.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Table II; C-005; C-006
- **Summary:** A shunt with steep MR accounts for the shape, and removal of the inclusion supports its physical basis.

### E-04: intrinsic variation

**Check.** (13.37 − 13.25)/13.25 = 0.9 %; the inset rises from about 3.8 to 4.6 % above the cusp.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table II, Fig. 5b inset
- **Summary:** The fitted 0.9 % matches the 0.8 % rise above the cusp in the sample without visible inclusions.

## Group E summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
