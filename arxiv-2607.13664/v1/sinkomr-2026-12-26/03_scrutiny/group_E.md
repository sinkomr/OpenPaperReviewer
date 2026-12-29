# Group E: Counting statistics and photon-number resolution

### E-01: g(2) approaches unity

**Claim (verbatim).** "…g(2)VAP approaches unity with increasing Ib or Tb" (Fig. 7 caption)

**Internal evidence.** Plotted values fall to 1.10 (6 µA) and 1.07 (about 92 mK) at µin = 10. Panel (a) is labelled Tb = 97 mK, where Fig. 3(a) gives Ic of about 5.1 µA, so the 6 µA point would be above Ic; the bias points of Fig. 3(a) suggest 6 mK. No estimator, error bars or record count (P-7).

**Literature.** Not needed.

**Alternatives.** At large detected photon number g(2) tends to 1 for any fixed number of steps per photon (P-10).

**Standard practice.** Define g(2), give uncertainties.

**Strongest reading.** The plotted trend, with the temperature of panel (a) in doubt.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7, Fig. 3(a)
- **Would settle it:** The correct temperature of panel (a) and the g(2) definition.
- **Summary:** The trend is plotted, but panel (a)'s stated temperature conflicts with Ic.

### E-02: steps per photon become stabilized

**Claim (verbatim).** "…find that the number of VAPs generated per absorbed photon becomes effectively stabilized under specific conditions" (Abstract)

**Internal evidence.** Rests on Fig. 7. For a fixed m steps per detected photon and Poisson photons with mean λ, g(2) = 1 + (m − 1)/(mλ); with m = 3.2 and λ = 7.6 that is 1.09, close to the plotted end points, so the data are compatible with stabilization. But g(2) near 1 alone does not give the spread in m, and neither m nor its spread is shown against Ib or Tb. Fig. 8(a) shows at one operating point that counts cluster near multiples of about 3.

**Literature.** Not needed.

**Alternatives.** The fall of g(2) from about 120 at 1 µA could reflect a changing internal detection efficiency: Fig. 4 shows far more zero-step records than 3.8 detected photons would allow (e^-3.8 = 0.02).

**Standard practice.** Mean and variance of steps per photon at each bias point, from several µin (P-10, P-11).

**Strongest reading.** At 3 µA and 97–98 mK the count distribution has resolved humps near multiples of about 3 steps. That shows fairly reproducible steps per photon at that point; it does not show how the spread changes with conditions, since at low bias g(2) is dominated by pulses with no step.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Fig. 8(a), Fig. 4
- **Would settle it:** The fitted mean and width of steps per photon against Ib and Tb.
- **Summary:** Stabilization is visible at one point; its dependence on conditions is inferred from g(2) alone.

### E-03: step-count statistics at the Fig. 8 point are Poissonian

**Claim (verbatim).** "Under these conditions, both distributions follow Poisson statistics." (Fig. 8 caption)

**Internal evidence.** Judged for the step-count distribution, Fig. 8(a); the photon-number half is E-07. Counts read from the plot (±10 %) for k = 0…14: 46000, 330, 3200, 24000, 8800, 460, 3050, 9300, 1350, 760, 2400, 345, 440, 200, 75 (sum 100700, against Nall = 10^5). Minima at k = 1, 5, maxima at 0, 3, 7, 10: not Poisson. g(2) = <k(k−1)>/<k>² = 1.93 with <k> = 2.52. Several steps per Poisson photon require at least 1.90 (P-10).

**Literature.** Not needed; the result follows from the moments.

**Alternatives.** The paper gives no estimator. The "g(2)VAP ≈ 1" quoted beside this sentence points to the Fig. 7 measurement at µin = 10, where 1.09 is expected for 3.2 steps per photon. Leaving zero-step records out of Fig. 8(a) would also give 1.05, but cannot give the value near 120 of Fig. 7(a), and no definition turns this histogram into a Poisson one.

**Standard practice.** State the estimator and quote g(2) for both distributions.

**Strongest reading.** Poisson photon statistics are recovered once step counts are grouped into photon-number peaks (E-07). The step counts themselves are not Poissonian, so nothing "Poissonian" about them is transferred. The paper's photon-level result and Sec. IV, which speaks only of the photon-number distribution, stand.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8(a), Fig. 8 caption, Sec. III C
- **Would settle it:** The raw step counts and the formula used for g(2)VAP.
- **Summary:** The plotted step counts are visibly non-Poissonian; only the grouped photon numbers are Poisson.

### E-04: resolution emerges when fluctuation is suppressed

**Claim (verbatim).** "We further show that photon-number resolution emerges when the fluctuation of photon-induced vortex–antivortex pair generation becomes statistically suppressed." (Abstract)

**Internal evidence.** Humps separate when the spread of steps per photon is small against its mean, and Fig. 8(a) shows resolved humps. The paper's measure of suppression, g(2)VAP ≈ 1, comes from Fig. 7 at µin = 10, not from the µin = 1 data that show resolution, where the step-count g(2) is about 1.9 (E-03). The Fig. 8 point (97 or 98 mK) lies outside the Tb range of Fig. 7(b), which ends near 92 mK, and no unresolved point is analysed the same way to show that resolution "emerges".

**Literature.** None needed.

**Alternatives.** Resolution could follow from bias choice and dynamic range as well as from suppressed spread.

**Standard practice.** Show the step distribution per operating point with a resolution metric (P-11).

**Strongest reading.** Resolved photon-number humps appear at a bias point where steps per photon are fairly reproducible.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 7, 8
- **Would settle it:** Hump width over mean against Ib and Tb at µin = 1.
- **Summary:** Resolved humps appear at one point, but the link to suppressed fluctuation is not shown across conditions.

### E-05: photon-number resolution by counting

**Claim (verbatim).** "Under these conditions, we demonstrate photon-number-resolving capability by directly counting phase-slip-induced voltage quanta." (Abstract)

**Internal evidence.** Fig. 8(a) shows humps for 0, 1, 2, 3 and at least 4 photons. One photon corresponds to about 3.3 steps on average, with spread: counts between humps are sizeable (8800 at k = 4, 1350 at 8, 760 at 9). Photon numbers come from a multi-Gaussian fit of the whole ensemble. No per-event thresholds, confusion matrix or error rate. At 3 µA the current limit is about 14 steps, where the plot ends, so the top hump is compressed.

**Literature.** Photon-number resolution with nanowire detectors exists by other means [14], not opened.

**Alternatives.** None for the existence of humps.

**Standard practice.** Misassignment probabilities or a detector tomography (P-11).

**Strongest reading.** The humps for 0, 1 and 2 photons are well separated, which is a demonstration in the histogram sense. Statistical resolution of 0 to about 3 photons with overlap; a count of flux steps, about 3 per photon, not of photons one to one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Would settle it:** Single-shot assignment fidelity per photon number from two or more µin values.
- **Summary:** Humps are resolved, but single-shot resolution is not quantified.

### E-06: 3.22 steps per photon

**Check.** The plotted counts give 2.52 steps per pulse, or 3.3 per absorbed photon at ηµin = 0.77, agreeing with 3.22 within reading error. It assumes η = 76 % (measured in ETF-TES mode) and the calibration of µin; the zero-count fraction 0.46 matches exp(−0.77). "Φ0/photon" is an odd unit for a number.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(a), Eq. (4)
- **Summary:** Reproduces from the plotted counts, given η and µin.

### E-07: inferred photon distribution is Poissonian

**Check.** Fig. 8(b) values give <n> = 0.77 and g(2) = 0.97, as stated, and lie close to Poisson(0.77). The quoted χ² = 3.41 could not be recomputed from plotted values. The Poisson mean is fixed by η and µin, and the humps are fitted with free weights, so this is a real, if modest, check.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(b)
- **Summary:** The inferred probabilities agree with Poisson(0.77).

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-05
- Registry changes made: in Phase 7, E-03 narrowed to the step-count statement and marked not headline (photon half is E-07)
