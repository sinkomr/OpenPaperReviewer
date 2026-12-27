# Group C: Measured ratio and fits

### C-01: Early suppression independent of fluence

**Claim (verbatim).** "a rapid initial suppression virtually independent of fluence in the measured range" (p. 5)

**Internal evidence.** Fig. 4B: the six traces (F_end 1.2 to 30.1 nJ/µm², a factor of 25) overlap within error bars up to about 25-30 fs, falling from about 5.9 to 5.2 % (±0.2). This is visible in the data without the fit.

**Literature.** None needed.

**Alternatives.** As a statement about R against the delay setting it stands. What causes it is D-01.

**Standard practice.** Six fluences, two scan directions and 500 shots per point are good practice (P-11).

**Strongest reading.** As written, for R against nominal delay.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4B
- **Summary:** Directly visible: traces over a 25-fold fluence range coincide early.

### C-02: Later divergence with fluence

**Claim (verbatim).** "a divergence of traces at later times with higher fluences yielding a larger ratio R" (p. 5)

**Internal evidence.** Fig. 4B: at 100-125 fs R is about 5.1-5.2 % at the highest fluence and about 4.4-4.6 % at the lowest, several error bars apart and ordered in fluence.

**Literature.** None needed.

**Alternatives.** A fluence-dependent change of I220 would also enter R; the paper does not show I220 for all fluences.

**Standard practice.** Showing I220 and I222 separately for each fluence would locate the change (optional).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4B
- **Summary:** Ordering of late-time traces with fluence is clear in the data.

### C-03: Response time of 18.6 fs

**Claim (verbatim).** "The globally fitted response time of τ = 18.6 ± 2.1 fs characterizes this collective response" (p. 6)

**Internal evidence.** Table S1 gives this from a seven-parameter global fit (228 points, χ² = 503.3, reduced 2.27), with errors scaled by √χ²ν. The quoted ±2.1 fs is the covariance-matrix error of one model. It does not include: the 5 % time-scale uncertainty except point by point (a common scale error moves τ by the same fraction); the non-linear intensity profile (B-04); any instrument response (B-01); or the choice of exponential response and phonon form. τ is coupled to R0, ΔR0 and t0; the fitted t0 uncertainty (2.9 fs, against a 2 fs prior scaled by 1.5) shows the data do not constrain t0. The abstract's "sub-20-fs" is less than one quoted standard deviation from 20 fs. With G(t, τ) as defined, the fluence-weighted suppression reaches half its final size only near t = 47 fs (computed from Eq. S4).

**Literature.** None bears on the value.

**Alternatives.** Instrumental smearing, or a setting-dependent instrumental factor, would give an apparent time constant (D-01).

**Standard practice.** Deconvolution, fits with alternative response functions and intensity profiles, and a parameter correlation matrix (P-2, P-13).

**Strongest reading.** Under the stated model and time axis, R falls with an effective constant of roughly 20 fs; the systematic uncertainty is unquantified and it is not an intrinsic electronic time.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Table S1, Eqs. S3-S4, Fig. 3
- **Would settle it:** refit with the measured intensity profile and a measured instrument response, with systematic errors propagated.
- **Summary:** A model parameter without instrument response or profile systematics.

### C-04: The model describes the data

**Check.** The curves follow the trends and residuals stay within about ±6 % (Fig. S6). Reduced χ² = 2.27 with 221 degrees of freedom is far outside statistical scatter, so either errors are underestimated or the model is incomplete; the highest-fluence points near 40-70 fs sit above the curve (P-11).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1, Fig. 4B
- **Would settle it:** residuals by fluence and delay against an explicit error budget.
- **Summary:** Trends are reproduced but the fit is statistically poor.

### C-05: Measured fluence profile gives the same fit

**Check.** Page 27 asserts that using the measured (220) profile or the monochromator scan gives τ ≈ 19 fs, without figure, parameters or χ². Both proposed profiles are dN/dE, not the arrival rate (B-04), so even if shown they would not answer the concern.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 27
- **Would settle it:** the alternative fits, including one using the time-domain profile.
- **Summary:** The robustness test is asserted but not shown.

### C-06: Linear (220) intensity indicates flux ramp and intact cores

**Check.** Fig. 4A shows I220 roughly linear in nominal delay. Core ionisation at these doses (about 10^-7 of atoms absorb a photon by 50 fs) could not change I220 measurably, so the conclusion on cores is right for that reason rather than from linearity. The flux ramp is inferred from I220 itself (B-04).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4A, Fig. 3
- **Would settle it:** I220 normalised by the single-shot spectrometer.
- **Summary:** Cores are unaffected, but linearity does not establish a linear flux in time.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03
- Registry changes made in this phase: none
