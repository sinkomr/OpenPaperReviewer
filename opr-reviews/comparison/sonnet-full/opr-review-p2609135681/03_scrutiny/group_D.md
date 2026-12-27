# Group D: Upper critical field and coherence length

### D-01: Transition curvature

**Check.** The field series in Fig. 4a is smooth and the transition shifts and broadens with field, as expected. That the curvature is the one 'expected for a dirty-limit' superconductor is stated before the dirty-limit WHH model is tested, and the paper then says WHH is not the best description; the two sentences pull in different directions.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Sec. III p.4 says the WHH and BCS forms do not describe the data well
- **Would settle it:** see the check above.

### D-02: Type-I scaling inference

**Check.** Eq. 1 is a phenomenological form for a thermodynamic critical field; a poorer R2 for it on Hc2(T) data says nothing about type-I versus type-II. Type-II behaviour follows from a finite Hc2 and a field-broadened transition. The error is one of reasoning and affects no conclusion.

- **Verdict:** Unsupported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. 1 and Fig. 4b; Hc2 of a film in a perpendicular field is not a type-I thermodynamic critical field
- **Would settle it:** see the check above.

### D-03: BCS and WHH do not describe the data

**Claim (verbatim).** "Magnetotransport measurements are not well described by the standard BCS model nor the dirty type-II Werthamer–Helfand–Hohenberg model." (Abstract; Sec. III pp.3-4; Fig. 4b)

**Internal evidence.** Eq. 2 is the orbital WHH form with no spin terms. R2 is 0.968 (parabola), 0.983 (WHH) and 0.999 (power law); the paper itself writes that WHH is 'consistent with dirty-limit orbital pair breaking'. Fig. 4b shows data from about 2 K (about 0.65 Tc) to Tc, where all three curves are close; they diverge only in the extrapolation. R2 across about 20 points does not penalise the extra parameters and no residuals are shown. The Pauli (Clogston-Chandrasekhar) estimate of about 1.84 Tc (T per K) gives about 5.6 T for Tc of 3.05 K, so the orbital-only 10.9 T and 13.0 T extrapolations exceed it, which makes the spin-limited form a natural alternative.

**Literature.** Ref. 26 is the third WHH paper, 'electron spin and spin-orbit effects', whose spin and spin-orbit parameters are not used in Eq. 2; its record matches but the full text could not be opened [C-007]. Clogston is on record (C-006) but was not opened.

**Alternatives.** Paramagnetic limiting, spin-orbit scattering, granular or inhomogeneous Tc distribution, flux-flow criteria for the midpoint, and Tc-suppression by the contacts all flatten Hc2(T).

**Standard practice.** Comparing Hc2(T) models normally uses data down to at least 0.3 Tc, the full WHH with alpha and lambda_so, and an information criterion (P-26, P-29).

**Strongest reading.** In the measured 2.0-3.05 K window the orbital-only WHH form (R2 0.983) is less accurate than a three-parameter power law (0.999); standard models in their full spin-orbit form are not excluded.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III p.4 (R2 values; WHH 'consistent with dirty-limit orbital pair breaking'; fits constrained 'only by data above 1.8 K'); C-007
- **Would settle it:** Hc2(T) data down to 0.1-0.3 K (the paper has dilution-refrigerator data), fits of WHH with spin parameters, and the Pauli limit comparison.

### D-04: Free-exponent fit, n = 3.47

**Claim (verbatim).** "the free-exponent form gives the closest description of the data (R2 = 0.999) with n = 3.47" (Abstract; Sec. III p.4; Fig. 4b)

**Internal evidence.** Three free parameters (Hc2(0), n, and possibly Tc) are fitted to about 20 points spanning only 1 K, against a WHH curve with none free beyond Tc and the slope. n=3.47 is quoted to three significant figures with no uncertainty, and n and Hc2(0) are strongly correlated when the data stop at about 0.65 Tc. No residuals are shown.

**Literature.** The paper says it treats Eq. 3 'only empirically'. No source is cited for a free-exponent form.

**Alternatives.** A different Tc criterion, inhomogeneous Tc, or spin limiting would change n; the exponent is not a physical constant.

**Standard practice.** Fit uncertainties, residuals and an information criterion are normal (P-26); none are given.

**Strongest reading.** In the measured window the power law with n of about 3.5 reproduces the data most closely of the three forms tried; n has no stated uncertainty or physical meaning.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b and text give R2 values without uncertainties on n or Hc2(0); fit window 2.0-3.05 K
- **Would settle it:** Parameter covariance, residuals, and a fit that includes data below 1.8 K.

### D-05: Hc2(0) of 6.4 T

**Claim (verbatim).** "the free-exponent fit yields µ0 Hc2 (0) ≈ 6.4 T" (Abstract; Sec. III p.4; Fig. 4b)

**Internal evidence.** The paper states that the fits are 'constrained only by data above 1.8 K' and that the zero-temperature values 'differ substantially' (6.4, 10.9, 13.0 T). The data reach about 5 T at 2 K (Fig. 4b), so the 6.4 T is an extrapolation by about 28% in field, from 0.65 Tc down to zero temperature. The text reports that fields up to 9.8 T gave 'similar results' but no data below 1.8 K are shown, and the abstract states 6.4 T without a range. The orbital WHH slope of about 5 T/K implies 0.69*3.05*5.2 about 10.9 T, consistent with the paper's number.

**Literature.** Ref. 8's abstract gives 6.40 T for ZrN [C-003]; the match is exact although the Tc of those films was up to 7.32 K. The paper does not discuss this.

**Alternatives.** Paramagnetic limiting would cap Hc2(0) near the Pauli estimate of about 5.6 T for Tc of 3.05 K (a recalled estimate; Clogston record only, C-006, unverified); true Hc2(0) could therefore lie anywhere from about 5 to 13 T.

**Standard practice.** A zero-temperature critical field should be measured at T well below Tc or quoted with a model range (P-19, P-29).

**Strongest reading.** Extrapolations of the fitted forms give 6.4 T (power law), 10.9 T (WHH) and 13.0 T (parabola); the data fix Hc2 only down to 2 K (about 5 T).

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Sec. III p.4 ('none of them is anchored near T = 0'; WHH and BCS extrapolate to 10.9 T and 13.0 T)
- **Would settle it:** Hc2 measured to 0.1-0.3 K from the dilution-refrigerator runs, with a Pauli-limit comparison.

### D-06: 9.8 T repeat

**Check.** No data, film identity or fit values are given for the 9.8 T measurements. Because Hc2 at 1.8 K is about 5 T, fields beyond about 5.3 T cannot add Hc2 points in the 1.8-3 K window, so 'similar results' cannot test the extrapolation. Would settle it: show the data, including any below 1.8 K.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: no data shown; at 1.8 K Hc2 is already about 5 T (Fig. 4b), so higher fields add no points above 1.8 K
- **Would settle it:** see the check above.

### D-07: Coherence length 7 nm

**Claim (verbatim).** "The films have an extracted coherence length of 7 nm." (Abstract; Sec. III p.4)

**Internal evidence.** xi = sqrt(Phi0/(2 pi mu0 Hc2)): with Phi0 = 2.068e-15 Wb and 6.4 T, xi = 7.2 nm; 10.9 T gives 5.5 nm; 13.0 T gives 5.0 nm, matching the paper. The value is therefore as uncertain as Hc2(0), which depends on the fit form by a factor of about 2 (see D-05), and which film it refers to is not stated.

**Literature.** Ref. 8's abstract reports 7 nm for ZrN [C-003].

**Alternatives.** Different Hc2(0) extrapolations; a Ginzburg-Landau length from Hc2(0) is also not the dirty-limit coherence length.

**Standard practice.** A coherence length is quoted with the model and an uncertainty from the Hc2 extrapolation (P-3, P-4).

**Strongest reading.** xi(0) lies between about 5 and 7 nm depending on the extrapolation, for the film in Fig. 4.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Sec. III p.4 gives 7 nm (6.4 T), 5.5 nm (10.9 T) and 5.0 nm (13.0 T)
- **Would settle it:** Propagate the Hc2(0) uncertainty (or a measurement to 0.3 Tc) to xi and state the film.

### D-08: Agreement with ref. 8

**Check.** Ref. 8 (abstract opened) reports coherence lengths of 14 and 7 nm for HfN and ZrN, critical fields of 1.73 and 6.40 T, and Tc up to 7.32 K for ZrN. The match in xi is the same match as in Hc2(0) (6.4 T), because xi is computed from it; the two sets of films differ in Tc by more than a factor of two. Full text not reached, so Medium confidence.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003

### D-09: Superconductivity within columns

**Claim (verbatim).** "This is several times smaller than the columnar widths of ≈ 25 nm measured by SEM, indicating that superconductivity develops within individual columns rather than averaging across them." (Sec. III, p.4)

**Internal evidence.** A coherence length of 5-7 nm against a column width of 21-34 nm is a ratio of about 3-6. A superconducting film with columns whose width exceeds xi can still be strongly coupled across boundaries; Fig. 4a shows zero resistance at 0.25 T, which requires phase coherence across the whole path. The xi comes from a bulk-like GL formula applied to a granular film, and from an extrapolated Hc2(0).

**Literature.** None cited.

**Alternatives.** Strongly coupled columns, thickness-limited xi, and boundary-induced weak links all give the same xi/width ratio.

**Standard practice.** A localisation claim of this kind would compare boundary resistance with R_Q and show a granular-model signature (P-8).

**Strongest reading.** xi is several times smaller than the measured column width; whether pairing is column-local is not tested.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-07, A-09
- **Basis:** paper: films reach zero resistance (Fig. 4a at 0.25 T) and are 200 nm thick, far larger than xi or column width; xi has a 5-7 nm range
- **Would settle it:** Boundary resistance estimated against R_Q, and R(T) near Tc fitted with a granular model.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05, D-07, D-09
- Registry changes made in this phase: none
