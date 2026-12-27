# Group E: Upper critical field and coherence length

Reviewer's re-analysis (illustrative, not a result): the data points of Fig. 4b and the plotted curves were digitized from the figure image. The digitization takes the centre of the marker band at 45 temperatures between 1.96 and 3.04 K, so it is crude (errors of a few percent in Hc2) and its R2 values are not comparable with the paper's. It is used only to show how much the extrapolation depends on the fit form.

| Fit form to the digitized points (Tc free) | Free parameters | Hc2(0) | R2 (digitized) |
|---|---|---|---|
| Parabola, H0(1 - t^2) | 2 | 8.5 T | 0.996 |
| WHH orbital (Eq. 2) | 2 | 10.2 T | 0.992 |
| Power law (Eq. 3) | 3 | 7.0 T with n = 2.8 | 0.998 |
| WHH with a Pauli (Maki) term, one extra parameter | 3 | 6.6 T for the best fit; 5.8 T to 10.1 T across the parameter range tried | 0.998 |

### E-01: Systematic suppression of the transition with field

**Check.** Fig. 4a shows the normalised resistance curves shifting to lower temperature and broadening with field from 0.25 to 5 T; ordinary behaviour, plainly visible.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Curvature expected for a dirty-limit type-II superconductor

**Check.** Hc2(T) in Fig. 4b is concave with an increasing slope magnitude as T falls, as a dirty-limit curve would be, and the orbital WHH curve (orange) follows the data within marker size over 2.0-3.05 K. This statement is consistent with the paper's own R2 = 0.983 for WHH ("consistent with dirty-limit orbital pair breaking") but opposite to the abstract's and conclusion's statements that the data are "not well described" by, and "depart from", the WHH prediction (E-05).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 3-4; Fig. 4b; Abstract; Sec. IV

### E-03: Ranking of the three fits by R2

**Claim (verbatim).** "The parabolic form (Eq. 1) is the poorest description (R2 = 0.968) ... The WHH model performs better (R2 = 0.983) ... the free-exponent form gives the closest description of the data (R2 = 0.999) with n = 3.47." (Sec. III, p. 4)

**Internal evidence.** The R2 values are stated without residuals, fit ranges, parameter counts or uncertainties. In Fig. 4b all three curves pass through the markers over most of the range 2.2-3.05 K; they differ only at the lowest few points and below 2 K, where there are no data. The curve plotted as "BCS" does not match Eq. 1: on digitizing it, with Hc2(0) of about 13 T (130 kOe) and zero at about 3.15 K, it passes through about 84 kOe at 1.5 K and about 55 kOe at 2.0 K, which is what (1 - t^2)/(1 + t^2) gives (82 and 55 kOe), whereas Eq. 1 as printed would give about 101 and 78 kOe (read from Fig. 4b; calculation with Tc of 3.15 K and H0 of 130 kOe). So either the plotted curve or the printed Eq. 1 is not what was fitted. The number of free parameters is Tc, Hc2(0) and n for Eq. 3, but not stated for Eqs. 1 and 2 (whether Tc and the slope were fitted). In the reviewer's digitized refit (table above), a two-parameter parabola with free Tc gives R2 of about 0.996 and a Pauli-extended WHH gives about 0.998, similar to the power law at 0.998, so the ranking depends on constraints that the paper does not state.

**Literature.** Eq. 2 is the orbital WHH result [C-013]; the form with spin paramagnetism and spin-orbit scattering is the one in ref. 26 [C-012], which the paper cites but does not use. The parabolic Gorter-Casimir law is a law for the thermodynamic critical field [ref. 25 record only].

**Alternatives.** The ranking could arise from the number of free parameters (P-7, P-21) and from fit-range choices.

**Standard practice.** Model comparison with parameter counts and an information criterion or residuals, on data covering a wide fraction of Tc.

**Strongest reading.** Over 2.0-3.05 K, the three-parameter power law has the lowest residual of the three forms tried; whether the others are really poor, and what was fitted for the "BCS" curve, is unclear.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Eqs. 1-3, Sec. III p. 4; C-012; C-013
- **Would settle it:** the fit parameters and residuals for each form, with Tc free or fixed stated.

### E-04: Failure of the parabola shows no type-I scaling

**Claim (verbatim).** "this failure indicates that the films do not follow type-I scaling." (Sec. III)

**Check.** Eq. 1 is the parabolic law for the thermodynamic critical field of a type-I superconductor (and the paper describes it as also the Gorter-Casimir interpolation). A poorer fit of that curve to Hc2(T) says nothing about whether the film is type I or II: type-I films have no Hc2 above Hc, and a type-II film's Hc2(T) is not expected to be parabolic. The film's type II character follows from the observation of Hc2 of several tesla instead (E-12).

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III p. 4, Eq. 1 and the sentence after it
- **Would settle it:** deleting the inference or giving the type-I/II criterion actually used.

### E-05: Not well described by the standard BCS model nor by WHH

**Claim (verbatim).** "Magnetotransport measurements are not well described by the standard BCS model nor the dirty type-II Werthamer–Helfand–Hohenberg model." (Abstract)

**Internal evidence.** The text says the opposite for WHH in one place: "The WHH model performs better (R2 = 0.983), consistent with dirty-limit orbital pair breaking" and "exhibits the curvature expected for a dirty-limit type-II superconductor" (E-02); the Fig. 4b caption says the WHH and "BCS" forms "extrapolate to higher values", a statement about extrapolations, which no data test. Over the range with data the orange WHH curve overlies the markers within marker size. The model tested is the orbital-only WHH (Eq. 2); the cited WHH paper (ref. 26) includes spin paramagnetism and spin-orbit scattering [C-012], and an orbital-limit curve is expected to overshoot Hc2 at low temperature when paramagnetic pair breaking is present. In the digitized refit, the Pauli-extended form with one extra parameter fits as well as the power law and gives Hc2(0) near 6.6 T. The "BCS" label is also loose: the curve is a two-fluid or parabolic form for Hc rather than a BCS prediction for Hc2 (recalled; the records for refs. 24 and 25 were confirmed but their content was not read).

**Literature.** WHH II and III [C-013], [C-012]; the paramagnetic limit [C-014].

**Alternatives.** Pauli limiting, spin-orbit scattering, sample inhomogeneity (a distribution of Tc), a different Hc2 criterion, and field orientation (not stated, Q-16).

**Standard practice.** Compare against WHH including the Maki parameter and spin-orbit scattering before declaring a departure; measure down to a small fraction of Tc.

**Strongest reading.** Orbital-only WHH and a parabolic/two-fluid form give higher extrapolated Hc2(0) and slightly lower R2 than a three-parameter power law on 2.0-3.05 K data; no departure from standard theory is established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 3-4, Fig. 4b, Abstract; C-012; C-013; C-014
- **Would settle it:** Hc2(T) to 0.3 Tc or below (dilution-refrigerator data exist for some films, per the Methods) and a WHH fit with spin terms.

### E-06: The free-exponent power law captures the phase boundary, n of about 3.47

**Claim (verbatim).** "The phase boundary is instead captured by a free-exponent power law, µ0Hc2(T) = µ0Hc2(0)[1 − (T/Tc)n] with n ≈ 3.47" (Abstract)

**Internal evidence.** The exponent has no uncertainty, and the paper itself calls Eq. 3 "only empirically" used. With data confined to T/Tc above 0.65, n, Hc2(0) and Tc are strongly correlated. The reviewer's digitized fit gives n of 2.8 and Hc2(0) of 7.0 T (versus 3.47 and 6.4 T); the difference is within the error of the digitization but shows how weakly the exponent is set. The paper's own Fig. 4b shows the free-exponent curve flattening below 1.5 K, a prediction no data test. A flat low-temperature Hc2 is what paramagnetic limiting gives, so the shape need not be a new empirical law.

**Alternatives.** WHH with a Maki term (E-05); a distribution of local Tc.

**Standard practice.** An empirical exponent is reported with its confidence interval and checked against a theory-based alternative with the same number of parameters (P-3, P-21, P-24).

**Strongest reading.** A three-parameter power law with exponent near 3 describes Hc2 well between 2.0 and 3.05 K; the exponent is not determined to the precision quoted and the form is not shown to be preferred.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Sec. III p. 4
- **Would settle it:** the confidence interval on n and a fit of the Pauli-extended WHH form.

### E-07: Extrapolation to µ0Hc2(0) of about 6.4 T

**Claim (verbatim).** "and extrapolates to µ0Hc2(0) ≈ 6.4 T." (Abstract)

**Internal evidence.** The free-exponent fit does output 6.4 T. The paper itself states that no fit is "anchored near T = 0" and gives 6.4, 10.9 and 13.0 T for its three forms, which is a factor of two. The measured points stop at about 2.0 K (about 0.65 Tc; about 5 T). The reviewer's digitized fits span 6.6-10.2 T. A paramagnetic (Pauli) limit exists [C-014] (abstract: "critical fields ... may be effectively limited at low temperatures by the normal-state paramagnetism"). The weak-coupling Pauli value is about 1.84 T per kelvin of Tc (recalled, not verified in this run), which is 5.6 T for Tc of 3.05 K: the quoted 6.4 T lies above it and 10.9 T and 13 T far above, which the paper does not discuss (P-15; spin-orbit scattering can raise the limit). The 6.4 T figure also equals the 6.40 T reported for a different ZrN film with Tc up to 7.32 K [C-001]; the paper does not remark on this.

**Alternatives.** Any of the other forms; Pauli limiting.

**Standard practice.** Report an extrapolated Hc2(0) with a range reflecting model choice, or measure it directly (P-3, P-4, P-24).

**Strongest reading.** The free-exponent fit extrapolates to 6.4 T; Hc2(0) of this film lies somewhere near 6-13 T depending on the model, with only the lower end suggested by the paramagnetic bound.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-06
- **Basis:** paper: Fig. 4b, Fig. 4 caption, Sec. III p. 4; C-014; C-001
- **Would settle it:** Hc2 data to the lowest temperatures reachable, which the Methods suggest exist for some films.

### E-08: Repeat in fields up to 9.8 T

**Check.** No data, field orientation or film identity are given for the 9.8 T measurements. Since the base temperature (about 1.8 K) is unchanged, the higher field does not extend the temperature range and cannot test the low-temperature extrapolation.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III p. 4
- **Would settle it:** the 9.8 T data and fit.

### E-09: Fits are not anchored near T = 0 and extrapolate differently

**Check.** This is the paper's own caveat and agrees with Fig. 4b: data between about 2.0 and 3.05 K only; 6.4, 10.9 and 13.0 T in the caption. The text says "above 1.8 K"; the plotted data begin near 2.0 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-10: Coherence length of 7 nm

**Claim (verbatim).** "The films have an extracted coherence length of 7 nm." (Abstract)

**Internal evidence.** Recomputation with Phi0 = 2.0678e-15 Wb: sqrt(Phi0 / (2 pi x 6.4 T)) = 7.2 nm; for 10.9 T 5.5 nm; for 13.0 T 5.0 nm, matching the paper's values. So the arithmetic is right, and the stated result inherits the model dependence of E-07: 5.0-7.2 nm by the paper's own three fits. The value is for the one film of Fig. 4, which is not identified (R, N2 flow, power); "the films" implies all. No uncertainty is given and field orientation (which matters for a 200 nm film with a 7 nm coherence length) is not stated.

**Literature.** Agrees with ref. 8 (E-11).

**Alternatives.** The resistive-midpoint criterion in a broadened transition shifts Hc2 and hence xi.

**Standard practice.** Quote xi(0) with the Hc2(0) range and the criterion (P-3, P-4, P-25).

**Strongest reading.** For the Fig. 4 film, the Ginzburg-Landau coherence length is about 5-7 nm according to the form used.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-07
- **Basis:** paper: Sec. III p. 4; Fig. 4; recomputation shown above
- **Would settle it:** the film identification, field orientation and an uncertainty from the Hc2(0) range.

### E-11: Agreement with the 7 nm reported for reactively sputtered ZrN

**Check.** Ref. 8's abstract reports "critical temperatures up to 5.84 and 7.32 K, critical fields of 1.73 and 6.40 T, and coherence lengths of 14 and 7 nm" for HfN and ZrN respectively, made by reactive DC magnetron sputtering on 300 mm Si [C-001]. So 7 nm for ZrN is reported. The Tc differs (7.32 K against about 3 K here) and the source's critical field is also 6.40 T; the paper cites it for the coherence length only.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-12: Type-II behaviour

**Check.** Hc2 of about 5 T at 2 K (Fig. 4b) for a thin film with a coherence length of a few nm is characteristic of a type-II superconductor, and the observed broadening of transitions in field is ordinary. Not in doubt.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group E summary

- Verdicts: 4 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate (E-01, E-09, E-11, E-12 Supported; E-02, E-03, E-05, E-06, E-07, E-10 Partially Supported; E-04, E-08 Unsupported)
- Claims that other groups depend on: E-07 (E-10, F-05), E-10 (F-04, F-05)
- Registry changes made in this phase: none
