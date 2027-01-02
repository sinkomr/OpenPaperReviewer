# Phase 3: Group E, Outlook

### E-01: monochromators and seeding

**Claim (verbatim).** "inserting a monochromator can reduce the SNR even if it increases the contrast of the correlation function." (Sec. 4)

**Internal evidence.** From Eq. 21 the penalty is 1−CV². For CV = 0.7 it is 0.51, enough to cancel a doubled contrast at equal counts. No monochromator or seeding data are shown.

**Literature.** [C-001] reports losses from fluctuations and ways to reduce them.

**Alternatives.** With count weighting the CV penalty disappears from the shot-noise variance (A-03), leaving contrast, flux and any non-shot noise. Flux lost in a monochromator, not treated here, would still lower SNR.

**Standard practice.** A guideline for operating modes should state the estimator it assumes (P-22).

**Authors' best reply.** Eq. 11 (Sec. 2.4) defines the estimator, and Sec. 4 says only that a monochromator "can" reduce the SNR "in certain cases". With the estimator named as a condition the sentence stands, so the finding is a caveat.

**Strongest reading.** Under equal-weight averaging, large pulse-energy fluctuations can offset a contrast gain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4, Eqs. 11, 21; C-001
- **Would settle it:** Compare weighted and unweighted SNR with and without a monochromator or seeding.
- **Summary:** Shown for equal pair weighting only; no monochromatic or seeded data.

### E-02: XFEL oscillators

**Check.** Worded as a possibility. The cited abstract [C-014] reports lasing of a cavity-based X-ray source; that pulse energy and pointing are stable enough for XPCS rests partly on expectation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-014
- **Summary:** A hedged outlook consistent with the narrow bandwidth reported for the cavity source.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
