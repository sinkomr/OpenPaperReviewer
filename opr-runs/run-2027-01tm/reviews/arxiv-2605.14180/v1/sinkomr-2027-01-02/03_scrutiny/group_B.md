# Phase 3: Group B, Magnetoresistance and Kohler scaling

### B-01: MR ratio reaches 2000% at 12 T

**Claim (verbatim).** "the transverse magnetoresistance (MR) reaches 2, 000 % at 12 T" (Abstract)

**Internal evidence.** Fig. 2(d) and Fig. 1(d) give about 2600 to 2700% for LK7 at 12 T, 2 K; Fig. 8(c) and p. 5 give 2640%.

**Literature.** Ref. [11] reports giant MR in the same compound [C-005].

**Alternatives.** Current jetting or contact geometry can inflate transverse MR in high-mobility crystals; contact geometry is not described (P-5). The claim rests on one crystal, which the paper states by naming nH.

**Standard practice.** No uncertainty is given; the margin over 2000% (about 30%) exceeds plausible reading error.

**Strongest reading.** Supported for the one crystal LK7.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** LK7 reaches about 2640% at 12 T in two figures.

### B-02: S9 MR nearly linear above 4 T

**Claim (verbatim).** "The MR of S9, which has the highest carrier density among the four samples, has a peak at 2.5 T and nearly linearly increases as a function of B above 4 T." (p. 5)

**Internal evidence.** Fig. 2(a), 2 K: the MR falls from the 2.7 T peak to a minimum at 5 T, so it does not increase over 4 to 5 T. Calculation from the curve digitized at 600 dpi (±3% MR): the local slope is about 21, 33, 40, 45, 52 and 55 %/T at 6, 7, 8, 9, 11 and 13 T. A fit of rho = d + f B^alpha gives alpha = 1.9 over 5.25-14 T, 1.8 over 6-14 T and 1.4 to 1.5 over 8-14 T.

**Literature.** No outside source is needed.

**Alternatives.** A Shubnikov-de Haas or other minimum near 5 T lifts the low end of the fit; restricting the window to 9-14 T still gives alpha = 1.4.

**Standard practice.** A linearity claim normally shows dMR/dB against B (P-9).

**Strongest reading.** S9 is super-linear everywhere above 5 T, approaching a weaker curvature (alpha about 1.3 to 1.5) above 10 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(a), p. 5
- **Would settle it:** A plot of dMR/dB against B for every sample.
- **Summary:** S9 has a minimum at 5 T and its slope more than doubles between 6 and 13 T.

### B-03: MR ratios of the four samples

**Check.** Digitized Fig. 2 at 12 T: S9 458, LU17 562, LM5 1268, LK7 2634 (±15 to ±40%), all matching.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Digitized values at 12 T agree with the text.

### B-04: LK7 downturn and Hall sign change

**Claim (verbatim).** "In the sample LK7 with the lowest nH , ρyx shows a sign change at 12 T, where a peak appears in the MR." (p. 6)

**Internal evidence.** Fig. 2(h): rho_yx crosses zero near 12.2 T at 2 and 5 K; Fig. 2(d): MR peaks near 12.5 T.

**Literature.** Ref. [26] reports field-induced crossovers in the quantum limit of this compound, for other field and current directions [C-006].

**Alternatives.** Admixture of rho_xx into rho_yx could move a zero crossing; antisymmetrization is not stated (P-18).

**Standard practice.** The observation is shown at three temperatures.

**Strongest reading.** Supported as an observation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both features are plainly visible at about 12 to 12.5 T.

### B-05: Kohler collapse at low field

**Check.** Fig. 3: points below B^2/rho^2 of about 10^4 overlap, with 10 and 20 K slightly above (Fig. 3 for LM5 only).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Curves from 2 to 10 K overlap at low B/rho(0), with small offsets at 10-20 K.

### B-06: B-squared scaling at low field

**Claim (verbatim).** "This linear behavior in a log-log plot indicates that the MR ratio scales with B2 at low fields." (p. 6)

**Internal evidence.** B^2 scaling requires slope 1 of log MR against log(B^2/rho^2). Calculation from points read in Fig. 3 (±0.1 in slope): from x = 85 (2.6%) to 1.4 x 10^3 (27%) the slope is 0.82, that is MR ~ B^1.6 (between pairs of the lowest points, x = 40 to 350, it is 0.75 to 0.95, that is B^1.5 to B^1.9); from 1.4 x 10^3 to 10^4 (61%) it is 0.43, MR ~ B^0.9.

**Literature.** No outside source is needed.

**Alternatives.** A B^2 regime could exist below the lowest plotted field; it is not shown.

**Standard practice.** The exponent should be fitted and quoted (P-3, P-13).

**Strongest reading.** The curves collapse (Kohler); the exponent approaches 2 only at the lowest plotted fields and stays below it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** A fitted low-field exponent with its range.
- **Summary:** A straight line on log-log axes does not imply B^2, and Fig. 3 gives B^1.5 to B^1.9 at the lowest fields, falling to about B^0.9.

### B-07: Kohler breakdown and relaxation time

**Claim (verbatim).** "This breakdown of Kohler’s rule indicates that the magnetotransport under high magnetic fields cannot be described by a single relaxation time in a semiclassical picture, as suggested by the emergence of SdH oscillations" (p. 6)

**Internal evidence.** Fig. 3 curves separate at high field, where oscillations and the quantum limit occur.

**Literature.** No outside source opened for the rule.

**Alternatives.** Temperature dependence of carrier densities, a second carrier, or Landau quantization each break Kohler scaling without a second relaxation time; the LK7 rho_yx sign change (Fig. 2h) shows a second carrier type matters.

**Standard practice.** Separating these needs a multi-carrier analysis (P-21).

**Strongest reading.** A single-band semiclassical model does not describe the high-field data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3
- **Would settle it:** Two-carrier analysis of the temperature dependence.
- **Summary:** The semiclassical picture fails in the quantized regime, but breakdown alone does not single out multiple relaxation times.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04
- Registry changes made in this phase: none
