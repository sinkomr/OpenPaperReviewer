# Phase 3: Group B, Resistivity without and with field

### B-01: Metallic resistivity

**Claim (verbatim).** "Electrical resistivity measurements demonstrate metallic behavior over the entire temperature range of 3–300 K." (Abstract; Sec. III.B; Conclusions)

**Internal evidence.** Both zero-field curves rise monotonically from 3 to 300 K. They differ, although both are labelled I ∥ b and 0 T: 20.8 µΩ cm at 3 K and 70.9 at 300 K in Fig. 2(a), 23.2 and 76.8 in Fig. 2(c), a gap of 8 to 12%. The paper does not say whether these are two crystals, two contact sets or two cool-downs.

**Literature.** Not needed.

**Alternatives.** None changes the sign of dρ/dT.

**Standard practice.** The sample behind each curve should be named (P-5).

**Strongest reading.** Metallic ρ(T) from 3 to 300 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a,c)
- **Summary:** ρ rises monotonically with T in both zero-field curves.

### B-02: Residual resistivity ratio

**Claim (verbatim).** "Electrical transport measurements confirm metallic behavior with a residual resistivity ratio (RRR) of approximately 5" (Conclusions; Sec. III.B)

**Internal evidence.** Plotted points: Fig. 2(a) 70.9/20.8 = 3.41; Fig. 2(c) 76.8/23.2 = 3.31. With the text's own ρ(T0) = 23.42 µΩ cm, 76.8/23.42 = 3.28. Sec. III.B writes the ratio as ρ300K/ρ2K "for H ∥ c", although no field enters a zero-field ratio, and no 2 K point is plotted.

**Literature.** Not needed.

**Alternatives.** A third, cleaner crystal could give 5; no such curve is shown.

**Standard practice.** A quoted ratio should follow from the plotted data (P-7).

**Strongest reading.** RRR of about 3.3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a); Fig. 2(c)
- **Would settle it:** Quote ρ(300 K) and ρ(3 K) for each crystal.
- **Summary:** Both zero-field curves give 3.3 to 3.4, not 5.

### B-03: High-temperature linear regime

**Check.** Fig. 2(c) is close to linear above 40 K and a Bloch-Grüneisen form follows it. Fig. 2(a) has small steps near 70, 210 and 250 K that the text does not mention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c)
- **Summary:** Near-linear ρ(T) above 40 K is the expected phonon behaviour.

### B-04: Power-law exponent

**Claim (verbatim).** "Fitting yields an exponent of α =2.22." (Sec. III.B)

**Internal evidence.** The fit table embedded with Fig. 2 ("A+b*x^c") gives c = 2.184 ± 0.016. A least-squares refit of the plotted points from 3 to 40 K gives 2.185. The text says 2.22. The exponent also depends on the window: 2.68 (3–20 K), 2.28 (3–30 K), 2.19 (3–40 K), 2.11 (10–40 K).

**Literature.** Not needed.

**Alternatives.** A different fit window could give 2.22, but the stated window is T ≤ 40 K.

**Standard practice.** Fit range and uncertainty should be stated (P-9).

**Strongest reading.** An exponent of about 2.2 over 3 to 40 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(c,d) fit table
- **Would settle it:** Quote the fitted value with its uncertainty and range.
- **Summary:** The fit table behind Fig. 2 gives 2.18, and a refit of the plotted points gives 2.19.

### B-05: Electron-electron scattering

**Claim (verbatim).** "This nearly quadratic temperature dependence indicates that electron–electron scattering dominates transport at low temperatures." (Sec. III.B)

**Internal evidence.** The only evidence is the exponent, which varies from 2.1 to 2.7 with the window (B-04). The total rise from 3 to 40 K is 3.3 µΩ cm, and electron-phonon scattering, which the same paper fits with ΘR = 177 K, is already appreciable in that range. No specific heat or other test is given.

**Literature.** No source is cited.

**Alternatives.** A crossover from a T5 phonon term to linear behaviour, combined with residual scattering, can give an apparent exponent near 2 over a limited window. Nothing excludes it.

**Standard practice.** Separating the two terms needs a combined fit or an independent check (P-9).

**Strongest reading.** ρ − ρ0 grows roughly as T2.2 below 40 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d)
- **Would settle it:** Compare the T2 coefficient with the specific-heat γ, and fit a T2 plus phonon model over several windows.
- **Summary:** An exponent that moves from 2.1 to 2.7 with the fit window does not identify electron-electron scattering.

### B-06: Bloch-Grüneisen prefactor

**Claim (verbatim).** "we obtain A= 0.01225(4)µΩcm and ΘR =177.0(6)K." (Sec. III.B, Eq. (1))

**Internal evidence.** Eq. (1) at T = 300 K with ΘR = 177 K: (T/ΘR)^5 ∫0^{ΘR/T} x^5 dx/[(e^x−1)(1−e^−x)] = 0.416. So A = 0.01225 µΩ cm predicts a rise of 0.0051 µΩ cm; the measured rise is 76.8 − 23.4 = 53.4 µΩ cm, which needs A = 129 µΩ cm. The fit table has N = 0.00223 and A = 0.01225. N times 1.050e4 reproduces 23.42 µΩ cm, and A times the same factor gives 129 µΩ cm. The fit was therefore made to a resistance in ohms, and A was printed with resistivity units without conversion.

**Literature.** Not needed; the check uses the paper's own equation.

**Alternatives.** None: the ratio is four orders of magnitude.

**Standard practice.** Fitted parameters carry the units of the fitted quantity (P-7).

**Strongest reading.** A BG form with A ≈ 129 µΩ cm follows the data above about 40 K. The second quantity in the quoted sentence, ΘR, is judged in B-07.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1); Fig. 2(c) fit table
- **Would settle it:** Quote A in resistivity units (about 129 µΩ cm).
- **Summary:** With Eq. (1), that A gives a 0.005 µΩ cm rise to 300 K; the data rise 53 µΩ cm.

### B-07: Debye temperature from the fit

**Claim (verbatim).** "ΘR is the Debye temperature estimated from the resistivity data." (Sec. III.B)

**Internal evidence.** Fig. 2(d) shows the BG curve 0.3 µΩ cm above the data at 3 K and about 0.4 µΩ cm below it near 30 K, so the model does not describe the low-temperature region. The 0.6 K uncertainty is the statistical error of that fit and excludes this model error. The "residual resistivity at T = 2 K" of 23.42 µΩ cm is the fitted offset; the measured value at 3 K is 23.17 µΩ cm.

**Literature.** Not needed.

**Alternatives.** An added T2 term would change ΘR.

**Standard practice.** Quote a fit-range or model uncertainty (P-8).

**Strongest reading.** An effective transport Debye temperature of roughly 180 K from a BG-only fit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d)
- **Would settle it:** Fit BG plus a T2 term, and compare with a specific-heat Debye temperature.
- **Summary:** ΘR = 177 K is a fit parameter of a model that misses the data below 40 K.

### B-08: Field enhancement of ρ(T)

**Claim (verbatim).** "The enhanced resistivity with field indicates positive magnetoresistance over the measured temperature range for both configurations." (Sec. III.B; Fig. 2(b), inset 2(d))

**Internal evidence.** Fig. 2(b), from the plotted points: MR at 5 T is −0.8% at 75 K and −1.7% at 99 K; at 9 T it is 1.7% and 0.4%. Fig. 3(b), the same configuration, gives +0.9% (5 T) and +2.6% (9 T) at 100 K. At 4 to 20 K the two figures agree (7.8% at 9 T).

**Literature.** Not needed.

**Alternatives.** Different thermal histories, a temperature offset between sweeps, or a different crystal would explain it; the paper says nothing.

**Standard practice.** Temperature sweeps and field sweeps should give the same MR where they overlap (P-4).

**Strongest reading.** Positive MR below about 50 K, where the two kinds of sweep agree.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b); Fig. 3(b)
- **Would settle it:** Measure the isotherms and temperature sweeps on one contact set and show they agree.
- **Summary:** In Fig. 2(b) the 5 T curve lies below the zero-field curve above about 70 K.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
