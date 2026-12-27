# Phase 3: Group C, Superconductivity in field

### C-01: Broadening and suppression in field

**Claim (verbatim).** "The superconducting transition is progressively suppressed and broadened with increasing field." (Fig. 4 caption)

**Internal evidence.** Fig. 4a shows it directly. The film is not identified.

**Literature.** Expected for type-II films.

**Alternatives.** None needed.

**Standard practice.** Identify the film (P-12).

**Strongest reading.** Supported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** The twenty curves move down in temperature and spread as the field rises.

### C-02: Midpoint criterion

**Claim (verbatim).** "Upper critical field, Hc2 (T ), extracted from the midpoint of the resistive transition at each field" (Fig. 4 caption)

**Internal evidence.** At 5 T the Fig. 4a curve crosses R/R4.5K = 0.5 at 1.83 K but Fig. 4b plots 1.99 K, where that curve reads about 0.65. At 3 T: 2.31 against 2.56 K. At 0.25 T: 2.70 against 3.03 K. Reading accuracy is about 0.03 K. The plotted high-field points follow a level near 0.65, the low-field ones a level above 0.8, so no single fraction of R4.5K reproduces them. Either another criterion, normalization or film was used.

**Literature.** Midpoint is a common criterion.

**Alternatives.** A different normal-state reference could shift the level, but R is flat at 1 from 3.5 to 4.5 K in Fig. 4a.

**Standard practice.** State and vary the criterion (P-21). A refit of the midpoints of all 20 curves gives free-exponent Hc2(0) = 6.5 T, n = 3.65, Tc = 2.74 K, and WHH still misfits (R² 0.987), so the conclusions drawn from the fits survive.

**Strongest reading.** Some onset-side criterion was used; the extrapolated free-exponent field is insensitive to it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a; paper: Fig. 4b
- **Would settle it:** The criterion actually applied and the points recomputed.
- **Summary:** The plotted temperatures are 0.15 to 0.33 K above the half-resistance temperatures of the Fig. 4a curves; refitting those changes the conclusions little.

### C-03: Parabolic (BCS) form

**Claim (verbatim).** "The parabolic form (Eq. 1) is the poorest description (R2 = 0.968), deviating from the measured Hc2 at higher fields" (Sec. III, p. 4; Fig. 4b)

**Internal evidence.** Least-squares refit of the 20 nonzero points read from Fig. 4b: Eq. 1 gives R² = 0.993 and H(0) = 8.7 T (Tc 3.13 K). With Tc fixed at 3.06 K it gives 0.972 and 9.4 T, close to the quoted R², but WHH treated the same way gives 0.950: Eq. 1 is not the poorest either way. The dotted 'BCS' curve reads 10.8, 8.4 and 5.4 T at 1.0, 1.5 and 2.0 K, whereas Eq. 1 with H(0) = 13 T and Tc = 3.17 K gives 11.7, 10.1 and 7.8 T. It matches H(0)(1−t²)/(1+t²) (10.6, 8.2, 5.6 T). A refit of that function gives H(0) = 12.1 T and R² = 0.973, close to the quoted 13.0 T and 0.968.

**Literature.** Neither form is a BCS theory of Hc2 [refs. 24, 25 were not opened].

**Alternatives.** Reading error cannot close a gap of 2 T.

**Standard practice.** State the fitted function (P-2).

**Strongest reading.** The (1−t²)/(1+t²) form fits worst; Eq. 1 fits better than WHH.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b; paper: Eq. 1
- **Would settle it:** The fitting code or the function actually used.
- **Summary:** Eq. 1 fits the plotted points better than WHH, whether Tc is free (R2 0.993) or fixed; the plotted 13 T curve is a different function.

### C-04: WHH fit and extrapolations

**Claim (verbatim).** "The WHH model performs better (R2 = 0.983), consistent with dirty-limit orbital pair breaking" (Sec. III, p. 4)

**Internal evidence.** Refit of the plotted points gives R² = 0.986 and 0.69·Tc·|slope| = 10.7 T, agreeing with 0.983 and 10.9 T. The rms misfit (0.17 T) is four times that of the power law (0.04 T), so calling it consistent with dirty-limit orbital pair breaking contradicts the next statements that the data depart from WHH. Parameters of the fit (Tc, slope) were evidently adjusted although the text says they are fixed by the data.

**Literature.** WHH formula with 0.69 prefactor as used in [C-004].

**Alternatives.** Pauli and spin-orbit terms (C-05).

**Standard practice.** Report fitted Tc and slope (P-2).

**Strongest reading.** The orbital WHH curve with adjusted Tc and slope misses the data by about 0.17 T rms.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** Fitted parameters and residuals.
- **Summary:** The WHH fit and its 10.9 T reproduce, but its systematic misfit is not consistency with WHH.

### C-05: BCS and WHH fail

**Claim (verbatim).** "Magnetotransport measurements are not well described by the standard BCS model nor the dirty type-II Werthamer–Helfand–Hohenberg model." (Abstract; Sec. IV)

**Internal evidence.** The WHH misfit survives a refit, and also with the midpoints (R² 0.985). The 'BCS' comparison does not hold: the plotted curve is not Eq. 1, Eq. 1 fits with R² 0.993 (0.972 with Tc fixed, WHH then 0.950), and Eq. 1 is the Gorter–Casimir thermodynamic-field form, not an Hc2 theory.

**Literature.** The weak-coupling Pauli limit is 1.86·Tc T/K [C-010]: 5.7 T for Tc = 3.07 K. The WHH extrapolation (10.9 T) is nearly twice that and the data reach 5 T.

**Alternatives.** WHH with Maki parameter and spin-orbit scattering bends below the orbital curve and may fit; a spread of Tc among columns or vortex-motion broadening also changes the curvature with the chosen criterion. None is tested.

**Standard practice.** Full WHH with α and λ_so, and two criteria (P-22).

**Strongest reading.** The data lie below the orbital-only dirty-limit WHH extrapolation shape.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b; C-010
- **Would settle it:** A full WHH fit including paramagnetic and spin-orbit terms, on data to below 0.5 K.
- **Summary:** Orbital-only WHH misfits, but the BCS curve tested is not a BCS Hc2 theory and WHH with paramagnetic terms was not tried.

### C-06: Free exponent and Hc2(0)

**Claim (verbatim).** "The phase boundary is instead captured by a free-exponent power law … with n ≈ 3.47,and extrapolates to µ0 Hc2 (0) ≈ 6.4 T." (Abstract; Sec. III; Sec. IV)

**Internal evidence.** Refit of the plotted points: H(0) = 6.3 T, n = 3.55, R² = 0.999, agreeing with the paper. The data end at T/Tc = 0.65. The form H0(1−T/Tc)^a, with the same number of parameters, fits as well (R² = 0.999) with a = 0.68 and H0 = 10.5 T. Forms with zero slope at T = 0, as thermodynamics prefers, also fit: H0(1−t²)^a gives 7.7 T (R² 0.9996) and H0(1−t²)/(1+bt²) 7.1 T (0.9994). No datum constrains the approach to T = 0. No uncertainty is quoted on n or Hc2(0).

**Literature.** The paper itself calls Eq. 3 empirical and notes the model dependence.

**Alternatives.** Other curve shapes, as above.

**Standard practice.** Lower-temperature data, or a range from several forms (P-22). The reported 9.8 T measurements are not shown.

**Strongest reading.** Hc2 is at least 5 T near 2 K; the empirical fits give 6.3 to 10.5 T (6.3 to 7.7 T for zero-slope forms) and orbital WHH 10.9 T, with possible paramagnetic limiting pulling it down. The paper states the model dependence but still quotes 6.4 T as the result.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** Hc2 measured to about 0.3 K; fields of 10 T suffice.
- **Summary:** The fit reproduces, but equally good two-shape laws give 7 to 10.5 T, so Hc2(0) is not fixed by data above 0.65 Tc.

### C-07: Coherence length

**Claim (verbatim).** "The films have an extracted coherence length of 7 nm." (Abstract; Sec. III; Sec. IV)

**Internal evidence.** ξ = [Φ0/(2π·6.4 T)]^1/2 = [2.07e-15/40.2]^1/2 = 7.2 nm; 10.9 T gives 5.5 nm and 13 T 5.0 nm, as stated. With the equally good 10.5 T form, 5.6 nm. Only one film was analysed, yet the claim says 'the films'.

**Literature.** Standard Ginzburg–Landau relation.

**Alternatives.** See C-06.

**Standard practice.** Several films and a range (P-16).

**Strongest reading.** One film has a coherence length of roughly 5.5 to 7 nm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 4; paper: Fig. 4b
- **Would settle it:** Hc2(T) on several films to low temperature.
- **Summary:** The formula is right, but one unidentified film and an unfixed Hc2(0) allow only about 5.5 to 7 nm, without a film-to-film claim.

### C-08: Agreement with reported ξ

**Claim (verbatim).** "in agreement with the 7 nm reported for reactively sputtered ZrN.8" (Sec. III, p. 4)

**Internal evidence.** Comparison with a cited value.

**Literature.** The abstract of [8] gives critical field 6.40 T and coherence length 7 nm for ZrN, with Tc up to 7.32 K [C-003].

**Alternatives.** Those films have more than twice the Tc, so equal ξ is not a consistency test.

**Standard practice.** Note the Tc difference.

**Strongest reading.** The quoted value matches.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** The abstract of ref. 8 reports 7 nm for ZrN.

### C-09: Dirty-limit curvature

**Claim (verbatim).** "The transition evolves continuously and exhibits the curvature expected for a dirty-limit type-II superconductor." (Sec. III, p. 3)

**Internal evidence.** Section IV states that the field dependence 'departs from the WHH dirty-limit prediction', and the refit confirms a systematic misfit. No mean free path is estimated.

**Literature.** WHH is the dirty-limit reference.

**Alternatives.** Not applicable.

**Standard practice.** Estimate mean free path (P-13).

**Strongest reading.** The transition is a continuous type-II-like suppression.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b; paper: Sec. IV
- **Would settle it:** Mean free path estimate.
- **Summary:** The paper's own analysis says the boundary departs from the dirty-limit WHH curve.

### C-10: Data to 9.8 T

**Claim (verbatim).** "Measurements repeated in fields up to 9.8 T gave similar results and were again best described by the free-exponent form." (Sec. III, p. 4)

**Internal evidence.** No figure, table or supplement. These data could settle C-06 if they reach low temperature.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Show the data (P-8).

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 4
- **Would settle it:** The 9.8 T data set with temperatures reached.
- **Summary:** The data are not shown; fields above the quoted 6.4 T are not said to suppress superconductivity at any stated temperature.

### C-11: No type-I scaling

**Claim (verbatim).** "this failure indicates that the films do not follow type-I scaling." (Sec. III, p. 4)

**Internal evidence.** The quoted R² does not belong to Eq. 1 (C-03); Eq. 1 fits at 0.993. A type-II character follows instead from critical fields of several tesla.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** None.

**Strongest reading.** The films are evidently type-II.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** Not needed beyond correcting C-03.
- **Summary:** The failure rests on a fit that is not Eq. 1, and the films are type II regardless of this test.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-07
- Registry changes made in this phase: none
