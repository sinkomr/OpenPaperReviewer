# Group C: Two-component model and fit

"Refit" means this review's least-squares fit of Eqs. (2) and (5) to the points of Fig. 3 extracted from the PDF vector graphics, using the plotted error bars, resonator frequencies inferred from the colour map (assumed linear over 4.2-6.3 GHz), and a tanh approximation to the BCS gap (methods, Topic 3).

### C-01: effective Tc of 2.4 K

**Claim (verbatim).** "A conventional single-phase Mattis–Bardeen description yields an effective critical temperature of 2.4 ± 0.2 K, approximately a factor of four below the value obtained from transport measurements." (abstract)

**Internal evidence.** No separate single-phase fit is shown; with the bcc term omitted, Eq. (2) is a single-gap Mattis-Bardeen fit with a free Tc, so the number is Tc2nd. The quoted ±0.2 K depends on the plotted error bars, which are exactly 8% of Qi on every point, an assigned value the paper does not explain. Refit: 2.48 K (delta chi-square 1: 2.30-2.66 K), chi-square 136 for 165 points, which reproduces the value. 9.0/2.4 = 3.75.

**Literature.** Eqs. (G1), (G2) are the usual low-temperature forms (from background knowledge; not checked against Ref. [34]).

**Alternatives.** Al bond quasiparticles (Tc about 1.2 K): the -542 MPa loss data disfavour 1.2 K.

**Standard practice.** P-3: uncertainty from a likelihood profile, stated. P-10: see C-03 for which data determine it.

**Strongest reading.** As written, for a fit to the loss data.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV.C, Fig. 3
- **Summary:** An independent refit of the plotted loss data gives 2.5 K, consistent with 2.4 ± 0.2 K.

### C-02: a uniform gap reduction is excluded by transport

**Check.** A film whose gap is everywhere reduced to Tc 2.4 K could not show a 9.0 K resistive transition. Transport was on companion films, but resonator operation is consistent with the same conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A 9 K transition rules out a uniform 2.4 K film.

### C-03: one Tc2nd captures loss and frequency across all films

**Claim (verbatim).** "A single fixed value of Tc2nd is sufficient to capture temperature-dependent losses and frequency shifts across the entire sample set over the explored temperature range" (Sec. IV.C)

**Internal evidence.** Losses: a common value fits (refit chi-square 136/165). But the value is set by one film. Refit per film: -542 MPa 2.50 K (2.34-2.68); -737 MPa 1.28 K (1.16-2.12; up to 4.1 K at delta chi-square 4); -371, -56 and +100 MPa prefer 1.4-1.5 K and are unconstrained over 1-6 K at delta chi-square 4; all films except -542 give 1.30 K. Removing the quasiparticle term raises chi-square by 769 for -542, 30 for -737 and 2-5 for the others. A common 2.4 K is therefore tolerated by four films, not tested by them; the paper itself says the weak films' contribution is small (Sec. IV.C). Frequencies: with one amplitude per film at 2.4 K, chi-square is 1475 for 28 points (-737) and 400 for 44 (-542), against 0.4/27, 9/36 and 53/30 for the others. For -542 this is visible in Fig. 3: at 1 K the points spread from about -7.7 to -13.3 ppm while the curves nearly coincide; one amplitude per resonator gives 36/44 (amplitudes spread by a factor 1.6, rising with frequency). For -737 most of the excess is one resonator, offset by about -2.7 ppm already at 200 mK (1256 for its 9 points); the other two give 209 for 19 with a shared amplitude.

**Error bars.** The plotted bars are exactly 8% of Qi, and the larger of 0.1 ppm and 5% of the shift: assigned values that the paper does not explain. Chi-square values and intervals are therefore indicative only.

**Alternatives.** A distribution of participation (or of gap) across each chip would produce the resonator spread. The -737 offset may be a measurement step.

**Standard practice.** P-10, P-22: no goodness of fit, per-film Tc or residuals are reported.

**Strongest reading.** A Tc near 2.5 K fits the -542 MPa loss data (and, with per-resonator amplitudes, its shifts) and is within two sigma of the other films' loss data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Eqs. (2), (5)
- **Would settle it:** Per-film and per-resonator Tc fits with residuals, from the raw data with measured uncertainties.
- **Summary:** The common 2.4 K is determined by one film; shared amplitudes do not reproduce the compressive films' frequency shifts.

### C-04: the reactive amplitudes of Fig. 4b

**Claim (verbatim).** "Effective kinetic-inductance amplitude Bs2nd extracted from the frequency-shift fits using the loss-derived value of Tc2nd ." (Fig. 4 caption)

**Internal evidence.** The solid curves of Fig. 3 were fitted with Eqs. (5) and (7) at Tc2nd = 2.4 K, extracting them twice independently. With a tanh gap interpolation they are matched to 0.06 ppm rms or better and require B = 4.3e-4, 3.65e-4, 1.33e-5, 1.6e-5, 2.2e-5 (-737 to +100 MPa). Fig. 4b reads 2.0e-4, 1.7e-4, 5.9e-6, 7.2e-6, 9.7e-6, smaller by 2.15-2.3, more than its error bars. A numerically solved BCS gap makes the factor 2.5-2.7, a constant gap 4.4-4.9. The result hardly depends on the assumed resonator frequency. For a non-negative TLS amplitude the TLS term is positive at 1 K, so it cannot absorb the difference: with Fig. 4b's value the -737 MPa curve would reach under half its shift at 1 K.

**Likely explanation.** If the fit code omitted the 1/2 of Eq. (7) throughout, its amplitudes would be half of those defined by the paper (2.15e-4 and 1.8e-4 for the compressive films), within the Fig. 4b bars. The curves would be right and Eq. (7), or Fig. 4b's scale, wrong. The code is not available to check.

**Literature.** Loss and fractional shift carry the same participation factor [C-001].

**Alternatives.** The curve shapes are matched even better (0.02 ppm or less) with a tanh gap and Tc near 2.6 K, which would enlarge the factor; the gap interpolation is not stated, so this is not treated as a finding.

**Standard practice.** P-16.

**Strongest reading.** The relative stress pattern of Fig. 4b stands; its absolute values are not those that go with Eqs. (5), (7) and the curves of Fig. 3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3 curves, Fig. 4b, Eqs. (5), (7)
- **Would settle it:** The fit code or a table of fitted amplitudes.
- **Summary:** Fig. 3's curves need amplitudes at least 2.1 times those plotted in Fig. 4b at the stated 2.4 K.

### C-05: both amplitudes increase with compressive stress

**Claim (verbatim).** "Both amplitudes increase strongly as the stress becomes more compressive, consistent with a greater contribution from the secondary component." (Fig. 4 caption)

**Internal evidence.** Fig. 4: A is 6.0e-4 and 2.3e-4 for -737 and -542 MPa and about 2-4e-6 for the rest; B is 2.0e-4 and 1.7e-4 against 6-10e-6. That is a step between -400 and -542 MPa, not a graded increase: among the three weak films B falls as stress becomes more compressive. Their loss amplitudes are not measured: at A = 3e-6 the predicted quasiparticle loss at 0.9 K is about 1.1e-8, at or below the plotted error on 1/Qi (about 1-5e-8, an assigned 8%; the actual scatter is smaller). Refit: 4.4 ± 2.3, 4.8 ± 3.4, 6.7 ± 3.1 (e-6). The paper does describe a threshold near -500 MPa for the raw response (Sec. III). The Fig. 4 bars reflect only the Tc2nd range (caption), not the statistical uncertainty.

**Literature.** Not needed.

**Alternatives.** As B-02 (recipe confounding, one chip each).

**Standard practice.** P-4, P-20: statistical uncertainties on the amplitudes are missing.

**Strongest reading.** The two most compressive films have amplitudes one to two orders of magnitude above the other three, whose values are at most of order 1e-5.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4
- **Would settle it:** Intermediate stresses between -400 and -700 MPa with replicate chips, and full uncertainties on A and B.
- **Summary:** The data show a step between two films and three, with the three weak values poorly constrained.

### C-06: similar stress dependence of A and B

**Claim (verbatim).** "the similar stress dependence of the dissipative and reactive amplitudes strengthens the interpretation that compressive stress increases the effective microwave contribution of the secondary low-gap component." (Sec. IV.C)

**Internal evidence.** Both show the same step. But Eq. (1) with Eqs. (4) and (7) makes A and B the same participation factor, a stronger test than a shared trend, which the paper does not apply. Using curve-consistent B (C-04) and Fig. 4a: A/B = 1.4 and 0.64 for -737 and -542 MPa (fair agreement, in the paper's favour) but 0.24, 0.23 and 0.11 for -371, -56, +100. With both from the refit: 0.95, 0.63, about 0.3, 0.3, 0.3. A numerically solved BCS gap lowers the first two curve-based ratios by about 20%.

**Literature.** A common participation factor for loss and shift [C-001].

**Alternatives.** For the weak films, the frequency turnover may come from TLS-model imperfection or another reactive term, not the 2.4 K quasiparticles.

**Standard practice.** P-23: not done.

**Strongest reading.** For the two compressive films, loss and shift are compatible with one quasiparticle population to within a factor of about 1.6; for the other three they are not shown to be.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4, Eqs. (1), (4), (7); C-001
- **Would settle it:** A joint loss-and-shift fit with A = B imposed, per resonator.
- **Summary:** Agreement holds roughly for the compressive films only; the required equality A = B is not examined.

### C-07: TLS term shows no stress trend

**Check.** No A_TLS or B_TLS values, table or figure is given, so the statement cannot be judged from the paper. Fig. S5 shows saturation fits but not their amplitudes.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV.C
- **Would settle it:** A table of the fitted TLS amplitudes per film with uncertainties.
- **Summary:** The fitted TLS amplitudes are not reported.

### C-08: bcc-Nb contribution is negligible

**Check.** Recomputed: loss-basis ratio 2.1e-6 and reactive-basis ratio 1.5e-3 at 0.9 K (7.5e-6 and 1.8e-3 at 1 K), agreeing with the quoted bounds over 100-900 mK. Data extend to 1 K, where the ratios are still negligible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputation reproduces the quoted ratios.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
