# Group E: Normal-state transport: hopping analysis and T0

Passages re-read before writing this group: Sec. III from the 150-250 K paragraph to the Fig. 7 paragraph; Figs. 5, 6, 7 and captions.

### E-01: 150-250 K: weak T dependence of a disordered metallic regime

**Claim (verbatim).** "At higher temperatures, approximately 150–250 K, the resistance exhibits weak temperature dependence characteristic of a disordered metallic regime. ... The data in this temperature range are best described by a monotonic, metallic–like conduction model rather than activated or hopping–based transport." (Sec. III, p. 4)

**Internal evidence.** The 150 to 250 K range is visible only at the left edge of the linearised Fig. 6, and no figure shows R(T) over the full range with a model. No 'metallic-like conduction model' is named or fitted. A weak temperature dependence is not metallic by itself: in my reading the top panel of Fig. 6 (presumably the room-temperature film) has resistance rising on cooling at all temperatures, while the middle and bottom panels have a resistance minimum near 80 K and near 48 K; and in Fig. 1 R(5 K)/R(90 K) exceeds 1 for every film (1.05 to 1.66).

**Literature.** Not applicable.

**Alternatives.** Weak localisation or interaction corrections and granular tunnelling also give a weak, negative temperature coefficient.

**Standard practice.** A statement that a model describes data needs a named model fitted over the stated range, with alternatives compared (P-6, P-24).

**Strongest reading.** Resistance changes little between 150 and 250 K; 'disordered metallic' is a descriptive label.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; paper: Fig. 1
- **Would settle it:** Fit a stated high-temperature model (for example residual resistivity plus Bloch-Grüneisen, or a ln T term) to R(T) of each film over 150 to 250 K and show the residuals.

### E-02: Smooth crossover from disordered metal to hopping between 150 K and 50 K

**Claim (verbatim).** "Between approximately 150 K 50 K, the films undergo a smooth crossover from disordered metallic transport to hopping–dominated conduction. This crossover is marked by a gradual increase in resistivity and a breakdown of high–temperature transport models, rather than by a sharp transition." (Sec. III, p. 4)

**Internal evidence.** No crossover temperature is defined, no high-temperature model is named, so no 'breakdown' is shown. In Fig. 6 (top panel, my reading) the data already depart from the Mott line by about -0.012 in ln R at 50 K and -0.015 at 123 K, so a hopping regime is not entered at 50 K as stated. That conduction below 150 K is 'hopping-dominated' rests on E-03.

**Literature.** Not applicable.

**Alternatives.** A weak logarithmic or power-law increase of resistance on cooling, with no crossover, describes the same curves (E-03).

**Standard practice.** A crossover is located by a defined criterion (a local-slope analysis or a model fitted on both sides) (P-6, P-24).

**Strongest reading.** Resistance rises gradually on cooling; the crossover to hopping is a label that depends on E-03.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 6
- **Would settle it:** A local-slope analysis, -d ln R/d ln T against T from 300 K to the lowest temperature, with the crossover criterion stated.

### E-03: 3D Mott VRH well describes low-temperature transport (15-50 K)

**Claim (verbatim).** "In the insulating regime, low-temperature transport is well described by 3D Mott variable-range hopping (VRH) ... We therefore identify 3D Mott VRH as the dominant conduction mechanism between 15 K and 50 K." (Abstract; Sec. III, Figs. 5-7)

**Internal evidence.** The test is Fig. 5: one film of the 25 in Fig. 7, 5 to 50 K on the axes and 15 to 50 K in the caption. In my digitisation ln R rises by only 0.07 between 50 and 15 K (R up 7%) and by 0.14 between 50 and 5 K (R up 15%; the curve ends near 48 K). Straight-line fits of ln R against T^-p give rms residuals of 1.7e-3 for p = 1/4, 4.4e-3 for 1/2 and 9.4e-3 for 1, but 5.6e-4 for p = 0.10 and 1.4e-3 for ln R against ln T, so the data do not separate the 1/4 power from a weak power law or logarithm; the local exponent -d ln R/d ln T is nearly flat (0.056 to 0.069 from 6 to 50 K) where an ideal Mott law would fall from 0.084 to 0.050. The fitted T0 is 0.054 to 0.077 K for that film and 5.9e-5 to 0.68 K across Fig. 7, so (T0/T)^(1/4) is only 0.03 to 0.46 and a typical hop, (3/8)(T0/T)^(1/4) localization lengths, is 0.01 to 0.23 of one (the Mott derivation needs T0/T above about 50; recalled, not an opened source). With N(EF) of 0.5 to 2e22 per eV per cm³ (assumed), T0 = 21.2/(kB a³ N(EF)) gives a = 26 to 940 nm, above the 21 to 34 nm columns and ξ(0) = 7 nm. Only Efros-Shklovskii and Arrhenius forms are tried, not 2D Mott, logarithmic or power-law forms. Fig. 6 shows the Mott line matching only at the lowest temperatures (E-05), and 'the insulating regime' does not fit a film whose R changes 15% over 5 to 50 K.

**Literature.** C-010 (full text): Mott law log R = (T0/T)^(1/(d+1)) for resistances that 'vary exponentially', so 'the overall resistance will be determined by the weakest link'. C-011 (full text): fitted T0^(1/4) of 11 to 33 K^(1/4) (T0 about 1.5e4 to 1.2e6 K) for Na2IrO3 films, against 0.09 to 0.91 here, so T0 values 4 to 10 orders of magnitude lower. C-019 (abstract only): in TiN near a superconductor-insulator transition, R(T) goes from logarithmic to activated with hopping 'squeezing in between'.

**Alternatives.** Weak localisation and interaction corrections (ln T), a weak power law, or granular transport between columns give similarly small changes of R here; hopping between columns would be quasi-2D or granular, not 3D Mott.

**Standard practice.** A VRH assignment needs a window where ln R varies over several e-folds, a free-exponent or local-slope test of the 1/4 power, T0 values consistent with a localization length, and a stated window criterion (P-24, P-25, P-26).

**Strongest reading.** ln R is closer to linear in T^-1/4 than in T^-1/2 or 1/T, but over a window where R changes by under 15% the 1/4 exponent is not distinguished from a weak power law or logarithm, and the fitted T0 are far too small for hops longer than a localization length.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; paper: Fig. 7; C-010; C-011
- **Would settle it:** Fit ln R = a + b T^-p with p free, against a ln T form, to R(T) of several films down to the lowest temperature, with uncertainties; report T0 with N(EF) and the implied localization length.

### E-04: Fig. 5: most extended linear regime for ln R against T^-1/4

**Check.** Among the three forms plotted, ln R is closest to linear against T^-1/4: straight-line rms residuals of 1.7e-3, 4.4e-3 and 9.4e-3 for T^-1/4, T^-1/2 and 1/T (my fit to the digitised curve). One film only; the caption window (15 to 50 K) differs from the axes (5 to 50 K). Whether this singles out Mott hopping is E-03's question.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-05: Fig. 6: VRH range narrows with deposition temperature (15 K and 8 K)

**Claim (verbatim).** "As shown in Fig. 6, room–temperature deposited films exhibit good agreement with 3D Mott VRH down to ∼ 15 K, while films deposited at 250 ◦ C deviate from VRH behavior below ∼ 8 K." (Sec. III, p. 5; Fig. 6)

**Internal evidence.** Fig. 6 has three stacked panels with no sample, temperature or R□ labels; I take them as the room-temperature, 250 °C and 500 °C films, in the text's order. On the T^-1/4 axis (0.24 to 0.85, i.e. 300 K to 1.9 K) the dashed Mott lines coincide with the data at the low-temperature end: for T^-1/4 above about 0.5 (T below about 16 K) in the top panel and above about 0.57 (T below about 9.5 K) in the middle panel, with departures at higher temperature (my reading). So agreement lies below about 15 K and 8 to 10 K, the reverse of the text's 'down to ∼ 15 K' and 'below ∼ 8 K'. The T0 values of Figs. 5, 7 and 8 are fitted over 15 to 50 K, where the Fig. 6 lines do not follow the data. The 'ZrN15' trace is 'smoothed' by an unstated method.

**Literature.** Not applicable.

**Alternatives.** The text may have its limits reversed by a slip (agreement up to 15 K). That would fit Fig. 6 but contradict the 15 to 50 K fit window and the statement that hopping is hidden below 15 K.

**Standard practice.** Panels are labelled with sample, deposition temperature and R□, and the fitted window is marked (P-9, P-16, P-18).

**Strongest reading.** Fig. 6 shows the Mott lines matching only at low temperature, not in the 15 to 50 K range used for T0; the text's directions are reversed.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; paper: Sec. III, VRH paragraphs
- **Would settle it:** Label the Fig. 6 panels, mark the fit windows, and plot the local slope d ln R/d T^-1/4 against temperature for each film.

### E-06: Reduced disorder with higher deposition temperature, consistent with [28,29]

**Claim (verbatim).** "This change indicates a reduction in disorder with increasing deposition temperature, consistent with prior growth studies in which lower deposition temperatures lead to more insulating behavior under otherwise comparable conditions." (Sec. III, p. 5)

**Internal evidence.** The evidence is Fig. 6 only: three films whose R□, power and nitrogen flow are not given. The 500 °C film is described as predominantly metallic (bottom panel: ln R changes by only about 0.05 over the range and curls up above 50 K, my reading). There is no measurement of disorder, and at higher substrate temperature nitrogen content also changes.

**Literature.** C-005 (abstract only): MBE ZrN on GaN; 'a general trend of decreasing superconducting critical temperature is observed as the deposition temperature is reduced', with a change from metallic to dielectric optical response. Same direction, different growth method and substrate, and it concerns Tc and optics, not hopping transport. C-003 (full text) varies nitrogen content, not deposition temperature, so it does not support the statement as cited.

**Alternatives.** Higher substrate temperature changes nitrogen incorporation (re-evaporation), oxygen content, grain size and strain, so a smaller VRH range need not mean less disorder.

**Standard practice.** A deposition-temperature series is run at fixed flow and power and is labelled (P-32).

**Strongest reading.** Hotter films look more metallic in three unlabelled traces; one cited study (C-005) points the same way and the other (C-003) does not address temperature.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-005; C-003
- **Would settle it:** A series at fixed flow and power with deposition temperature varied, with R□(T), composition and XRD for each film, labelled in Fig. 6.

### E-07: T0 increases monotonically with R□ over four orders of magnitude

**Claim (verbatim).** "...with the characteristic temperature T0 increasing monotonically with sheet resistance over four orders of magnitude." (Abstract; Sec. III, Fig. 7)

**Internal evidence.** In my digitisation of Fig. 7 (25 films, R□ 14.5 to 758 Ω/□) T0 runs from 5.9e-5 to 0.68 K (4.1 decades); the rank correlation is 0.97; 18 of 300 pairs (6%) are out of order; a log-log line has slope 2.4 ± 0.15 with rms scatter 0.32 decades (a factor of 2). For the five films between 600 and 760 Ω/□ T0 ranges over a factor of 12 (0.058 to 0.68 K). 'Monotonically' is therefore a trend with scatter, not strict. The four decades are partly a fourth-power effect: T0^(1/4) ranges only from 0.088 to 0.91 K^(1/4), a factor of 10, and the implied change of ln R across 15 to 50 K is 0.012 to 0.12. T0 depends on the fit window (0.077 K for 15 to 50 K and 0.054 K for 5 to 50 K for the Fig. 5 film), and the Fig. 7 caption says 5 to 50 K while the text says 15 to 50 K. No film lies between 266 and 602 Ω/□.

**Literature.** Not applicable.

**Alternatives.** A relation between T0 and R□ is expected for any set of curves whose overall size and slope vary together, because both come from the same R(T) data (B-06).

**Standard practice.** The fit window is stated and used consistently, T0 is reported with an uncertainty, and the scatter at fixed R□ is shown (P-3, P-21, P-23).

**Strongest reading.** T0 rises with R□ across the 25 films with a log-log slope near 2.4, with scatter of a factor of 2 and local reversals.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7

### E-08: T0 range shows broad tunability of the localization strength

**Claim (verbatim).** "Across the dataset, T0 varies by nearly four orders of magnitude, from ∼ 10−5 to ∼ 10−1 K, demonstrating the ... broad tunability of the localization strength achieved in these systems." (Sec. III, p. 5)

**Internal evidence.** The range of T0 is real (E-07) but is the fourth power of a tenfold change in fitted slope (T0^(1/4) 0.088 to 0.91 K^(1/4)). T0 of 1e-5 to 1e-1 K is 4 to 10 orders of magnitude below T0 in recognised hopping systems (C-011) and implies localization lengths above the column width (E-03). 'Localization strength' is not what T0 is shown to measure here.

**Literature.** C-011 (full text): T0 = 21.2/(kB a³ N(EF)) ties T0 to a localization length a and a density of states; neither is measured here.

**Alternatives.** T0 is the fit parameter of a weakly varying R(T).

**Standard practice.** A localization strength needs a localization length from T0 and an independent N(EF) (P-26).

**Strongest reading.** The fitted T0 varies by four decades, which means the slope of ln R against T^-1/4 varies by a factor of ten; whether that is localization strength depends on E-03.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 7; C-011
- **Would settle it:** Obtain N(EF) (Hall, specific heat or optics) and compute the localization length from T0 for each film; compare with column widths and ξ(0).

### E-09: Larger T0 means shorter localization length: disorder-driven localization

**Claim (verbatim).** "Within the Mott VRH framework, larger values of T0 correspond to reduced localization lengths, making the scaling with R□ consistent with disorder-driven" (Sec. III, p. 5)

**Internal evidence.** T0 = 21.2/(kB a³ N(EF)) is right within the Mott framework (C-011), but it needs N(EF), which is not measured, so a larger T0 could mean a shorter localization length or a smaller density of states. With N(EF) of 0.5 to 2e22 per eV per cm³ (an assumption) the T0 of Fig. 7 give localization lengths of about 26 to 940 nm, larger than the 21 to 34 nm columns and the 7 nm ξ(0), so these films are not shown to be localised on those scales. The T0-R□ scaling is a correlation of two summaries of the same R(T) curves (B-06) and carries no information on a localization length without an independent measurement. 'Disorder-driven' is assumed and not tested.

**Literature.** C-011 (full text): T0 = 21.2/(kB a³ N(EF)).

**Alternatives.** Electron-electron interaction or weak-localisation corrections and granular transport between columns give R(T) with a slope that grows with R□ without a localization length being involved.

**Standard practice.** A claim of disorder-driven localization needs an independent disorder or localization measure (for example k_F l from Hall data) and a Mott law valid in its regime (P-8, P-13, P-24).

**Strongest reading.** Within Mott theory a larger T0 means a shorter localization length at fixed N(EF); whether that applies to these films depends on E-03, which fails.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 7; C-011
- **Would settle it:** Hall measurement of carrier density per film to estimate k_F l, and a measured N(EF) to compute the localization length from T0.

### E-10: Superconducting samples fall on the same T0 trend

**Claim (verbatim).** "Superconducting samples fall on the same trend as non-superconducting films, indicating that superconductivity emerges from a common disorder-controlled electronic landscape rather than from a distinct transport regime." (Sec. III, p. 5)

**Internal evidence.** Fig. 7 does not mark which films are superconducting (symbols give power, colours give p(N2)), so the statement cannot be checked there. Figs. 7 and 8 do not describe the same set: the power legends differ (4.82 against 4.39 W/cm²), the three 4.39 W/cm² films of Fig. 8 have T0 of 0.10 to 0.125 K while the 4.82 W/cm² films of Fig. 7 have T0 up to 0.013 K, and the two most resistive films of Fig. 7 (T0 0.39 and 0.68 K) are not in Fig. 8 (my reading). The sentence also sits uneasily with the later statement that T0 and Tc 'probe spatially distinct regions' (F-04).

**Literature.** Not applicable.

**Alternatives.** A common trend would exist if the least resistive films are the superconducting ones; no non-superconducting film is identified.

**Standard practice.** A comparison of subsets needs the subsets marked in the figure and one table of films behind Figs. 7 and 8 (P-18, P-19).

**Strongest reading.** A Fig. 7 with superconducting films marked would show it; the paper's figures do not.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; paper: Fig. 8
- **Would settle it:** Mark superconducting and non-superconducting films in Fig. 7 and use one table of films for Figs. 7 and 8.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-06, E-07, E-09
- Registry changes made in this phase: none
