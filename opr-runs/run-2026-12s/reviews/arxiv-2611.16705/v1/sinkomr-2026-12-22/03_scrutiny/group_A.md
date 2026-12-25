# Group A: Device and normal-state characterization

### A-01: Conductance quantization

**Check.** Fig. 1d shows plateaus at about 1, 2 and 3 in units of 2e2/h at 700 mK; the values read off the panel are within about 0.15 of the integers. Fig. 1c shows the matching diamonds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c,d
- **Summary:** Fig. 1d shows three plateaus near integer multiples.

### A-02: Half plateaus and subband spacing

**Check.** The diamond structure in Fig. 1c is consistent with half plateaus and a spacing near 2 meV. No uncertainty or extraction procedure is given; nothing later depends on the value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Summary:** Diamond structure is consistent with the stated spacing.

### A-03: Zero-bias enhancement

**Check.** Fig. 1e shows a narrow zero-bias maximum down to the onset of conduction, absent at 700 mK (Fig. 1c).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c,e
- **Summary:** Zero-bias maximum present at 7 mK and absent at 700 mK.

### A-04: Zero-bias conductance value

**Claim (verbatim).** "The measured conductance greatly exceeds its normal-state value, reaching values above 50 · 2e2 /h, yet remains finite." (p. 2)

**Internal evidence.** Fig. 1e saturates its colour scale at 3 (2e2/h), and no line cut shows the zero-bias value. The number cannot be read from the paper.

**Literature.** No reference cited.

**Alternatives.** Lead or line resistance and the lock-in excitation both limit a measured zero-bias conductance; neither is discussed.

**Standard practice.** A line cut at VSD = 0 at base temperature would show it. (P-9)

**Strongest reading.** The zero-bias conductance is above the top of the colour scale.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1e
- **Would settle it:** A zero-bias line cut with the series resistance stated.
- **Summary:** The value of 50 is not shown in any figure.

### A-05: Reference junction range

**Claim (verbatim).** "The switching current of the reference junction could be continuously tuned by VREF from zero to 1.5 µA, whereas the normal state resistance was approximately 20 Ω." (p. 2, Fig. 1f)

**Internal evidence.** Fig. 1f shows continuous tuning, with the current axis running to about 1.8 µA. Fig. S9c gives a mean switching current of about 2.37 µA at 7 mK for the reference junction of the same device, above the stated range; Fig. S4d (another cooldown) also exceeds it. No data for the 20 Ω value are shown.

**Literature.** None cited.

**Alternatives.** A different VREF setting or cooldown would explain the larger current in Fig. S9; the paper does not say.

**Standard practice.** State the range per cooldown. (P-9)

**Strongest reading.** The reference current is gate tunable from zero to more than 1.5 µA and far exceeds the SQPC modulation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; Fig. S9c
- **Would settle it:** The VREF and cooldown of Fig. S9 and the measured R(N) curve.
- **Summary:** Tuning shown; Fig. S9 has currents well above the stated upper value.

### A-06: Reproducibility of junction characteristics

**Claim (verbatim).** "Overall, the measurements indicate that the transport characteristics of both the superconducting quantum point contact and the reference junction are reproducible across devices and thermal cycles." (SI S1, p. 11)

**Internal evidence.** Figs. S1-S3 show plateaus, a zero-bias maximum and a tunable reference current. Fig. S4b (another cooldown of device A) shows a sloped G(VG) with no clear plateaus, and the onset voltage moves between cooldowns, as the text notes.

**Literature.** None.

**Alternatives.** Disorder that changes on thermal cycling would give what Fig. S4b shows.

**Standard practice.** Say which features reproduce and which do not. (P-7)

**Strongest reading.** Superconducting enhancement and gate control recur in all sets; plateau quality varies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4b
- **Would settle it:** The same figure of merit (plateau values and flatness) for each device and cooldown.
- **Summary:** Features recur, but one cooldown shows no clear plateaus.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
