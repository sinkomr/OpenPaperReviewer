# Scrutiny, group E: Conclusions

### E-01: α tunable over an order of magnitude

**Check.** Within wafer 2 alone, median α runs from 26.4 to 658, a factor of 25.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** Within wafer 2 alone, median α runs from 26.4 to 658, a factor of 25.

### E-02: α3 could satisfy requirements

**Claim (verbatim).** "The previously defined strict factor of five reduction may be loosened, and α3 could satisfy requirements whilst yielding a more manufacturable and reproducible TES compared to α4." (Sec. 5)

**Internal evidence.** No required loop gain, NET target, P_electrical or bath temperature is given. The conclusion is hedged ("may", "could"). α3 lowers median α by 2.8 (D-06), against the 5.4 from control to target. To make up a factor of 5.4/2.8 = 1.9 in L with P alone, P must fall by that factor at fixed G and T_c. Since P_bias + P_optical = K(T_c^n - T_b^n), this needs a stated T_b, n and optical load.

**Literature.** No source cited.

**Alternatives.** None of the needed inputs can be inferred from the paper.

**Standard practice.** A loop-gain and noise budget (P-7).

**Strongest reading.** α3 lowers median α by about 2.8 in unreleased devices and is a reasonable candidate for released-array testing; meeting the noise requirement is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 5; Table 1
- **Would settle it:** A loop-gain/noise budget giving the needed α×P, and released α3 noise spectra at the proposed bath temperature.
- **Summary:** α3 is a supported candidate to test; that it could meet requirements has no budget, bath-temperature data or released-device result behind it.

### E-03: Elevated bath temperature lowers loop gain

**Check.** Raising T_b lowers the power to reach T_c, and so L in Eq. 1; the size of the effect is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 5; Eq. 1
- **Summary:** Raising T_b lowers the power to reach T_c, and so L in Eq. 1; the size of the effect is not given.

### E-04: Bath-temperature experiments were done

**Claim (verbatim).** "In parallel, we have experimented with decreasing Pelectrical through elevating our focal plane temperature." (Sec. 1)

**Internal evidence.** No data.

**Literature.** None cited.

**Alternatives.** None.

**Standard practice.** Show P_electrical and noise against bath temperature.

**Strongest reading.** The authors report having tried it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 1
- **Would settle it:** Data against bath temperature.
- **Summary:** No result of these experiments is shown.

### E-05: Released arrays in fabrication

**Claim (verbatim).** "Full detector arrays of both α3 and α4 released detectors are currently being fabricated." (Sec. 5)

**Internal evidence.** Status statement.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** None.

**Strongest reading.** Arrays are reported to be in fabrication.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 5
- **Would settle it:** Results from those arrays.
- **Summary:** A statement of work in progress that nothing in the paper can test.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
