# Phase 3, group C: Energy-resolved dynamics

### C-01: Upper states fill first

**Check.** Fig. 3C peaks move from about 0.3 ps (interval 6) to about 0.7 ps (interval 2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3C; paper: Table 1
- **Summary:** Fig. 3C peaks move from about 0.3 ps (interval 6) to about 0.7 ps (interval 2).

### C-02: Timing of the depletion maximum

**Claim (verbatim).** "The depletion of the states below EF reaches the maximum at nearly the same time as the highest occupation is reached on the high-energy slice" (Sec. IIIB, p. 10)

**Internal evidence.** From Table 1, the interval-1 step reaches 95 percent of its height at about 0.57 ps and interval 6 peaks near 0.28 ps, a gap of 0.2-0.3 ps (about ±0.1 ps from the interval-1 fit errors). The interval-1 points in Fig. 3C are already near their floor by about 0.2-0.4 ps, within their scatter.

**Literature.** None needed.

**Alternatives.** A 0.3 ps difference is below the 475 fs cross-correlation, so "nearly the same time" can be read either way; a step without decay has no sharp maximum.

**Standard practice.** Uncertainty on the time of maximum. (P-8)

**Strongest reading.** Depletion saturates within a few hundred fs of the peak of the highest slice, within the time resolution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; paper: Fig. 3C
- **Would settle it:** Times of maximum with uncertainties for all intervals.
- **Summary:** Holds within the time resolution; the fit parameters place saturation 0.2-0.3 ps after the high-energy peak, a difference the points cannot settle.

### C-03: Rise time grows toward EF

**Check.** 0.68 - 0.47 = 0.21 ps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** 0.68 - 0.47 = 0.21 ps.

### C-04: Correlation of rise and onset

**Claim (verbatim).** "This indicates these two parameters are not independent of each other and are both influenced by the non-equilibrium electron dyanmics in a similar way." (Sec. IIIB, p. 10)

**Internal evidence.** Both parameters rise from interval 6 to interval 2. No covariance, fit window or rate model is given; the paper says a rate-equation treatment is out of scope.

**Literature.** None.

**Alternatives.** Covariance between onset and width in a step fit; both following from cascade filling.

**Standard practice.** Report parameter correlations (P-13). (P-13)

**Strongest reading.** Both parameters increase toward EF.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10, Table 1
- **Would settle it:** Fit covariance matrix, or a fit with onset fixed.
- **Summary:** A common trend with energy may be fit covariance; neither covariance nor a model is given.

### C-05: Slower, less exponential decay at low energy

**Claim (verbatim).** "For lower E-EF the decay slows down and starts to deviate from the exponential fit." (Sec. IIIB, p. 11)

**Internal evidence.** tdecay grows from 1.24 to 3.91 ps. In Fig. 3C the visible misfit is mainly near the peak of interval 2; no residuals or goodness of fit are shown.

**Literature.** Sobota et al. also found a slower component at low energy in p-type samples [C-001].

**Alternatives.** Rise-decay overlap in the fit function.

**Standard practice.** Residuals (P-13). (P-8, P-13)

**Strongest reading.** Decay times lengthen toward EF.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; paper: Fig. 3C
- **Would settle it:** Residual plots and reduced chi-square for each fit.
- **Summary:** Slowing is clear (1.24 to 3.91 ps); deviation from the fits is small and not quantified.

### C-06: Flat hole population

**Check.** Interval 1 stays near -0.85 (the plotted units) to about 4 ps, then recovers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3C
- **Summary:** Interval 1 stays near -0.85 (the plotted units) to about 4 ps, then recovers.

### C-07: Fit function, Eq. (4)

**Claim (verbatim).** "We quantified the relative rise and decay times by fitting the data with a phenomenological function of the form" (Sec. IIIB, p. 10, Eq. (4))

**Internal evidence.** With I = A erf(2 sqrt(ln2)(t-t0)/trise) exp(-(t-t0)/tdecay), for t much earlier than t0 the erf tends to -1 and the exponential grows, so I tends to minus infinity. For interval 6 at t = t0 - 2 ps, I = -A exp(2/1.24) = -5.0 A. The curves in Fig. 3C are zero there and reach half height near tonset, as for (A/2)[1 + erf(...)] exp(...).

**Literature.** Not needed.

**Alternatives.** A typographical omission of '1 +'; a Heaviside factor would give a zero start but half-height after tonset.

**Standard practice.** State the exact function fitted. (P-9)

**Strongest reading.** The fits appear to use a broadened step times an exponential.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (4); paper: Fig. 3C
- **Would settle it:** The exact fitted expression.
- **Summary:** Eq. (4) as printed is negative and unbounded before onset, unlike the plotted fits.

### C-08: Hot Fermi-Dirac cannot give the flat hole population

**Claim (verbatim).** "a time-dependent temperature variation in a Fermi-Dirac-like surface state population does not describe the nearly flat hole population up to ~4 ps" (Sec. IIIB, p. 11)

**Internal evidence.** No Fermi-Dirac calculation of interval 1 is shown.

**Literature.** Crepaldi et al. [C-002] use a time-dependent temperature and a time-dependent chemical potential, both exponential, and report good fits above and below the chemical potential in n-type Bi2Se3 at 100 K. Wang et al. [C-003] likewise fit temperature and chemical potential.

**Alternatives.** Saturation of the depletion: at kT above about 0.1 eV the occupation in a window below EF changes slowly with T; together with a falling chemical potential this can give a plateau. This is a hypothesis; it was not computed here for interval 1.

**Standard practice.** Show the model curve that fails (P-26). (P-26)

**Strongest reading.** A single exponential does not describe the hole signal; whether a hot Fermi-Dirac with T(t) and mu(t) does is untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11; C-002
- **Would settle it:** Fit of interval 1 with a Fermi-Dirac model with T(t) and mu(t), convolved with the resolution.
- **Summary:** No model is computed, and ref. 43 also varied the chemical potential, which the sentence leaves out.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
