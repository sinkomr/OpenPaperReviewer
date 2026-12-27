# Group A: Samples, measurements and spectral fits

### A-01: Zero-field GS and ES positions

**Check.** Fig. 6d-f (0 T) gives fitted GS energies of about 832, 841 and 838.5 meV (±0.5), and the ES envelopes lie 36-39 meV above, as stated. Cross-check with the outside slopes in [13] (C-001): -2.0 meV per ML and -4.4 meV per % In predict Sample A at 841 + 2.0 x 2.6 - 4.4 x 3 = 833.0 meV from Sample B (18.6 ML to 16.0 ML, 0 to 3 % In) against 832 measured, and Sample C at 841 - 2.0 x 1.4 = 838.2 against 838. The three numbers are consistent with each other and with the stated growth parameters. No uncertainty is given for the ES centres, which are broad envelopes; "approximately" covers it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** GS and ES positions match Figs. 1c and 6 and the growth parameters through the slopes of [13].

### A-02: Field evolution of GS and ES shapes

**Check.** Fig. 2 and Fig. 6a-c show a single GS band at all fields and an ES envelope that develops shoulders and weak maxima with field. The description is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figs. 2 and 6a-c show a single GS band and an increasingly structured ES envelope.

### A-03: Three ES components describe the series

**Claim (verbatim).** "Two ES components were insufficient to reproduce the field-dependent evolution, particularly at higher fields, whereas three provided a consistent description across the measured series." (Sec. III A, p. 3)

**Internal evidence.** The three-component fits are shown in Fig. 2 and look adequate by eye at high field. No two-component fit, residual, goodness-of-fit measure or model-selection criterion is shown, so "insufficient" is asserted. The fitted bands in Fig. 6d and 6f are erratic below about 4 T: the band edges (FWHM times amplitude ratio) jump between neighbouring fields and the component centres cross and exchange (Fig. 6d near -3.5 T and +1 T; Fig. 6f for |B| < 3 T). With a common linewidth for all four components and an unresolved zero-field envelope, the decomposition is not unique at low field, and no fit uncertainties are given. At 6-9 T the three components are smooth and well separated (readings in 00_extraction.md).

**Literature.** No source is cited for the decomposition choice; the P-24 benchmark (Hogg et al., C-008, opened in Phase 7) supports parameter uncertainties and alternative models but gives no criterion for the number of components.

**Alternatives.** A different number of components, free linewidths per component, or constraints from the calculated intensities would give different component energies at low field; nothing in the paper excludes that.

**Standard practice.** A stated criterion for the number of components, residuals, and parameter uncertainties (P-24, P-8, P-10, P-21). These are what the claim needs; none is given.

**Strongest reading.** At fields above about 4 T a three-component fit with common linewidth describes the ES envelope and gives smooth component energies; at lower fields the decomposition is not constrained and the component energies are not reliable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6d,f (erratic bands below about 4 T); paper: Fig. 2 (fits shown)
- **Would settle it:** component energies with fit uncertainties for every field, and the same series fitted with two components, four components and free linewidths.
- **Summary:** Three components describe the high-field spectra; low-field components are unstable and unsupported by any criterion or uncertainty.

### A-04: Sample growth parameters

**Check.** Table I gives 16.0, 18.6 and 20.0 ML with 4.88, 5.67 and 6.10 nm, which is 0.305 nm per ML in each row (half the GaSb lattice constant is 0.305 nm), and In0.03 for A only. The text agrees. The QW thickness for Sample C is later given as 6.0 nm (p. 6; see Q-11): a Cosmetic inconsistency with 6.10 nm in Table I, noted here and in the synthesis.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Text and Table I agree and the ML-to-nm conversion is consistent.

### A-05: Polarization method

**Check.** Fixing the analyser and reversing B is a standard way to obtain both circular components when the optical path and its polarization response must stay unchanged; by time-reversal symmetry sigma+ at +B equals sigma- at -B. The paper gives no calibration of the analyser or check of residual linear polarization, which is a note only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A standard procedure, stated and used consistently in Fig. 6; no analyser calibration is given.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-01
- Registry changes made in this phase: none
