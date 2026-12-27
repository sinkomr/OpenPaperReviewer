# Group C: SOFC maps

### C-01: SOFC spatial domains resolved

**Check.** Fig. 7 HQNN maps show the channels, the NiO-YSZ support and the thin outer LSM ring where the Rietveld maps do.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Summary:** The regions seen in the Rietveld maps appear in the HQNN maps.

### C-02: Bulk relative errors below 5-10 %

**Claim (verbatim).** "Across the vast majority of the bulk active ceramic matrix, relative errors remain minimal, typically below 5–10%" (Sec. 3.2)

**Internal evidence.** From the colour scale: median relative error 0.06 (YSZ) and 0.04-0.05 (NiO); about 75 % and 87 % of pixels are below 0.10. LSM, a thin ring and not the bulk matrix, has median 0.11. Medians of YSZ are about 2 wt% above and NiO about 2.5 wt% below Rietveld.

**Literature.** No outside source needed.

**Alternatives.** Rietveld is a reference with its own error, not truth.

**Standard practice.** Stated summary statistics; none are given (P-3).

**Strongest reading.** As written for the YSZ and NiO matrix.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** Recovered YSZ and NiO errors fit the stated range; LSM is higher and there is a small bias.

### C-03: Low error said to confirm sum-to-one

**Check.** The softmax layer (Sec. 2.1) makes the weights sum to one for any input, including noise. Small errors cannot confirm it, and it says nothing about correctness.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.1
- **Would settle it:** Reword: the sum is imposed by construction.
- **Summary:** Sum-to-one is enforced by softmax, not confirmed by the errors.

### C-04: LSM layer captured

**Check.** The ring is present in the HQNN LSM map at matching position and concentration (median about 48 vs 50 wt% on strongly LSM pixels); pixelwise error there is about 10 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Summary:** The LSM ring is reproduced.

## Group C summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
