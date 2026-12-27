# Group C

### C-01: sech² fit

**Claim (verbatim).** "We therefore fitted the transient emission pulses with a sech2 function." (p. 4, Fig. 2a)

**Internal evidence.** Fig. 2a: one trace with a fit peaking about 2 ps after the data maximum, falling below the data on the trailing side and above it on the early side; the later maxima are excluded. t_D in Fig. 2d (4.2 ps) against a fitted peak near 113 ps implies a time origin near 109 ps that is not explained.

**Literature.** The paper cites its Refs. 2, 3 and 20 for the sech² profile; that the mean-field SF pulse has this shape is standard theory (recollection).

**Alternatives.** A short ASE pulse can be fitted by sech² or a Gaussian equally well.

**Standard practice.** State fit window, baseline, instrument response, time origin and compare another line shape (P-8, P-9).

**Strongest reading.** A sech² curve describes the core of the main pulse approximately.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Would settle it:** Residuals, fit window and time origin, with an alternative line shape.
- **Summary:** The fit is approximate and its time origin is undisclosed.

### C-02: linear integrated intensity

**Claim (verbatim).** "the integrated intensity remains nearly linear, following I_int ∝ F^1.02. This behavior indicates no obvious excitation-dependent nonradiative loss." (p. 5)

**Internal evidence.** No plot or uncertainty. Integrating the Fig. 1d traces gives an exponent of about 1.04 between 7.06 and 42.36×10³, agreeing with 1.02. It does not agree with Fig. 2: for a sech² pulse the area is 2 I_peak τ_R, and the Fig. 2b,c values between 12.3 and 42.3×10³ (4100×19.7 ps to 5.2×10⁴×12.3 ps) give an exponent near 1.7.

**Literature.** Not applicable.

**Alternatives.** The integrated value may include slow emission outside the fitted pulse, but in the traces the main pulse holds most of the area.

**Standard practice.** Plot I_int with the fit (P-14, P-15).

**Strongest reading.** Total emission in the Fig. 1d traces rises about linearly with fluence; this conflicts with the Fig. 2 parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1d, 2b, 2c
- **Would settle it:** A plot of integrated intensity and fitted pulse area against fluence.
- **Summary:** Agrees with Fig. 1d but not with the product of fitted height and width.

### C-03: fitted width decreases

**Check.** Fig. 2b falls from 19.7 ± 0.3 to 12.3 ± 0.1 ps between 12.4 and 42.3×10³ µJ cm⁻².

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Read from the figure.

### C-04: near 1/N scaling

**Claim (verbatim).** "showing the near 1/N scaling expected for SF cooperative emission" (p. 5, Fig. 2b)

**Internal evidence.** Between 12.4 and 42.3×10³ µJ cm⁻² (3.41-fold) τ_R falls from 19.7 to 12.3 ps (1.60-fold). Exponent: ln 1.60 / ln 3.41 = 0.47/1.227 = 0.38. A 1/N law would give 19.7/3.41 = 5.8 ps at the top fluence. Reading uncertainty about ±0.02 in the exponent.

**Literature.** Kobiyama et al. [C-001] state τ_R ∝ 1/N; Jho et al. [C-005] give N^-1/2 for planar quantum wells. The data match neither exactly; -0.38 is nearer the latter.

**Alternatives.** Excited-state number may not be proportional to fluence at these fluences (absorption saturation), which would also void the other scaling fits.

**Standard practice.** Fit the exponent and quote its uncertainty (P-20).

**Strongest reading.** τ_R falls roughly as F^-0.4.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** An explicit power-law fit, with the excitation-number calibration.
- **Summary:** The plotted widths follow about F^-0.38, not 1/F.

### C-05: nearly quadratic peak intensity

**Claim (verbatim).** "With increasing excitation fluence, the peak emission intensity shows a nearly quadratic increase" (Abstract; p. 5, Fig. 2c)

**Internal evidence.** Fig. 2c: about 780 at 5.3×10³ to 5.2×10⁴ at 42.3×10³, exponent ln 67 / ln 8 = 2.0, consistent with 2.06. But Fig. 1d shows 4.3×10³ for the trace the text places at 7.06×10³, while Fig. 2c shows about 1600 ± 300 there, a factor 2.7; the two Fig. 1d peaks give an exponent of ln 12.2 / ln 6 = 1.40. The 42.36×10³ values agree. No uncertainty on 2.06 and no raw values for other fluences.

**Literature.** A superlinear peak with exponent near or above 2 also occurs for ASE near threshold (Kobiyama reports >2 for ASE [C-001]).

**Alternatives.** ASE onset or gain switching; narrowing of a pulse of linearly growing area. Neither is excluded.

**Standard practice.** Reconcile the two figures, give the fit uncertainty and range (P-4, P-14).

**Strongest reading.** The Fig. 2c points rise about quadratically; the raw traces shown disagree at the lower fluence, and the exponent does not by itself identify SF.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; paper: Fig. 2c; C-001
- **Would settle it:** Raw traces for all Fig. 2 fluences on one intensity scale.
- **Summary:** Fig. 2c gives about 2, but disagrees with the Fig. 1d trace by a factor of 2.7.

### C-06: buildup time and ln N / N

**Claim (verbatim).** "tb rapidly decreases from about 31 to 6 ps and follows the ln N /N scaling expected for SF buildup dynamics" (p. 5, Fig. 2d)

**Internal evidence.** Fig. 2d plots 31 ps at 3.5×10³ to 4.2 ps (not 6) at 42.6×10³; 6 ps is close to the dashed curve's end. The curve misses most points between 10⁴ and 3.5×10⁴ by several error bars. Over the whole range t_D falls about 7-fold for a 12-fold fluence rise (exponent about -0.8), which by itself is compatible with a ln N / N trend; the misfit is in the individual points. The time origin of t_D is not stated: a pulse with τ_R = 12 ps centred 4.2 ps after excitation would largely overlap the excitation, and Fig. 2a puts its centre near 113 ps on the time axis. A scaling law for a delay depends on that origin. Fig. 2d gives t_D = 20.2 ps at 7.06×10³ and 4.2 ps at 42.36×10³ (difference 16 ps), against a peak shift of about 9 ps in Fig. 1d. Taken at face value, t_D at high fluence (4–12 ps) is below τ_R (12–15 ps).

**Literature.** In the standard SF picture the delay is about τ_R times a logarithm of N and exceeds the burst duration [C-001, C-005 give the delay as following mutual-coherence buildup; the τ_D ≫ τ_R ordering is standard theory, recollection].

**Alternatives.** A pulse following an ASE threshold also arrives earlier at higher pumping.

**Standard practice.** State the fitted form, parameters and goodness of fit, with error bars that match the scatter (P-16).

**Strongest reading.** The fitted delay decreases with fluence, roughly as a ln N / N trend would; that it follows that law is not demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; paper: Fig. 1d; paper: Fig. 2b
- **Would settle it:** The fit function, parameters and chi-squared, and a common time-zero reference.
- **Summary:** Delay falls with fluence, but the scaling fit is poor and figures disagree.

### C-07: delay and width decrease

**Check.** Both trends are visible in the raw traces (peak earlier by about 9 ps, width 37 to 21 ps) and in the fits (Figs. 2b, 2d). The statement is only of direction; magnitudes and scaling are judged in C-04 and C-06.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; paper: Figs. 2b, 2d
- **Summary:** Direction of both trends is shown.

### C-08: scalings as evidence for SF

**Claim (verbatim).** "Together with the delayed pulses and Burnham–Chiao ringing observed in Fig. 1, these findings provide further evidence for SF in the SQWs." (p. 6)

**Internal evidence.** The three scalings do not form one consistent set: peak ∝ F^2 (Fig. 2c), width ∝ F^-0.38 (Fig. 2b), a delay with an unstated origin that at face value is shorter than the width at high fluence (Figs. 2b,d), and integrated output linear. An ideal SF burst with N emitters has peak ∝ N², width ∝ 1/N and area ∝ N; here peak × width ∝ F^1.7.

**Literature.** Jho et al. [C-005] identify SF in quantum wells by collimated, randomly directed emission and linewidth, delay and density scaling, and separate it from ASE using them.

**Alternatives.** ASE and gain switching also give delayed short pulses that shorten and advance with pumping, and ringing [C-001].

**Standard practice.** Coherence, directionality, shot-to-shot direction or delay fluctuations (P-21).

**Strongest reading.** The pulses shorten, advance and grow superlinearly, which is shared by SF and ASE.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-09
- **Basis:** paper: Fig. 2; C-001; C-005
- **Would settle it:** A measurement that differs between SF and ASE (first-order coherence, emission pattern, delay statistics).
- **Summary:** The scalings are mutually inconsistent with ideal SF and not specific to it.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05, C-06, C-08
- Registry changes made in this phase: none
