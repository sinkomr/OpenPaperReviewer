# Group C: Normal-state transport

### C-01: nitrogen flow, sheet resistance, Tc and non-metallic conduction

**Claim (verbatim).** "Increasing nitrogen flow drives an increase in sheet resistance, suppression of superconducting transition temperature, and non-metallic conduction." (Abstract; Sec. III, p. 2; Fig. 1)

**Internal evidence.** Fig. 1 shows six films (1.1 to 6 sccm N2). The two lowest flows and the 2 sccm film show transitions near 2 to 3 K, the 3 sccm film only an onset down to 1.68 K, the 4 sccm film an upturn then a fall toward zero below about 1 K, and the 6 sccm film a monotonic rise of R(T)/R(90 K) to about 6 at the lowest temperature, with no transition. The ordering with flow is visible. Absolute R is not given in Fig. 1, and power density and substrate temperature for these films are not stated, so flow is assumed to be the only variable.

**Literature.** Refs. 19-22 report the same direction of change in nitrides (C-004 abstract, ZrNx: structure changes with nitrogen fraction). Nothing opened contradicts it. Ref. 29 (title only, C-009) describes a Tc dome against nitrogen content, which would imply non-monotonic Tc over a wider range than studied here.

**Alternatives.** Nitrogen content, oxygen uptake and grain structure all change with flow; the claim is only that flow drives R, Tc and the conduction type, which the figure shows.

**Standard practice.** One film per flow value is shown; repeat films and absolute R would be standard (P-20).

**Strongest reading.** In the one series of six films in Fig. 1, higher N2 flow goes with a higher normalized resistance, lower Tc and finally a rising R(T).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: controlled tuning from superconducting metal to insulator

**Claim (verbatim).** "Variation of growth conditions enables controlled tuning from disordered metallic and superconducting behavior to insulating transport." (Abstract; also Conclusion)

**Internal evidence.** The range is shown in Fig. 1 (the 6 sccm film rises by a factor of 6 on cooling; the others are superconducting or show onsets). The 6 sccm film is the only clearly insulating film, and its sheet resistance, transport mechanism and reproducibility are not shown. The VRH films of Figs. 5 to 7 have R□ of about 15 to 800 Ohm/sq, far below the quantum of resistance (about 25.8 kOhm), and their R changes by only about 6 % between 15 and 50 K (see C-04), so most films analysed as the "insulating regime" are weakly temperature-dependent metals with a small low-temperature upturn. The word "controlled" implies reproducible, deliberate tuning; the paper does not repeat growths nor give a tuning rule.

**Literature.** Ref. 29 (title only) and refs. 19-22 show similar tuning in ZrNx made without an ion beam (C-004 abstract). Not a problem for the claim, but it is not specific to IBAS (see F-06).

**Alternatives.** None needed for the weaker claim.

**Standard practice.** Repeated films, a resistance map against flow, power and substrate temperature (P-20, P-6).

**Strongest reading.** Changing N2 flow produces films from superconducting (Tc of 2 to 4 K) to non-superconducting with a rising R(T) at low temperature; "controlled" and the extent of the insulating regime are not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; Figs. 5, 7 (R range and ln R range)
- **Would settle it:** a table of every film (flow, power, temperature, R□ at 300 K and 4 K, Tc) and a repeat of at least one growth condition.

### C-03: metallic regime at 150 to 250 K

**Claim (verbatim).** "The data in this temperature range are best described by a monotonic, metallic–like conduction model rather than activated or hopping–based transport." (Sec. III, p. 4)

**Check.** No figure shows R(T) between 5 K and 300 K (Fig. 1 stops at 5 K; Figs. 5 and 6 at 50 K and below). The "model" is not named, and no fit or comparison is shown. The statement and the following one on a crossover between 150 K and 50 K are asserted without evidence.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 5, 6 (no data above 50 K)
- **Would settle it:** R(T) from 300 K to 2 K for representative films, with the model fitted.

### C-04: 3D Mott VRH

**Claim (verbatim).** "In the insulating regime, low-temperature transport is well described by 3D Mott variable-range hopping (VRH)" (Abstract; also Sec. III, p. 4)

**Internal evidence.** Fig. 5 (one film) shows ln R rising from about 6.35 to 6.49 as T falls over a range plotted down to about 5 K, that is, R changes by about 15 % in total and by about 6 % over the stated 15 to 50 K window (recomputed below). The slope of the plotted 3D Mott line is about 0.43 in ln R per unit of T^-1/4, giving T0 = 0.43^4 of about 0.03 K, which agrees with the T0 values in Figs. 7 and 8 (1.8e-3 to 0.6 K, and 6e-5 K at the low end). So the fitted T0 (6e-5 to 0.6 K across Fig. 7) is between about 1.4 and 5.4 orders of magnitude smaller than the temperatures in the fit window (15 to 50 K). In Mott's formula R = R0 exp[(T0/T)^(1/4)] this means (T0/T)^(1/4) is about 0.2, i.e. R varies by only a few percent: the exponential term is a weak correction to a nearly constant resistance, and any smooth monotonic function fits such a small variation in a factor of three of temperature. The standard condition for variable-range hopping is that the hopping length exceeds the localization length, which for Mott hopping requires T0/T of the order of 50 or more; here it is 1e-3 or less for the film of Fig. 5 and at most about 0.04 (0.6 K against 15 K) for the highest-T0 film in Fig. 7. A localization length computed from T0 = 18/(kB N(EF) xi^3) with an assumed N(EF) of 1e22 per cm3 per eV (reviewer's assumption, not from the paper) comes to about 90 nm for T0 of 0.03 K and well above the 200 nm film thickness for T0 of 6e-5 K, so the hopping picture is not self-consistent in the lowest-T0 films. The three fit lines in Fig. 5 differ little over the range plotted (C-05). Fig. 6 shows three films with deviations from the T^-1/4 line, one of which was smoothed (ZrN15), and its panels are unlabelled. For the 500 C film the paper itself says there is "little evidence of 3D Mott VRH above 1.9 K".

**Literature.** The T^-1/2 law (Efros and Shklovskii, C-007, abstract opened) is the competing law for a Coulomb gap; the Mott T^-1/4 law's validity condition (T well below T0) is a reviewer judgement from the standard formulas and no source for it was opened in this run (P-24, marked unverified). Refs. 32 to 36, which concern hopping in ZrNx, oxynitrides and ReSi, are listed but not cited in the text and were not read.

**Alternatives.** Weak localization or electron-electron interaction corrections, which give a small logarithmic or power-law resistance upturn in strongly scattering metals with R□ well below the resistance quantum; granular-metal tunnelling between columns; a temperature-dependent resistance of the Al contacts or substrate; a superconducting fluctuation precursor near the low end of the window. The paper tests none of these.

**Standard practice.** Show that T0 is greater than the fit temperatures; test the exponent with a log-derivative or reduced-activation-energy plot over a wider range (P-24, P-25); show R(T) over several decades of R.

**Strongest reading.** Over 15 to 50 K the resistance of the films shown rises slightly on cooling and a T^-1/4 representation is linear within that small variation; this does not distinguish Mott VRH from other weak-upturn mechanisms and the fitted T0 are inconsistent with the VRH regime.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 (ln R axis and slope), Figs. 7 and 8 (T0 values), Sec. III p. 4 (fit window)
- **Would settle it:** R(T) for each film plotted as the local exponent (d ln R / d ln T) from 300 K to the lowest temperature, with T0 compared with the measuring temperatures.

### C-05: T^-1/4 against T^-1/2 and 1/T

**Claim (verbatim).** "The most extended linear regime is obtained for ln R versus T −1/4, while the T −1/2 and 1/T representations exhibit systematic curvature over the same interval." (Sec. III, pp. 4-5; Fig. 5)

**Internal evidence.** Fig. 5 shows one film. The Arrhenius (1/T) curve is visibly curved. The T^-1/4 and T^-1/2 lines both look near-linear to the eye on the scale of the plot (the dashed straight lines almost coincide with the data and with each other for the first two), and no residual, R^2 or logarithmic-derivative plot is given. The ln R axis spans 6.35 to 6.50, so the discrimination is between smooth curves differing by less than 0.01 in ln R. The claim holds for the Arrhenius form; "systematic curvature" in T^-1/2 is not distinguishable by eye.

**Literature.** The T^-1/2 law is Efros-Shklovskii (C-007). Distinguishing exponents needs a wide temperature range.

**Alternatives.** Any weak monotonic upturn.

**Standard practice.** P-24: a quantitative discriminator, and more than one film.

**Strongest reading.** Activated (1/T) behaviour is ruled out for this film in this window; T^-1/4 and T^-1/2 are not separated by the evidence shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** the local-exponent plot for several films over a wider window.

### C-06: VRH range narrows with deposition temperature

**Claim (verbatim).** "As the deposition temperature is increased, the temperature range over which VRH provides a good description of the transport narrows." (Sec. III, p. 5)

**Check.** Fig. 6 shows three unlabelled panels; the caption does not say which film is which or its R□. One of them (ZrN15) was smoothed "to improve fitting accuracy" with the filter unstated. The text gives numbers (about 15 K for room temperature, 8 K for 250 C, nothing above 1.9 K for 500 C). "Narrows" is a statement about three films, without a quantitative criterion for "good description". Table I and the text disagree about deposition temperatures (A-02).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 6 caption (panels unlabelled, one smoothed)

### C-07: reduced disorder with deposition temperature

**Claim (verbatim).** "This change indicates a reduction in disorder with increasing deposition temperature"

**Internal evidence.** An inference from the narrower VRH window of C-06; no R□ against temperature is shown. **Literature.** Ref. 28 (abstract, C-005) reports a falling Tc and a metal-to-dielectric change with colder deposition in MBE ZrN on GaN, which supports the direction; ref. 29 (title only, C-009) could not be read. **Alternatives.** Lower nitrogen retention or oxygen content at higher temperature also reduces resistivity without altering "disorder". **Standard practice.** P-8.

**Strongest reading.** The direction (less resistive transport at higher deposition temperature) agrees with ref. 28; its cause is not isolated.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-005

### C-08: T0 rises with R

**Check.** Fig. 7 (25 films) shows T0 rising from about 6e-5 K at about 15 Ohm/sq to about 0.4 to 0.6 K at about 800 Ohm/sq with scatter of a factor of about 2 to 3 at fixed R; the dashed line is a trend guide. "Monotonically" is a fair description of the trend of the whole set. Caveats that do not change the observation: the fit window is 15 to 50 K in the text and 5 to 50 K in the Fig. 7 caption (P-11, P-16), and the meaning of T0 is in doubt (C-04). The trend is also what a fixed-shape resistance upturn would give.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-09: range of T0

**Claim (verbatim).** "Across the dataset, T0 varies by nearly four orders of magnitude, from ∼ 10−5 to ∼ 10−1 K" (Sec. III, p. 5)

**Check.** Fig. 7 runs from about 6e-5 K to about 0.6 K, which is about four decades, so "nearly four orders" is right; the quoted end points (1e-5 and 1e-1 K) do not match the figure (about 6e-5 and 0.6 K). Cosmetic.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 7

### C-10: disorder-driven localization confirmed

**Claim (verbatim).** "the monotonic scaling of the characteristic hopping temperature T0 with sheet resistance confirms disorder-driven localization as the governing mechanism in the normal state." (Conclusion, p. 6)

**Internal evidence.** The only evidence is the T0 against R trend (C-08). T0 is a fit parameter whose interpretation depends on the VRH identification (C-04). A correlation between R□ and any parameter extracted from the shape of R(T) is expected for any mechanism in which higher resistance goes with stronger temperature dependence (for example weak localization, in which the relative upturn grows with R□). "Confirms" and "governing mechanism" are stronger than a correlation of two quantities derived from the same R(T) data. No independent measure of disorder (mean free path, residual resistivity ratio, composition) is given, and R□ is itself used as the measure of disorder (see C-11).

**Literature.** For granular conductors, the review of Beloborodov et al. (C-006, full text) describes the stretched-exponential temperature dependence as appearing generic for granular arrays, metallic and semiconducting, for which several explanations were advanced; such a temperature dependence therefore does not by itself identify one mechanism.

**Alternatives.** Weak localization, electron-electron interaction, granular tunnelling, composition change, as in C-04.

**Standard practice.** P-8: independent evidence of localization (magnetoresistance in the normal state above Tc, Hall effect, comparison with the Ioffe-Regel limit).

**Strongest reading.** T0 from T^-1/4 fits rises with R□ across the 25 films; whether it measures localization is not established.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 7, Sec. III p. 5 and p. 6; C-006
- **Would settle it:** normal-state magnetoresistance and Hall data in the 15 to 50 K window, and a comparison of kF l with unity.

### C-11: disorder as the primary control parameter

**Claim (verbatim).** "disorder emerges as the primary control parameter governing the crossover from metallic to localized transport in these films." (Sec. III, p. 5)

**Internal evidence.** The control variables actually varied are N2 flow, power and substrate temperature (Figs. 1, 6, 7); "disorder" is not measured separately from R□. Nitrogen content (composition) changes with flow, and composition is not measured. The paper says R□ is used because it is "more consistent at quantifying the resulting film state", which is a statement about R□ as a label, not a measurement of disorder. A claim about "the primary control parameter" requires showing that other variables (composition, oxygen, carrier density) do not control R and Tc independently.

**Literature.** Refs. 28 and 29 (C-005, C-009) concern composition (nitrogen concentration) and growth temperature as parameters.

**Alternatives.** Stoichiometry or oxygen incorporation drives both R and transport form.

**Standard practice.** Composition by RBS or XPS (P-8, P-14).

**Strongest reading.** Higher N2 flow and lower substrate temperature go with higher R□ and more insulating R(T).

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II (no composition measurement), Figs. 1, 6
- **Would settle it:** composition of every film and R□, Tc against composition.

## Group C summary

- Verdicts: 2 Supported, 4 Unsupported, 5 Partially Supported, 0 Contradicted, 0 Cannot Evaluate (C-01, C-08 Supported; C-03, C-04, C-10, C-11 Unsupported; C-02, C-05, C-06, C-07, C-09 Partially Supported)
- Claims that other groups depend on: C-04 (VRH), C-08 (T0 against R)
- Registry changes made in this phase: none
