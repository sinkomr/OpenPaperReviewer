# Group E: Multiplexed pixels

### E-01: Three pixels show resolved Poisson combs

**Check.** Fig. 8a shows resolved peaks and Poisson probabilities with residuals near or below 0.002 for µ = 2.26, 0.42 and 7.07; no second comb is visible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All three combs are plain in Fig. 8a.

### E-02: Combined resolution matches the individual ones

**Check.** 2.61 ± 0.27 eV against 2.14 to 2.56 eV (Fig. 5) and 2.18 to 2.52 eV (Fig. 8a: 2.220, 2.183, 2.517): compatible within two standard deviations. The fit frees every width, and which width or average 2.61 eV is remains unstated; the natural comparison is with Fig. 8a, not Fig. 5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Values agree within the quoted 0.27 eV.

### E-03: Any miscalibration would have broadened the peaks

**Claim (verbatim).** "any relative miscalibration or template bias between pixels would have broadened the combined peaks well beyond this level, yet the comb remains fully resolved after summing." (p. 11)

**Internal evidence.** Fig. 8b spans 0 to 30 eV. A relative gain error ε between pixels displaces their peaks by εE. For ε = 1 % that is 0.3 eV at 30 eV; summing three pixels (one offset by 0.3 eV) raises a 2.30 eV FWHM to about 2.32 eV, and even ε = 3 % gives about 2.5 eV at 30 eV and 2.35 eV at 15 eV (Gaussian variance addition), inside 2.61 ± 0.27 eV. The statement does not hold for errors up to a few per cent.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** State the smallest bias the test would detect (P-12).

**Strongest reading.** Gross mismatches (more than a few per cent) are excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8b, p. 11
- **Would settle it:** Injected-bias simulation, or comparison of the per-pixel calibrations against a common external line.
- **Summary:** Errors of a few per cent would not visibly broaden peaks below 30 eV.

### E-04: Extends to multiplexed readout without cross-pixel bias

**Claim (verbatim).** "This confirms that the method extends to simultaneous, multiplexed readout of several pixels without measurable cross-pixel calibration bias." (p. 11)

**Internal evidence.** Fig. 8 shows three pixels read simultaneously with combs, which establishes that the method works on several multiplexed channels at once. Each pixel was calibrated "with their own fitted peak spacing" (p. 10), so a gain difference between pixels is removed before the spectra are summed; what remains testable is zero offset, template shape and width, at the sensitivity of E-03. All three use the same photons-as-ruler, so no independent reference enters.

**Literature.** Not applicable.

**Alternatives.** Agreement by construction.

**Standard practice.** Cross-check against an independent line, which the paper lists as future work (P-10).

**Strongest reading.** Photon-number-resolved calibration can be run on three multiplexed pixels at once; gross cross-pixel inconsistency is absent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 10-11, Fig. 8
- **Would settle it:** An external calibration reference common to the pixels.
- **Summary:** Multiplexed operation is shown; absence of calibration bias is largely built in by per-pixel calibration.

### E-05: Fig. 8 values include uncertainties

**Claim (verbatim).** "The reported ΔEFWHM values include the corresponding propagated 1σ uncertainties." (Fig. 8 caption)

**Internal evidence.** Panels of Fig. 8a print 2.220, 2.183 and 2.517 eV with no uncertainties; only Fig. 8b has one.

**Literature.** Not applicable.

**Alternatives.** Panels regenerated without the labels.

**Standard practice.** Print them (P-3).

**Strongest reading.** Only the combined value carries an uncertainty.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 8a, p. 11
- **Would settle it:** Adding the uncertainties.
- **Summary:** The three per-pixel values are printed without uncertainties.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
