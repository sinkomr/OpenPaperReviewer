# Group E: Flux noise

### E-01: Flux-noise amplitude

**Check.** Echo: Gamma/2pi about 26 kHz at 4.69 GHz/Phi0 (offset ~1 kHz) gives 6.4 uPhi0 via sqrt(A ln 2); Ramsey slope with |ln(2 pi x 1 Hz x 10 us)| = 9.7 gives 6.9. Uncertainties are fit errors; an exponential model gives about 20 % more, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b; App. G
- **Summary:** Slopes read from Fig. 5b reproduce the values.

### E-02: Flux noise comparable to a conventional device

**Claim (verbatim).** "It gives 9.2(5) µΦ0/√Hz from Ramsey measurements and 7.5(3) µΦ0/√Hz from Hahn echo measurements" (Sec. IV; App. G)

**Internal evidence.** The headline statement that flux noise is comparable to conventionally wired qubits rests on this reanalysis: 6.9/6.4 against 9.2/7.5.

**Literature.** The comparison data are not published in C-001 (arXiv v1 carries no flux-noise amplitude), so they cannot be checked.

**Alternatives.** Device-to-device spread; both devices exceed the 1.2 to 4.3 uPhi0 quoted from literature, which the paper says.

**Standard practice.** Same process, SQUID geometry and cryostat: a reasonable comparator, one device each.

**Strongest reading.** Comparable to the chosen comparator.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. G
- **Summary:** The XYZ-line qubit shows no more flux noise than the same-process conventional device, supporting "comparable".

### E-03: No measurable added flux noise

**Claim (verbatim).** "so the strong coupling of the XYZ line adds no measurable flux noise" (Sec. IV; App. G)

**Internal evidence.** The conventional device is noisier (9.2/7.5), so a line contribution below the spread between devices would be hidden; both devices are well above the literature values, for unexplained reasons.

**Literature.** The literature range is taken from the paper, not rechecked.

**Alternatives.** Line noise adding in quadrature to a lower intrinsic level on this chip; the paper bounds Johnson (E-04) and triboelectric noise (ratio 1.08(5) against 1.23(8)) but not other room-temperature 1/f sources.

**Standard practice.** An on-chip control or a bias-current-dependent or attenuation-dependent test (P-3).

**Strongest reading.** No excess over the chosen comparator is seen.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; App. G
- **Would settle it:** Flux noise on XYZ and two-line qubits of one chip, or against added line attenuation.
- **Summary:** Excess noise smaller than the device-to-device spread is not excluded.

### E-04: Johnson-noise dephasing

**Check.** M sqrt(4 kB x 0.16 K / 50 ohm) = 0.0127 uPhi0/rtHz; (1/4)(2 pi x 4.69 GHz/Phi0)^2 S = 3.5e4 s^-1, 28.6 us.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. D; App. G
- **Summary:** Recomputes to 0.0127 uPhi0 and 28.6 us.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
