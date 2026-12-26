# Group E: DV and CV requirements

### E-01: Requirement at n = 4

**Claim (verbatim).** "At n = 4, a resolution of FWHM1 ≲ 0.4 eV suffices to reach F4 = 0.99 as long as η ≳ 99.8 %." (p. 17; Fig. 6a)

**Internal evidence.** Read from Fig. 6a at 600 dpi (±0.01 eV, ±0.0001 in eta): the F = 0.99 contour crosses eta = 0.998 near 0.38 eV and reaches 0.4 eV near eta = 0.9985.

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** No other reading changes the outcome.

**Standard practice.** Checklist items P-6 apply.

**Strongest reading.** About 0.38 eV at eta = 99.8 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a
- **Would settle it:** Tabulate the contour.
- **Summary:** At 99.8 % the contour allows about 0.38 eV; 0.4 eV needs about 99.85 %.

### E-02: Requirement at n = 16

**Claim (verbatim).** "reaching the same F16 = 0.99 requires simultaneously FWHM1 ≲ 0.2 eV and η ≳ 99.9 %" (p. 17-18; Fig. 6b)

**Internal evidence.** With perfect resolution F16 = eta^16. At eta = 0.999 this is 0.9841, so F16 = 0.99 cannot be reached; it needs eta >= 0.99^(1/16) = 0.99937. Fig. 6b itself puts the flat part of the 0.99 contour near 0.9994.

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** No other reading changes the outcome.

**Standard practice.** Checklist items P-6 apply.

**Strongest reading.** eta of at least 99.94 % together with FWHM1 of about 0.2 eV or better.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (3), Fig. 6b
- **Would settle it:** Correct the number in text and caption.
- **Summary:** 0.999^16 = 0.984, below 0.99; eta of at least 99.94 % is needed.

### E-03: CV more demanding than DV

**Claim (verbatim).** "DV architectures relax the requirement on resolution once detection efficiency is secured, whereas CV architectures require both detection efficiency and resolution to be simultaneously excellent" (p. 17)

**Internal evidence.** eta^n and R_nn both fall with n. The specific ranges n = 0-4 and n about 16 are application choices; p. 18 says the latter is specific to GKP breeding. The n = 0-4 range was not found stated in the fusion-based computation paper that was opened [C-011].

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** No other reading changes the outcome.

**Standard practice.** No specific control is required.

**Strongest reading.** At a fixed target fidelity, n = 16 needs better efficiency and resolution than n = 4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** Both error terms grow with n, so n = 16 is harder than n = 4.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
