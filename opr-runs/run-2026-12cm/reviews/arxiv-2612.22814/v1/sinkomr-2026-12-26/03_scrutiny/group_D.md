# Group D: Five-site array

### D-01: two interior sites improve the curvature fit

**Claim (verbatim).** "Next, we use five interferometers over the same 2 mm span and find that the two additional interior measurements improve the precision of the curvature fit." (Abstract)

**Internal evidence.** Fig. 4d: 90 → 43 mrad for one 28-shot record. The points of Fig. 4b are vector marks in the PDF; this review extracted them and refitted them with the paper's likelihood. The refit gives residuals of 23, 92, 66 mrad and a fitted departure of 77 mrad, as printed, and bootstrap widths (half the 16–84 % range, each resample fitted from several starting phases) of 90 mrad for sites 1, 3, 5 and 42 mrad for five sites. The gain in this record therefore reproduces (standard deviations: 115 and 47). The sites-1,3,5 point estimate is not unique: the likelihood has two optima, D ≈ +50 mrad (higher by 1.1 log units at a 2 % noise floor) and D ≈ −1 mrad; with a 1 % floor the best value is −9 mrad with +55 nearly as likely, and with 3 % it is +38 mrad.

**Literature.** None needed.

**Alternatives.** A record-specific draw: a Monte Carlo made for this review with the paper's likelihood (fringe parameters and noise fitted to Fig. 4b, 28 shots) gives a ratio of true spreads of 2.3 for uniformly spread common phases and 1.3 for the common phases of this record, with a wide record-to-record spread of the bootstrap ratio (uniform phases: 16–84 % about 1.5 to 4). The observed ratio of about 2 is therefore not unusual; its size depends on the common phases sampled. Cross-talk between neighbouring outputs (A-04) is not excluded, and the simulation assumes there is none.

**Standard practice.** One record at one of four drive settings; the others are in the Supplementary Information, not supplied (P-9). How 18.36 G/cm was chosen is not said. The fit imposes a quadratic profile, so the gain is for that model.

**Strongest reading.** In this 28-shot record, under a quadratic profile, adding the two sites roughly halved the resampled error. The body says the gain "depends on the operating conditions" (p. 7) and the discussion says that at larger site counts it depends on atom number, contrast and phase sharing (p. 9); the abstract states it without condition. The qualitative statement is supported for this record; what is missing is evidence beyond one setting and a demonstration that the five sites are cleanly detected.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, 4d; p. 7
- **Would settle it:** The same paired comparison for all settings and for repeated records, with the output regions of interest shown.
- **Summary:** The gain reproduces for one record; it is not shown for other settings or records, and it rests on an undescribed five-site detection.

### D-02: 90 to 43 mrad

**Check.** Refit: 90 and 42 mrad (robust width). The statement is about this record and agrees. It inherits the open detection question (A-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reproduced from the plotted points.

### D-03: five-site fitted curvature

**Claim (verbatim).** "The five-site fit gives a midpoint departure of 77 mrad, corresponding to a fitted phase curvature of −0.15 ± 0.09 rad mm−2 (Fig. 4c)." (p. 7)

**Internal evidence.** −2 × 0.077 rad / (1 mm)² = −0.154; 2 × 0.043 = 0.086. Refit reproduces 77 mrad (an unweighted fit gives 71). The sites-1,3,5 analysis of the same shots, whose value the paper does not print, gives a bimodal D (about 0 or +50 mrad, depending on the optimum and the noise floor) with a width of about 90 to 115 mrad.

**Literature.** None.

**Alternatives.** The value is 1.7σ from zero. No coil-model value is given at this setting; its sign is opposite to the trend of the Fig. 3d model (which makes D more negative with β), which may only reflect low precision or extrapolation.

**Standard practice.** Report both subset values and the model prediction (P-8).

**Strongest reading.** The fit value as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** Reproduced; it is not significantly different from zero.

### D-04: why the gain occurs

**Check.** More fringes constrain each shot's common phase and interior positions add leverage on a quadratic term; the review's Monte Carlo gives a ratio of true spreads above one (1.3 to 2.3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both mechanisms follow from the estimator.

### D-05: dependence on operating conditions

**Claim (verbatim).** "The precision gain depends on the operating conditions." (p. 7)

**Internal evidence.** The comparison over four settings is in the Supplementary Information, not supplied.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Show the comparison (P-9).

**Strongest reading.** Plausible; not shown in the material available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** The Supplementary Information.
- **Summary:** The supporting comparison is in unsupplied material.

### D-06: calibration transfers to the five-site record

**Check.** Scaling the nominal slope of C-01 by (18.36/4.32)² × (3/10)² = 1.63 and the measured-to-nominal factor 0.90 gives 2.32 rad/mm, or 1.16 rad per 0.5 mm. The refit steps are 1.26, 1.31, 1.21, 1.17 rad (2.48 rad/mm), within 7 %. The fitted model itself is in unsupplied material.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Simple β²T² scaling reproduces the five-site slope to about 7 %.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: the registry's "Shorter spacing…" remark was not registered separately (textbook d² scaling)
