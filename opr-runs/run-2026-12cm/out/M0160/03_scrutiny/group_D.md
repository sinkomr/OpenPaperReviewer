# Phase 3: Group D: Kinetics and fluence dependence

### D-01: Biphasic free-carrier decay

**Check.** Fig. 2d shows a fast fall to about 1.7 by 500 ps and a slower tail to 6 ns.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Summary:** Fig. 2d shows it clearly.

### D-02: Exciton maximum at 0.5 ns

**Claim (verbatim).** "The 𝜌𝑋 kinetics reaches maximum at approximately 0.5 ns, where 𝜌𝑒ℎ decays to 40% of its initial value." (p. 8)

**Internal evidence.** Ratios at 500 ps: 1.7/5.0 = 0.34 (Fig. 2d), 1.45/5.4 = 0.27 (Fig. 3a), 1.8/5.2 = 0.35 (Fig. 4a); reading uncertainty about 0.03.

**Literature.** None needed.

**Alternatives.** The broad maximum from 0.3 to 0.5 ns leaves latitude.

**Standard practice.** -

**Strongest reading.** rho_eh is about 30-40% of initial at the exciton maximum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, 3a, 4a
- **Would settle it:** Quote the value from the stated data set.
- **Summary:** At 0.5 ns rho_eh is about 27-35% of its initial value in the three figures, not 40%.

### D-03: Exciton maximum linear in fluence

**Check.** Maxima 2.7, 5.0, 9.1, 12.5 (1e16 cm^-3) give a log-log slope of 0.91, linear within reading and fluence uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** A log-log slope of 0.91 over a factor 5.6 in fluence.

### D-04: Superlinear expectation

**Claim (verbatim).** "In a simple bimolecular exciton formation picture with fluence independent rate coefficients, the exciton population would be expected to grow steeper than linearly with pump fluence" (p. 9)

**Internal evidence.** For X = K e^2 with n = e + X, dlnX/dln n = (2n/e)/(1 + 2X/e), which is 2 for X<<e, 1.33 at X = e and 1 for X>>e.

**Literature.** Elementary mass action.

**Alternatives.** Trapping and time dependence further change the slope.

**Standard practice.** -

**Strongest reading.** Superlinear, approaching 2 only at weak conversion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** A simulation of the model without the collision term.
- **Summary:** Holds only at weak conversion; at the roughly 50% conversion seen the expected slope is near 1.3 or lower.

### D-05: Model reproduces all traces

**Claim (verbatim).** "The model reproduces all the kinetic traces (solid curves, Fig. 3a)." (p. 10)

**Internal evidence.** Peak rho_X: data 2.7, model about 2.45 (9.4 uJ/cm^2) and 2.35 (Fig. 4a, 3 K).

**Literature.** None needed.

**Alternatives.** A missing process or wrong rate law could cause the systematic miss.

**Standard practice.** 'Fitted simultaneously' yet all four coefficients vary by fluence in Fig. 3c (P-7).

**Strongest reading.** The model captures the overall trends.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 4a
- **Would settle it:** Residuals and reduced chi-square; state which parameters were shared.
- **Summary:** The curves miss the exciton maxima by about 10-15%, well beyond the error bars.

### D-06: Fluence dependence of rate coefficients

**Check.** Fig. 3c: k_f falls from 9e-8 to 1.8e-8 cm^3/s; k_d, k_c, k_t vary by less than about 50% without a monotonic trend. The densities fitted are N/mu, so the coefficients for true densities are the fitted two-body ones divided by mu; the trend is unaffected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** Fig. 3c shows this as a fit result; correlations between coefficients are not reported.

### D-07: Screening suppresses formation

**Claim (verbatim).** "This reduction in 𝑘f at higher fluence (or a higher carrier density) is probably due to the carrier-induced Coulomb screening" (p. 10)

**Internal evidence.** No calculation or independent measure of screening is given.

**Literature.** None cited.

**Alternatives.** Carrier heating with fluence, spatial inhomogeneity or a wrong rate law.

**Standard practice.** -

**Strongest reading.** A hypothesis consistent with the trend.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10
- **Would settle it:** Compare k_f(n) with a screening calculation, or vary carrier temperature independently.
- **Summary:** Offered as likely but not tested; model misspecification or heating could also give a fluence-dependent coefficient.

### D-08: Collisions dominate early

**Check.** At 9.4 uJ/cm^2, k_c rho_eh = 2e-8 x 5.5e16 = 1.1e9 s^-1 against k_d = 0.5e9 s^-1; the ratio grows with fluence. The statement is model-internal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** Within the fitted model k_c rho_eh exceeds k_d at early delays.

### D-09: Trapping seen by transient absorption

**Check.** The main text shows no transient-absorption data.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6 (not supplied)
- **Would settle it:** Fig. S6.
- **Summary:** Transient-absorption data are only in Fig. S6.

### D-10: Exciton trapping negligible

**Check.** The constant is not reported anywhere in the material available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** The fitted value and its uncertainty.
- **Summary:** No value or comparison fit is shown.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-05, D-06
- Registry changes made in this phase: none
