# Group D scrutiny: Phase-space measurements and squeezing

### D-01: Gains in phase space

**Claim (verbatim).** "corresponding to a phase-sensitive gain of 17 dB" (p. 5; Fig. 5(b))

**Internal evidence.** Read from Fig. 5: reflected ring radius ≈ 1.15, amplified half-length in (b) ≈ 5.5–6.4, a ratio of 13.6–15 dB. A 7.1-fold ratio (17 dB) would put the ends beyond the ±7 axis. Similarly (a) reads about 11 dB against the stated 9 dB. The definition may differ (for example a fit).

**Literature.** None.

**Alternatives.** Radii in the figure read with about ±1.5 dB uncertainty; a different reflected reference.

**Standard practice.** Give the definition (P-11).

**Strongest reading.** Phase-sensitive gain of order 15 dB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a,b)
- **Would settle it:** The formula and numbers behind 9 dB and 17 dB.
- **Summary:** The plotted ellipse reaches about 14 dB over the reflected ring; how 17 dB was obtained is not stated.

### D-02: Vacuum-noise squeezing

**Claim (verbatim).** "we observe enhanced gain and noise performance and, most importantly, phase-sensitive operation of the ICTA with generation of vacuum-noise squeezing." (p. 2; p. 5; Abstract)

**Internal evidence.** Std ratios 0.986 (squeezed) and 1.382. The amplified quadrature rises by 91 %, unambiguously. The squeezed one falls by 2.8 %, against 3.33 % for perfect squeezing with N ≈ 15. Statistical error: see D-03. Off and on are separate acquisitions; a 0.1 dB (2 %) drift of chain gain or noise between them would be of the size of the effect. No repeat, interleaving or control with JVS on and ICTA at zero coupling is reported. The abstract gives no number.

**Literature.** Two-mode squeezing correlations from dc-biased junctions are established [C-003]; so squeezing is physically expected.

**Alternatives.** Drift of the amplifier chain; a change of noise reaching the HEMT when the device changes state; choice of the quadrature angle after seeing the data (small, since the antisqueezed axis is well defined).

**Standard practice.** Interleaved on/off cycles, many repeats, error from their scatter (P-19).

**Strongest reading.** Data consistent with vacuum squeezing and with the model, at about 2σ statistical and unknown systematic error. Phase-sensitive amplification of the vacuum is clearly seen.

**Headline rule.** The narrower statement stands, so Major.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(f,g); p. 5
- **Would settle it:** Interleaved repeated on/off acquisitions, giving the squeezed-variance ratio with scatter between repeats and a drift control.
- **Summary:** The squeezed-quadrature variance is lower by 2.8 %, but the statistical error from 25,600 points is at least 1.25 %, with no drift control: an indication at about 2σ.

### D-03: Stated uncertainty of the variance reduction

**Claim (verbatim).** "This corresponds to a small but significant variance reduction of (2.8 ± 0.6) % in the squeezed quadrature" (p. 5)

**Internal evidence.** Calculation: the relative standard error of a sample variance of n Gaussian points is sqrt(2/(n − 1)) = sqrt(2/25,599) = 0.88 %. For the ratio of two independent variances it is √2 × 0.88 = 1.25 %. So 2.8 % is 2.2σ, not the 4.7σ implied by ±0.6 %. How ±0.6 % was obtained is not stated. It equals the standard error of the ratio of standard deviations, 1.25/2 = 0.63 %, so it may not have been doubled for the variance (hypothesis); a least-squares fit to the histogram bins can understate the error. Drift only adds to it.

**Literature.** Standard sampling theory.

**Alternatives.** More than 25,600 points per histogram, or a paired estimate from interleaved data: neither is stated.

**Standard practice.** State the estimator and take the error from repeats (P-19).

**Strongest reading.** A reduction of 2.8 % with standard error at least 1.25 %.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5 (25,600 points per histogram)
- **Would settle it:** The error estimator, or repeated acquisitions.
- **Summary:** For 25,600 independent Gaussian points each, the variance ratio has a standard error of 1.25 %, twice the quoted 0.6 %.

### D-04: Ceiling on observable squeezing

**Check.** 0.5/15 = 3.33 %. N ≈ 15 has no stated uncertainty, and a 10 % error in N would move the ceiling by 0.3 %. The text prints "0.5/N" as a fraction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5; S3 B
- **Summary:** 0.5/15 = 3.33 %; the uncertainty of N is not given.

### D-05: Edge-of-step behaviour

**Claim (verbatim).** "we observe a transition toward phase-preserving behavior and a reduction in squeezing, which we attribute to increased phase noise as the JVS voltage-locking weakens." (p. 5; Fig. 5(e))

**Internal evidence.** The axis ratio drops from about 9 in (c) to about 4 in (e). The figure shows a narrow open ellipse, and no noise or linewidth versus bias is measured.

**Literature.** None.

**Alternatives.** Lower effective pump (smaller r) at this bias; detuning of the locked phase; both also open the ellipse.

**Standard practice.** Phase variance versus bias, or a model (P-7).

**Strongest reading.** Phase-sensitive anisotropy is reduced near the edge.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(e)
- **Would settle it:** Linewidth or phase variance against bias across the step.
- **Summary:** The lower anisotropy at 11.96 GHz is seen; phase noise is not measured or separated from a lower squeezing parameter.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
