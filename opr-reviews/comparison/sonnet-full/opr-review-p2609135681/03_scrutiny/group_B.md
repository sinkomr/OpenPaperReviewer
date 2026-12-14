# Group B: Normal-state transport and the hopping analysis

### B-01: N2 flow trend

**Check.** Fig. 1 shows an orderly progression: transitions near 2.5 to 3 K for 1.1-2 sccm, none above 1.68 K at 3 sccm, a transition near 0.2 K at 4 sccm, and a rising R(T) with no transition for 6 sccm. The trend agrees with the general ZrNx behaviour the paper cites (refs. 19-22, 29; records match, texts not opened). Fig. 1 plots R(T)/R(90 K) only; absolute R and the Tc criterion are not given.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1

### B-02: Controlled tuning to insulating transport

**Claim (verbatim).** "Variation of growth conditions enables controlled tuning from disordered metallic and superconducting behavior to insulating transport." (Abstract)

**Internal evidence.** Fig. 1 does show Tc falling with N2 flow and one film (6 sccm) with R(T)/R(90 K) rising to about 6 near 0.1 K. All films analysed for hopping (Figs. 5-7) have R between about 15 and 1300 Ohm/sq, far below the superconducting quantum of resistance h/4e^2 (about 6.45 kOhm), and Fig. 5's film changes by about 15% from 53 K to 5 K. 'Controlled' implies a reproducible dependence of R and Tc on growth parameters; Figs. 7 and 8 mix N2 flow, power and temperature, and no repeat growths are described.

**Literature.** Refs. 19-22 and 29 are cited as showing the same trend in reactively sputtered ZrNx; their records match (not opened).

**Alternatives.** The change is also what any nitrogen-stoichiometry series (including oxygen incorporation at higher N2 flow) would show; IBAS-specific control is not demonstrated.

**Standard practice.** A tunable-disorder claim normally shows R and Tc against a controlled parameter with repeat samples, and the lowest-T behaviour of the most resistive films (P-12, P-32).

**Strongest reading.** Raising N2 flow from 1.1 to 6 sccm takes ZrN films from Tc of about 3 K to non-superconducting films with a weak resistance upturn; the control is monotonic in the single series of Fig. 1.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1 shows one weakly insulating film (R(0.1 K)/R(90 K) about 6); Figs. 5-7 analyse films with R below about 1300 Ohm/sq
- **Would settle it:** A table of R(300 K), R(4 K), Tc and N2 flow for all films, with a repeat growth at two N2 flows.

### B-03: Metallic regime 150-250 K

**Check.** Fig. 1 is normalised at 90 K and extends to 5 K; Fig. 5 spans about 5 to 53 K; Fig. 6 plots three unlabelled ln R versus T^-1/4 traces that reach T^-1/4 of 0.25 (about 250 K) but are presented only as VRH linearisations. The 150-250 K metallic regime, the 'monotonic, metallic-like conduction model' and the crossover are described but no model or data are shown. Would settle it: R(T) from 2 to 300 K on a log-T axis for representative films.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1 normalises to 90 K and plots 0-5 K; Fig. 5 spans 5-53 K; Fig. 6 shows three unlabelled ln R versus T^-1/4 traces only
- **Would settle it:** see the check above.

### B-04: 3D Mott VRH describes transport

**Claim (verbatim).** "In the insulating regime, low-temperature transport is well described by 3D Mott variable-range hopping (VRH)" (Abstract; Sec. III pp.4-5; Figs. 5-7)

**Internal evidence.** Fig. 5 shows ln R rising from about 6.35 to 6.49 over T^-1/4 from 0.37 to 0.67 (about 53 K to 5 K); the slope of about 0.48 K^(1/4) gives T0 of about 0.05 K. Over the stated 15-50 K window, (T0/T)^(1/4) runs from about 0.18 to 0.24, so R varies by only about 6%. Fig. 7 gives T0 from about 6e-5 to about 0.7 K, about 1 to 6 orders of magnitude below the fit temperatures. In Mott's law the exponent (T0/T)^(1/4) is meant to be large, with hopping at temperatures well below the energy scale of the localised states. Fig. 5 also shows ln R(T^-1/2) nearly as straight as ln R(T^-1/4), and the fit window is given as 15-50 K, 5-50 K (Fig. 7 caption) and 'below 50 K'. Fig. 6 shows departures and a smoothed trace; fit ranges are not stated.

**Literature.** A survey of Mott variable-range hopping [C-001] describes Mott's law as the low-temperature (large inverse temperature) behaviour of hopping conductivity in strongly localised systems; it does not give a numerical criterion, so the argument above rests mainly on the paper's own numbers.

**Alternatives.** Weak localisation and electron-electron interaction corrections (ln T), grain-boundary tunnelling in a columnar granular film, an Efros-Shklovskii law, or a temperature-dependent metallic background could give the same few-per-cent variation; the paper tests only three one-parameter forms by visual linearity over a factor of about 3 in T.

**Standard practice.** A hopping claim normally shows the logarithmic derivative w = d ln(sigma)/d ln T or a comparable analysis, extracts T0 and localisation length consistently with T < T0, and tests alternatives quantitatively (P-27, P-28, P-26).

**Strongest reading.** Over 15-50 K, a few per cent variation in R fits a T^-1/4 law about as well as a T^-1/2 law and better than an Arrhenius law in one film; the fitted exponent has not been shown to be hopping.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 (ln R changes by about 0.14 over the plotted 5-53 K; about 0.06 over 15-50 K); paper: Fig. 7 (T0 from about 6e-5 to about 0.7 K against a 15-50 K fit window); C-001
- **Would settle it:** Logarithmic-derivative (w-plot) analysis over 2-100 K for all films, with fit windows stated, and the fitted T0 compared with the measurement temperatures.

### B-05: Fig. 5 comparison of three laws

**Check.** In Fig. 5, the Arrhenius curve is clearly curved, the T^-1/2 curve is close to the T^-1/4 curve, and the total ln R change is only about 0.14. 'Most extended' is judged by eye, for one film, without residuals or a goodness-of-fit comparison (P-26). Established narrowly: Arrhenius is disfavoured; Mott versus Efros-Shklovskii is not separated.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** see the check above.

### B-06: VRH window narrows with temperature

**Check.** The panels of Fig. 6 carry no temperature labels, R values or fit ranges; the middle panel has an upturn at low T^-1/4 that the text calls 'deviation below about 8 K'; the caption states that the 'ZrN15' trace was smoothed. Table I gives 300 C to 500 C but the text says room temperature, 250 C and 500 C (P-22). A narrowing range is visible for three films; the number of films and growth conditions behind it are unclear.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Table I versus text on substrate temperatures
- **Would settle it:** see the check above.

### B-07: Reduced disorder at higher temperature

**Check.** Higher substrate temperature normally improves crystallinity and changes nitrogen sticking and oxygen uptake. The paper uses R (and the narrower VRH window) as its only disorder measure, and refs. 28 and 29 were not opened. Reduced disorder is a reasonable reading; it is not separated from composition change.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Fig. 6
- **Would settle it:** see the check above.

### B-08: Disorder as primary control parameter

**Claim (verbatim).** "In both cases, disorder emerges as the primary control parameter governing the crossover from metallic to localized transport in these films." (Sec. III, p.5)

**Internal evidence.** The paper orders samples by R only ('samples are organized and compared using electrical transport metrics'). N2 flow, power and temperature alter stoichiometry, oxygen content, column width and density together; none of these is measured independently except column width (Fig. 3d). No Hall carrier density, residual resistivity ratio or Ioffe-Regel parameter is given, and R of all analysed films stays below about 1.3 kOhm.

**Literature.** Refs. 19-22 and 28-29 are cited for similar trends in ZrNx; their records match but they were not opened.

**Alternatives.** Nitrogen stoichiometry (a doping-like change in carrier density), oxygen contamination (base pressure 1e-7 Torr, a zirconium getter), grain size and density; the paper does not separate these.

**Standard practice.** Disorder-driven claims usually use a measured disorder parameter (kF*l or Ioffe-Regel, sheet resistance against R_Q) and test that carrier density is unchanged (P-23).

**Strongest reading.** Growth conditions systematically change R, Tc and microstructure; 'disorder' is a reasonable label for the R change, but that it is the primary control parameter and drives localisation is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: no independent disorder measure (no kF*l, residual resistivity ratio, Hall density) or composition measurement
- **Would settle it:** Hall density, RRR, composition (N/Zr and O) on each film, and a plot of Tc and the transport regime against kF*l.

### B-09: Range of T0

**Check.** The y-axis of Fig. 7 runs to 1 K and the highest points are near 0.4-0.7 K; the stated upper value is 0.1 K. Four decades is a fair reading of the figure; the written end points are not. T0 carries no uncertainty, and values this small are far below the fit temperatures (see B-04).

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 7 (lowest point about 6e-5 K; highest about 0.7 K)
- **Would settle it:** see the check above.

### B-10: T0 rises monotonically with R

**Claim (verbatim).** "with the characteristic temperature T0 increasing monotonically with sheet resistance over four orders of magnitude" (Abstract; Sec. III p.5; Fig. 7)

**Internal evidence.** Fig. 7 shows an upward trend of T0 with R for 25 films, but films near 200 Ohm/sq differ by about a decade in T0 (about 2e-3 to 1.4e-2 K) and those near 700 Ohm/sq by about a decade (0.06 to 0.7 K), so 'monotonically' is not strict. The R axis covers roughly 15 to 800 Ohm/sq (about 1.7 decades); the four decades is the range of T0. T0 comes from the slope of ln R against T^-1/4 and R from the same curves, so some correlation is built in: a larger low-temperature rise of R both fits to a larger T0 and goes with a larger R.

**Literature.** Not applicable.

**Alternatives.** A trend of T0 with R is expected whenever the same R(T) curves are fitted with a stretched-exponential law, whatever the mechanism, and any monotone change of R with N2 flow would also give it.

**Standard practice.** A correlation claim states the fit method, uncertainties on T0 and a statistic (Spearman or similar) and shows the unprocessed R(T) of the extremes (P-12, P-15).

**Strongest reading.** Across 25 room-temperature films T0 increases with R over about four decades of T0 and about 1.7 decades of R, with scatter and without uncertainties.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 7; R axis spans about 15 to about 800 Ohm/sq
- **Would settle it:** Spearman correlation with T0 uncertainties from the fit window, R(T) curves of the extreme films, and the R-axis range corrected in the abstract.

### B-11: Superconducting films on the same trend

**Check.** Symbols in Fig. 7 encode sputtering power and colour encodes N2 pressure; no marker distinguishes superconducting films, so the statement cannot be read from the figure. The inference to a 'common electronic landscape' is also not tested. Would settle it: mark Tc-bearing films in Fig. 7.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7 symbols encode power and N2 pressure only
- **Would settle it:** see the check above.

### B-12: T0-R scaling confirms localization

**Claim (verbatim).** "the monotonic scaling of the characteristic hopping temperature T0 with sheet resistance confirms disorder-driven localization as the governing mechanism in the normal state." (Conclusion, p.6)

**Internal evidence.** 'Confirms' requires that the T0-R relation exclude alternatives. T0 and R are both outputs of the same R(T) data, so a correlation is expected; T0 values of 6e-5 to 0.7 K are far below the 15-50 K fit window (see B-04), and the authors do not extract the localisation length, density of states or hopping length that would make 'localization' quantitative.

**Literature.** C-001 describes Mott hopping as a low-temperature law in strongly localised systems [C-001]; it does not address a fit with T0 far below T.

**Alternatives.** Granular or columnar tunnelling, weak localisation, and metallic scattering with a nitrogen-dependent residual resistance would also raise both R and the fitted slope.

**Standard practice.** Localisation is usually established by consistent T0, localisation length, hopping length and the temperature regime (P-27), and by magnetoresistance or Hall data.

**Strongest reading.** T0 and R rise together across the films; this fits increasing disorder but does not confirm localisation as the governing mechanism.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-04, B-10
- **Basis:** paper: Fig. 7 values of T0 far below the fit temperatures; T0 and R derived from the same R(T) data; C-001
- **Would settle it:** Localisation length and hopping length from T0, with the T < T0 condition checked, plus a logarithmic-derivative analysis and magnetoresistance in the hopping regime.

## Group B summary

- Verdicts: 1 Supported, 7 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-06, B-08, B-10
- Registry changes made in this phase: none
