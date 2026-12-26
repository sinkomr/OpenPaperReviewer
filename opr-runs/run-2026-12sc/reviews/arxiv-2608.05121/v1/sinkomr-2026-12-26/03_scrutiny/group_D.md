# Group D: NIST FTS characterisation of Array 1

### D-01: Array 1 low edge at NIST

**Check.** Fig. 8 right: the eight spectra cross 0.5 between about 325.8 and 326.3 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Summary:** The zoomed panel of Fig. 8 crosses half maximum near 326 GHz.

### D-02: Agreement with the VNA cutoff

**Claim (verbatim).** "which confirms direct room-temperature measurements of the feedhorn waveguide cutoff taken with a millimeter-wave vector network analyzer" (Sec. 2.4, p. 8)

**Internal evidence.** No VNA number or plot is shown.

**Literature.** [C-001, arXiv:2604.22075] says VNA and FTS measurements are consistent with thinner-than-goal plating giving a cutoff of about 320 GHz (design 330 GHz), then a second plating of all 350 GHz arrays to about 330 GHz. Its text gives no 326 GHz VNA value for Array 1. Its figures, inspected in Phase 7, include no cutoff or passband plot. Medium because Array 1's plating state at the FTS test is unknown.

**Alternatives.** Array 1's feedhorns may have been in an intermediate plating state; the paper does not say.

**Standard practice.** Quote both numbers for an agreement claim (P-18).

**Strongest reading.** The FTS edge of 326 GHz was measured; its agreement with the VNA is asserted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-001
- **Would settle it:** The VNA cutoff value, with its uncertainty, for the Array 1 feedhorns as they were in the FTS test.
- **Summary:** No VNA value is given here, and the text of the cited paper reports about 320 GHz after first plating, not 326 GHz.

### D-03: Which arrays were replated

**Claim (verbatim).** "Subsequent arrays had feedhorns receive an additional round of gold plating in order to reduce the diameter of the waveguide aperture" (Sec. 2.4, p. 8)

**Internal evidence.** The sentence implies Array 1 was not given the second plating, and Sec. 3.1.3 names Array 2 as the one given additional gold.

**Literature.** [C-001] says "a second round of electroplating is applied to all 350 GHz arrays"; a related later preprint [C-007] says the other two arrays, like the third, underwent two rounds. Neither says when Array 1 was replated, so it may have followed the NIST test.

**Alternatives.** Array 1 replated after the NIST FTS run; or replated to a lesser thickness; or not replated.

**Standard practice.** Record the state of the hardware for each measurement (P-3).

**Strongest reading.** Arrays 2 and 3 received additional plating; Array 1's plating history at each measurement is unclear.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-001; C-007
- **Would settle it:** A table of plating runs and VNA cutoffs for each of the three feedhorn arrays.
- **Summary:** Later arrays were replated, but the cited work says all 350 GHz arrays received a second plating, Array 1 not excepted.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
