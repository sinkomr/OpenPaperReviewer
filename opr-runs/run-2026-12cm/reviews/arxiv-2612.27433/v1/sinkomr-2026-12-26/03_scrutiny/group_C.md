# Phase 3: Group C: Diffraction observations

### C-01: p-Au intensity decay

**Check.** Fig. 2c and Table 1: dense points from 0 to 6 ps, asymptote -0.19±0.01; tau = 2.0±0.2 ps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The fit follows the data shown.

### C-02: p-Au decay is Debye-Waller

**Claim (verbatim).** "as a result of the rapid average temperature increase of the sample (Debye-Waller effect [9, 36])" (p. 5)

**Internal evidence.** Intensity loss of 19 % is attributed to Debye-Waller heating. By the paper's own region estimate about 45 % of the probe is on fully melted gold, which alone would remove more than the whole observed loss (see B-01).

**Literature.** [9] was not opened. The abstract of [36] ties the Bragg amplitude change it measured to melting [C-008].

**Alternatives.** Melting of part of the probed area; heating of the solid part.

**Standard practice.** P-11.

**Strongest reading.** Both heating and partial melting can contribute; their split is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; SI Table 5
- **Would settle it:** Separate the two from the Bragg-order dependence of the loss (Debye-Waller scales with q^2; melting does not).
- **Summary:** The data do not separate Debye-Waller loss from the melting the paper itself says is present.

### C-03: c-Au intensity oscillates

**Claim (verbatim).** "a distinct oscillating behavior emerges across this exponential trend, which is apparently absent in the p-Au sample." (p. 5, Fig. 2f)

**Internal evidence.** Fig. 2f intensity points dip, recover and dip again. I refitted the 17 marker centres from the vector graphics: an exponential baseline alone leaves a residual sum of squares of 0.054; with a damped sinusoid the best period is 7.3 ps with 0.0023. SI Tables 1-2 give chi2 0.6-0.8 against 2-22 for four peaks.

**Literature.** Breathing-mode modulation of single-crystal Bragg intensity is known [C-002].

**Alternatives.** Shot-to-shot scatter across sample positions (fit errors, not repeat scans, are plotted); sparse sampling after 10 ps (4-10 ps gaps). Neither removes the first recovery near 5-6 ps, seen with several points.

**Standard practice.** P-10, P-13. A repeated delay scan would be normal.

**Strongest reading.** The c-Au Bragg intensity is modulated on a timescale of about 7-8 ps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f; SI Tables 1-2
- **Summary:** A free refit of the plotted points also strongly prefers an oscillation near 7-8 ps.

### C-04: width and intensity, same period, opposite phase

**Claim (verbatim).** "both intensity and width change with the same period, exhibiting opposite phases." (p. 5)

**Internal evidence.** The fit imposes a common frequency and phases of -pi and 0 (p. 15). In my free refit the intensity phase is about -170 degrees, but the width points alone do not select a period (near-equal residuals at 2.5, 8 and 9.5 ps). At 14 and 26 ps width and intensity move oppositely.

**Literature.** none needed.

**Alternatives.** A common instrumental or geometric modulation would give the same anticorrelation.

**Standard practice.** P-6: phases and frequency should be free, with uncertainties.

**Strongest reading.** Width tends to be high where intensity is low; a shared period is assumed, not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 15, Eqs. 2c-2d, Fig. 2f
- **Would settle it:** Fit width alone with free frequency and phase, on repeated scans.
- **Summary:** Common period and opposite phase are built into the fit; width alone does not fix the period.

### C-05: period 7.6±0.1 ps

**Check.** nu = 0.82±0.01 rad/ps gives T = 2π/nu = 7.66 ps (±0.09). The other c-Au peaks give 0.81, 0.86±0.01 and 0.87±0.03 (7.2-7.8 ps); 0.86±0.01 differs from 0.82±0.01 by about 2.8 combined standard errors, against 'within uncertainty' (SI p. 1). My free fit gives 7.3 ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Table 1
- **Would settle it:** Quote the spread across peaks and repeat scans.
- **Summary:** The period is about 7.2-7.8 ps; ±0.1 ps understates the spread.

### C-06: period fits 13 nm breathing

**Claim (verbatim).** "This value is consistent with the expected FEL-induced breathing mode of a single crystal of gold with an average thickness of approximately 13 nm." (p. 5)

**Internal evidence.** 2 x 13 nm / 3390 m/s = 7.67 ps. But 3390 m/s is the cold-solid value and 13 nm is below the nominal 15 nm, while heating expands the film. The paper's coexistence-regime velocity (2990 m/s, SI Table 7) gives 8.7 ps (simulated: 9.0 ps) even for 13 nm after excitation; scaling its 20 to 22.5 nm expansion to a 15 nm film gives d ≈ 16.9 nm and T ≈ 11 ps.

**Literature.** Velocity from [31] not confirmed [C-007].

**Alternatives.** Breathing of weakly excited, essentially cold solid; a film thinner than nominal (tolerance not stated).

**Standard practice.** P-2: thickness should be measured.

**Strongest reading.** The period is consistent with a breathing mode of a solid film of about 13 nm, not with the paper’s own coexistence-regime estimate for a 15 nm foil.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; SI Tables 6-7
- **Would settle it:** Measure the foil thickness and the period as a function of fluence.
- **Summary:** Matches a cold 13 nm film, not the paper's coexistence-regime estimate for a 15 nm foil.

### C-07: scattering angle unchanged

**Check.** Fig. 2c,f plot 2θ x10; points lie within about ±0.04, i.e. ±0.4 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted angle changes stay below 0.5 %.

### C-08: liquid S(q) oscillates in antiphase

**Claim (verbatim).** "the integrated intensity of this liquid-phase S(q) peak oscillates at the same frequency as that of the (3̄11̄) Bragg peak (T ≃ 7.6 ps), but in anti-phase." (p. 6, Fig. 3i)

**Internal evidence.** Fig. 3i integrals: 0.82 (10 ps), 0.48 (14), 0.76 (17), 0.52 (21 ps). The fit fixes frequency and t0 from the Bragg data (p. 16). A free fit of the 16 points gives 7.0 ps and antiphase. The difference profiles (Fig. 3e-h) have noise comparable with the peak height, and pre-pump points sit at 0.03-0.07 rather than zero.

**Literature.** The liquid ring at 2-3 Å-1 is as in Mo et al. [C-003].

**Alternatives.** Noise in a positive-definite Gaussian area; background change after masking Bragg spots.

**Standard practice.** P-6, P-10.

**Strongest reading.** The plotted diffuse-scattering integral varies roughly in antiphase with the Bragg intensity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3i; p. 16
- **Would settle it:** Repeat scans with a background-model robustness test.
- **Summary:** Antiphase is visible and a free fit agrees roughly; frequency was fixed in the paper's fit and noise is large.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-08
- Registry changes made in this phase: none
