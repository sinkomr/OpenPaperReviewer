# Group B: Tip and junction

### B-01: Tip calibration

**Check.** ED Fig. 1 shows sharp peaks and a quadratic gJ against GN; ED Fig. 2 shows gJ flat on atomically resolved Pb, and side peaks at the spacing expected for a 2.7 mm antenna (c/4L = 27.8 GHz, matching 27.9 GHz). The paper does not say that the same tip apex was used for the Bi-2223 maps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Sharp coherence peaks, quadratic gJ(GN), spatially flat gJ on Pb.

### B-02: Tip gap

**Check.** Peaks sit at ±1.4 mV in Fig. 2c, a normal value for Pb.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Peaks at ±1.4 mV are clear.

### B-03: Phase-diffusive regime

**Check.** Fig. 2e shows odd I-V curves with extrema near ±90 µV. The abstracts of refs. 13 and 29 [C-020, C-021] describe this thermally fluctuating regime.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The I-V shape has the expected extrema.

### B-04: Im proportional to gJ

**Check.** Read from Fig. 2d, f, Im/gJ runs from 0.053 to 0.073 mV over gJ = 0.65-15.6 nS, with no large systematic offset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ratio is constant to about ±15 % over a 24-fold range.

### B-05: Scaling with Ic squared

**Claim (verbatim).** "both quantities are proportional to the square of the Josephson critical current (Ic)13–15,28–30." (p.5)

The theory is standard [C-003, C-004]. The paper tests the junction-conductance scaling on Pb (ED Fig. 1d, quadratic) but not on Bi-2223. Reading Fig. 2d and assuming the seven curves are evenly spaced in Iset from 1.5 to 4.5 nA, a power-law fit gives gJ ∝ Iset^(2.8 ± 0.1) and Im ∝ Iset^(3.1 ± 0.1) (fit errors only). The dI/dV at −7 mV in Fig. 2c triples in even steps over the seven curves, so junction conductance scales with Iset, and Ic ∝ GN (Ambegaokar-Baratoff) would give an exponent of 2. For an s tip on a d sample Ic is a partly cancelling sum and need not follow GN exactly, so this does not refute the square law; it leaves it untested. **Alternatives:** tip relaxation or a changing Wannier overlap at close approach, a setpoint or environment effect, or a signal not purely ∝ Ic². **Strongest reading:** the peak is a phase-diffusive pair current that grows monotonically with coupling; zeros of Ic would still be zeros, but ratios of signal between sites do not convert to Ic² ratios without a calibration.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, d, e; C-003; C-004
- **Would settle it:** gJ and Im against measured GN (above-gap) on O sites of Bi-2223, with the deviation from a square law explained.
- **Summary:** Theory supports it, but gJ on Bi-2223 grows as Iset^2.8, not the Iset^2 expected if Ic ∝ GN.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
