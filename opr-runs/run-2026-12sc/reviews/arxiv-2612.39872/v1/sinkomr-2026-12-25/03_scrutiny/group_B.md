# Group B: Model and detection theory

### B-01: Ideal collective-quadrature squeezing

**Check.** The operator derivation in App. D 3 gives the variance relation directly; the coherent-state integral of Eqs. 6-7 treats means and is not by itself a variance proof, which App. D 2 acknowledges.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. D 3, Eqs. S.30-S.34
- **Summary:** Follows from the operator input-output relations of App. D 3.

### B-02: Distributed asymmetric loss leaks amplified noise

**Check.** Checked: with δ = 0 Eq. 13 equals Eq. 11 with λ = -2r - k; with no loss it gives exp(-2r)/2. The leak mechanism agrees with [C-007]. Exclusions (pump depletion, intermodulation, nonlinear loss) are stated in the Fig. 3 caption.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007
- **Summary:** Eq. 13 reduces to the correct symmetric-loss and lossless limits and matches the cited theory.

### B-03: Critical gain scales with loss asymmetry

**Check.** Differentiating Eq. 13 reproduces Eq. 14, its large-r limit gives Eq. 15, and 10 log10(4) = 6.0 dB.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 14-15
- **Summary:** Critical gain goes as 1/δ², so a doubling gives 6 dB.

### B-04: Receiver floor and reconstruction

**Check.** Eqs. 17-19 are mutually consistent: floor = 1 - η/2 = -0.105 dB for N_sys = 20.4. The stationarity assumption is stated; whether it holds is judged under E-01 and E-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 17-19
- **Summary:** Algebra is consistent for a stationary receiver.

### B-05: Statistical precision near the floor

**Claim (verbatim).** "approximately 10⁶ or more measurements are required to resolve squeezing." (Sec. V, p. 7; App. C)

**Internal evidence.** Eq. 20 and N_eff = 1.86e6 (App. C) recompute. App. C itself says resolving the distance above the floor differs from detecting squeezing below vacuum, while the main text words it as resolving squeezing. The 6.9σ follows from mean ΔR = 0.010 and counting noise alone.

**Literature.** Nothing further.

**Alternatives.** Receiver gain drift between pump states is not counted.

**Standard practice.** P-2.

**Strongest reading.** The count of records needed for a given statistical precision.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V; App. C
- **Would settle it:** State the estimate as statistical only and separate "below vacuum" from "above the floor".
- **Summary:** A statistics-only estimate of precision relative to the floor; drift is not included.

### B-06: Model levels for the lossy devices

**Claim (verbatim).** "the squeezing levels presented in Fig. 3 for the high loss cases only exceeds a modest -2 dB or -3 dB at amplified quadrature gains which exceed the breakdown gain" (Sec. VI E, p. 11)

**Internal evidence.** In Fig. 3a the -4 dB contour lies near 10-12 dB on/off gain inside the acquisition band, below the 15 dB breakdown gain of Sec. VI B; -2 to -3 dB is reached at about 5 dB.

**Literature.** Nothing further.

**Alternatives.** The sentence may intend another loss case; only one high-loss panel exists.

**Standard practice.** P-7.

**Strongest reading.** The high-loss device is predicted to give modest (about -4 to -5 dB) squeezing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Sec. VI B
- **Would settle it:** Correct the levels or the gains quoted.
- **Summary:** Fig. 3a shows about -4 dB already below the 15 dB breakdown gain.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04
- Registry changes made in this phase: none
