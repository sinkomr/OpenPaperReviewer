# Group A: Detector read-out and calibration

### A-01: Threshold steps show number resolution

**Check.** Fig. 1b,c show plateaus and steps in both channels, which is what amplitude proportional to the number of fired pixels gives; pixelated and tapered SNSPD number resolution is established [C-012]. The D2 curve has a small rise near 110–120 mV that the text does not discuss; it lies near the HIGH setting of 100 mV and does not change the step structure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b,c
- **Summary:** Both channels show clear plateaus and steps against threshold.

### A-02: Outcomes track photon number

**Check.** The printed matrices are close to diagonal. A two-photon event reading as one with probability 0.11–0.12 is close to the 1/8 chance that two photons hit the same one of 8 pixels, which supports the pixel picture. The reconstruction itself is in S1, which was not available.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d,e
- **Summary:** Diagonal entries of both matrices are 0.878 or higher.

### A-03: Multi-photon class of the response matrix

**Claim (verbatim).** "In the numerical reconstruction, photon numbers 𝑘 ≥ 3 are grouped into a single multi-photon detection class." (§2, p. 3; matrix values in Fig. 1d,e)

**Internal evidence.** The grouping is stated; the matrices are printed without uncertainties. In D1 the k=2 and k≥3 rows are identical (0.000, 0.114, 0.886). With 8 pixels read in parallel, three photons should read as a single one far less often than two (all three in one pixel, about 1/64 ≈ 0.016, against 1/8 for two); D2 (0.012) behaves that way and D1 does not.

**Literature.** Maximum-likelihood detector tomography with input states of known statistics is established [C-015]; its application here cannot be checked without S1.

**Alternatives.** Identical rows may reflect too little weight on k≥3 in the μ sweep, a constraint or regularization in the fit, or a detector property. The main text rules none of these out.

**Standard practice.** Uncertainties on the entries and the calibration sweep are expected (P-16).

**Strongest reading.** The LOW/HIGH read-out separates 0, 1 and 2+ well; the k≥3 row of D1 is not established.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d,e; C-015
- **Would settle it:** S1 with the μ sweep, the raw outcome fractions, the estimator constraints and uncertainties on each matrix entry.
- **Summary:** Reconstruction is only in S1; the D1 values for three or more photons look unphysical for 8 pixels.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
