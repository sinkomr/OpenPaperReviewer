# Group A: devices and measurement

### A-01: wafer parameters

**Check.** Recomputed: rho0 = 1/(ns e mu) = 1/(1.14e-3 C/m^2 x 200 m^2/Vs) = 4.4 ohm, matching the '~4 ohm' of p. 3 and the 4.5 ohm anchor of Eq. S32. No uncertainties are given (P-7); none of the conclusions needs them at the level stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Summary:** Standard wafer values; they give 4.4 ohm sheet resistivity, consistent with the text.

### A-02: large contact resistance

**Check.** Fig. 2 intercepts read at 600 dpi: about 415-425 ohm (a), 378-386 ohm (b), 355-385 ohm (c), each +/-5 ohm. The annulus resistance rho0 ln(Rb/Ra)/2pi is 0.4-4 ohm with the paper's parameters. Device (a) sits slightly above the 'typically' quoted range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Zero-field resistances of about 355-425 ohm in Fig. 2 against an annulus of a few ohms.

### A-03: size of the contact-to-bulk ratio

**Claim (verbatim).** "the contact resistance in the Corbino devices was almost two orders of magnitude larger than the bulk resistance of the two-dimensional electron gas" (Sec. II, p. 4)

**Internal evidence.** 300-400 ohm over the annulus resistance R0 = 0.5-1 ohm (p. 4) is 300 to 800. Over the sheet resistivity of about 4 ohm (p. 3) it is 75 to 100, and at 60 K, where the annulus is 2-4 ohm, it is about 85 to 180.

**Strongest reading.** The contact resistance exceeds the bulk resistance by about two orders of magnitude or more; against the annulus at low temperature the ratio is larger, several hundred.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Sec. II, pp. 3-4
- **Would settle it:** Say which resistance and temperature the ratio refers to.
- **Summary:** Almost two orders holds against the sheet resistivity; against the annulus resistance at low temperature the ratio is 300 to 800.

### A-04: linear I-V

**Claim (verbatim).** "the current-voltage characteristics remained linear both at zero and finite magnetic field, confirming ohmic operation of the contacts over the measurement range." (Sec. II, p. 3)

**Internal evidence.** No I-V curve appears in the main text or supplement. The current used is 1 uA; the range over which linearity was tested is not stated.

**Alternatives.** Self-heating or a weakly non-ohmic contact would be visible in such curves; nothing shown excludes them, though nothing suggests them.

**Standard practice.** A supplementary I-V at 0 and 0.2 T for one device per radius is routine.

**Strongest reading.** The data were taken at a single stated current of 1 uA.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 3
- **Would settle it:** Show I-V curves at 0 and 0.2 T.
- **Summary:** No current-voltage trace, current range or field values are shown.

### A-05: current independence of alpha

**Claim (verbatim).** "α was found to be independent of the applied current within the investigated range, indicating that the observed response is not caused by trivial contact-related nonlinearities." (Sec. II, p. 4)

**Internal evidence.** Neither the current range nor alpha versus current is given.

**Alternatives.** A field-dependent contact resistance that is linear in current would also give current-independent alpha, so the test does not address that alternative (the paper says as much in the next sentence).

**Strongest reading.** The paper's caveat that this does not exclude a field-dependent boundary contribution is correct.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 4
- **Would settle it:** Report alpha at two or more currents spanning a decade.
- **Summary:** Current independence is asserted without the currents or data.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
