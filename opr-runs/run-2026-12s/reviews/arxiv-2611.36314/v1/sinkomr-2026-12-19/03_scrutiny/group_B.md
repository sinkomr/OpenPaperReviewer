# Phase 3: Group B, Concentration-response data

### B-01: Sublinear power-law response

**Claim (verbatim).** "Changes in linear transmission magnitude followed sublinear power laws." (Abstract; Sec. III.A, Fig. 3)

**Internal evidence.** Fig. 3 shows six concentrations (five for ZIF-8 methanol, Q-3) per data set on log-log axes with straight lines. From the upscaled panel, each of the four data sets increases monotonically with C over 0.5 to 20 ppm, and the log-log slope of each is below 1 (0.06 to 0.26). My least-squares fit of ln R against ln C to values read off the plot (±0.002 absolute) gives beta = 0.256 ± 0.005, 0.092 ± 0.011, 0.058 ± 0.006 and 0.143 ± 0.012 (SE, 5 or 6 points), which reproduces Table I (0.25, 0.090, 0.058, 0.15) within these errors. Residuals are within ±4% for three sets and form a pattern for core-shell acetone (about -3, +1, +1, +5, +2, -5% from 0.5 to 20 ppm), i.e. the points curve over relative to a straight line on log-log axes, as a saturating response would. Error bars are shown on some points only and are not defined.

**Literature.** [C-004] reports a linear mass-based SAW response of ZIF-8 to CO2 and CH4 in vol-% units; a sublinear response in ppm VOC is not in conflict with it (different analyte and range).

**Alternatives.** An additive offset (drift, rectification by the absolute value in Eq. 1) added to a smaller true response also gives sublinear curves; see B-03 for the sensitivity. A saturating or kinetically limited response gives the same shape.

**Strongest reading.** The responses rise monotonically and sublinearly with concentration, and a power law is an adequate empirical description over 0.5 to 20 ppm for these two devices.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Table I
- **Summary:** all four curves rise sublinearly and refits of the plotted points reproduce Table I; the power-law form is empirical.

### B-02: Fitted exponent values

**Check.** The values reproduce from the plotted points within error (0.256 ± 0.005 against 0.254; 0.092 ± 0.011 against 0.089; 0.058 ± 0.006 against 0.058; 0.143 ± 0.012 against 0.145, SE, read-off error excluded). Abstract and conclusion use 0.254, 0.058, 0.089, 0.145; Table I and Sec. III.A use 0.25, 0.058, 0.090, 0.15: the differences are rounding (0.145 to 0.15), not disagreement. The values are quoted to three figures without any uncertainty; the regression SE alone (0.005 to 0.012) and the 95% interval from 4 or 3 degrees of freedom (±0.015 to ±0.034) show that the third figure is not significant. Device-to-device variation is not included in any of these.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the fitted values reproduce from Fig. 3, but carry three figures and no uncertainty; the true error is at least ±0.01 to ±0.03.

### B-03: The shell reverses the exponent ordering

**Claim (verbatim).** "Introducing the Co-based ZIF-67 shell reverses this relationship: the methanol exponent decreases from 0.25 to 0.090, whereas the acetone exponent increases from 0.058 to 0.15." (Sec. III.A, p. 3)

**Internal evidence.** The numbers are right (B-02): on ZIF-8, beta(methanol) - beta(acetone) = 0.198 ± 0.008 (SE); on the core-shell device the order is opposite, by -0.051 ± 0.016. Within the data of these two devices the ordering reversal is clear. The paper does not state how many devices or exposure cycles stand behind each curve, nor what the error bars are, so the difference between coatings cannot be separated from the difference between the two devices. The comparison is between separate devices (Sec. II.B): the paper does not report the coating mass on each, the distance of each device's operating point from its S21 minimum, or the ZIF-8 spectrum (Q-8, Q-10). The amplitude of the response depends on all of these, and the exponent depends on them if transduction is nonlinear.

**Sensitivity of the exponent to a concentration-independent offset (calculation, my assumption).** The responses are small: 0.06 to 0.17% of |S21|, i.e. 0.005 to 0.015 dB. The paper gives no baseline noise or drift, and Eq. 1 takes an absolute value, which makes noise add to R rather than average out. If R = true signal + b, with b a concentration-independent offset, refitted exponents (read values, 6 points; 5 for ZIF-8 methanol) are:

| b (% of |S21|) | ZIF-8 methanol | core-shell methanol | ZIF-8 acetone | core-shell acetone |
|---|---|---|---|---|
| 0 (as published) | 0.256 | 0.092 | 0.058 | 0.143 |
| 0.02 (0.0017 dB) | 0.339 | 0.117 | 0.083 | 0.169 |
| 0.04 (0.0035 dB) | 0.523 | 0.162 | 0.151 | 0.207 |
| 0.05 (0.0043 dB) | 0.786 | 0.200 | 0.258 | 0.233 |

The offset values are my own choice; the paper does not say whether one exists. Result: the ordering (methanol over acetone on ZIF-8, acetone over methanol on the core-shell device) survives a common offset up to 0.05%, but the exponent values do not: an offset of 0.04% moves ZIF-8 acetone from 0.058 to 0.151, nearly the published core-shell value of 0.143. So the reversal in ordering is more robust than the exponents themselves, and a different offset for each device would change the picture. This is why a blank N2 switch and a bare-device exposure (P-6) matter here.

**Literature.** None needed for the observation. [C-001] (Matavž et al.) shows that ZIF-8 sensors can differ widely between molecules in diffusion rates, which is a route to concentration-independent offsets in fixed-time responses and to kinetic limitation; the paper does not address timing.

**Alternatives.** Device-to-device variation in coating mass, film thickness and operating point; batch variation of the coatings; noise and drift offsets; non-equilibrium (kinetic) readings at a fixed exposure time; a true concentration axis that differs from nominal (A-04).

**Standard practice.** At least three devices per coating from independent batches, exposure repeats with error bars defined, a bare-device control and a blank (P-6, P-20, P-26). None is reported.

**Strongest reading.** On the two devices measured, the exponent ordering for methanol and acetone is opposite between the ZIF-8-coated and the ZIF-8@ZIF-67-coated device, with differences far larger than the within-run fit error, and the ordering survives a common offset. That the shell is responsible, and that the exponent values are material properties, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none (judged on its own evidence)
- **Basis:** paper: Fig. 3, Table I, Sec. II.B-C, Eq. 1
- **Would settle it:** at least three independently coated devices per coating with repeat exposures, defined error bars, a bare-device exposure and an N2-to-N2 blank, with the fits repeated.
- **Summary:** the ordering reversal appears on the two devices measured and survives a common offset; attribution to the shell and the exponent values lack replicates and controls.

### B-04: Crossover of the methanol responses at about 4.3 ppm

**Claim (verbatim).** "the core–shell methanol response is higher at low concentrations but becomes smaller than that of ZIF-8 above approximately 4.3 ppm." (Sec. III.A, p. 3)

**Check.** Equating the two Table I power laws gives C = (0.083/0.066)^(1/(0.25-0.09)) = 4.19 ppm; with the abstract exponents 4.01 ppm. Read from Fig. 3, the core-shell value is higher at 0.5 and 1 ppm (0.079 and 0.085 against 0.055 and 0.063), lower at 5 ppm (0.092 against 0.098), and the ZIF-8 methanol marker at 2 ppm is missing, so the data bracket the crossing between 1 and 5 ppm only. The crossing C = (A2/A1)^(1/(beta1-beta2)) is sensitive to the exponent difference: the regression SE of 0.012 on beta1 - beta2 alone gives about ±11%, and ±0.02 gives about ±18%, so "approximately 4.3" and the 4.0 to 4.2 from the stated parameters agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the crossing computes to 4.0 to 4.2 ppm from the paper's fits, consistent with about 4.3 within fit uncertainty.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (E-01, E-04), B-02 (C-02), B-03 (C-03, D-02, E-03, F-01)
- Registry changes made in this phase: none
