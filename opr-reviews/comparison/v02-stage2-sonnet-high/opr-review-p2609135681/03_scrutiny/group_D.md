# Group D: Variable-range hopping analysis

### D-01: Low-temperature transport is well described by 3D Mott VRH

**Claim (verbatim).** "In the insulating regime, low-temperature transport is well described by 3D Mott variable-range hopping (VRH)" (Abstract; pp. 4 to 5; Figs. 5, 6)

**Internal evidence.** (a) Fig. 5, one 200 nm film (R not stated), plots ln R against T^(-1/4) over about 0.37 to 0.67 (about 50 K to 5 K); ln R rises only from about 6.35 to about 6.49, a 15% increase in R over a factor of ten in T. In Mott's form ln R = const + (T0/T)^(1/4) the slope is T0^(1/4), about 0.46 K^(1/4) here, so T0 is about 0.05 K. (b) Fig. 7 gives T0 of about 6e-5 K to about 0.65 K for 25 films, fitted at 5 to 50 K. Then T0/T lies between about 1e-6 and 0.1 and (T0/T)^(1/4) between about 0.03 and 0.6, always below 1. Mott hopping is the regime in which the optimal hop is longer than the localization length: a paper that applies Mott VRH, opened in full in Phase 7, states the criterion that the average hopping distance exceed the localization length, R_M/a = (3/8)(T0/T)^(1/4) > 1 [C-027]; Mott's own paper was confirmed as a record only [C-017]. Here (3/8)(T0/T)^(1/4) is at most about 0.23. With the exponent below 1 the hop would be shorter than the localization length, against the model's own assumption. (c) With the relation T0 = 21.2/(k_B N(E_F) xi^3) as given in [C-027] (other treatments give a coefficient near 18) and an assumed N(E_F) of 1e46 to 1e48 J^-1 m^-3, xi is about 30 to 140 nm for T0 = 0.05 K, above 100 nm for 1e-3 K and about 0.5 to 2 micrometres at 1e-5 K, more than the 200 nm thickness and unlike the 7 nm coherence length (F-07) or 25 nm columns (B-05). (d) The bottom panel of Fig. 6 labels a "3D Mott VRH fit" to a trace whose ln R changes by under 0.01 over 0.4 to 0.85 in T^(-1/4); the slope implies T0 of order 1e-9 K. (e) The window is 15 to 50 K in the text and Fig. 5 caption but 5 to 50 K in the Fig. 7 caption, and the top panel of Fig. 6 is linear only below about 25 K. (f) No residuals, log-derivative analysis or T0 uncertainty is shown.

**Literature.** Validity criterion R_M/a = (3/8)(T0/T)^(1/4) > 1 and T0 = 21.2/(k_B a^3 N(E_F)): [C-027], full text opened in Phase 7. Mott's original paper: record only [C-017].

**Alternatives.** Weak localization or interaction corrections, tunnelling between columns, a grain-boundary barrier; their sizes are not estimated.

**Standard practice.** T well below T0 in the window; log-derivative on log-log axes; T0 with uncertainty (P-24 to P-26, P-11, P-15).

**Strongest reading.** In the Fig. 5 film R rises about 15% on cooling from 50 K to 5 K and ln R is closer to linear in T^(-1/4) than in T^(-1/2) or 1/T: a statement of curve shape. It does not establish Mott VRH: the fitted T0 are about 1 to 6 orders of magnitude below the sample temperatures (T/T0 from about 8 to about 8e5 for the Fig. 7 values and the 5 to 50 K window), and the implied hop and localization lengths contradict the model's assumptions.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 (ln R change 0.14); Fig. 7 (T0 range, 5 to 50 K window); p. 5 text (T0 of 1e-5 to 1e-1 K); Fig. 6 bottom panel; arithmetic as shown; C-027
- **Would settle it:** d ln R / d ln T against T on log axes for each film, with T0 and uncertainty, and a check that T is well below T0 in the window.
- **Summary:** fitted T0 of 1e-5 to 1e-1 K, far below the 5 to 50 K window, with ln R changing 15% or less, cannot show Mott VRH.

### D-02: T^(-1/4) is the most linear of three trial forms

**Check.** In Fig. 5 (one film) the T^(-1/4) line is the straightest, with small curvature below the straight line at the high-temperature end; the T^(-1/2) trace is visibly more curved, the 1/T trace most so; the claim as an observation matches. The three forms differ by only about 0.01 to 0.02 in ln R and no residuals or goodness-of-fit numbers are given; one film only. The plotted window is about 5 to 50 K, not 15 to 50 K as the caption says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 5 shows T^(-1/4) the least curved of three forms for one film; it is an observation about curve shape.

### D-03: T0 increases monotonically with R

**Check.** Fig. 7 (25 room-temperature films): T0 rises from about 6e-5 K at about 15 Ohm/sq to about 0.65 K at about 750 Ohm/sq, along a dashed quadratic guide in log-log space (about 4.0 decades of T0 over 1.7 decades of R, a mean slope of about 2.4 decades of T0 per decade of R, reading uncertainty about 10% in R). At fixed R the points scatter by a factor of 2 to 3 (for example 60 to 70 Ohm/sq, 1.5e-4 to 2.5e-4 K; 150 to 250 Ohm/sq, 2e-3 to 1e-2 K), so the trend is monotonic with scatter and some local reversals. Since T0 is the fourth power of the fitted slope, a monotonic rise of T0 means a monotonic rise of the slope as roughly R^0.6. The abstract's "over four orders of magnitude" is the span of T0, against about 1.7 decades of R. Caveats: the window (5 or 15 to 50 K) and per-film uncertainty are not stated, and the same T0 values do not reappear in Fig. 8 (Q-6).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** the fitted T0 rises with R in Fig. 7 with scatter of a factor of 2 to 3; its physical meaning is judged in D-01.

### D-04: T0 spans nearly four orders of magnitude, showing broad tunability of localization

**Check.** Fig. 7 shows T0 from about 6e-5 to about 0.65 K, four decades. The text says "from ~1e-5 to ~1e-1 K"; the plot's low end is about 6e-5 and its high end about 0.65 K (reading uncertainty about 20% in each). So four decades is right and the quoted end points are not those of the plot. "Demonstrating the broad tunability of the localization strength" requires T0 to measure localization, which D-01 finds not shown; as a fit parameter its range stands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 7 against p. 5 text
- **Would settle it:** localization lengths from an independent probe (for example magnetoresistance or a log-derivative analysis in the proper regime).
- **Summary:** the fitted T0 spans four decades; that this measures localization strength is not shown.

### D-05: Larger T0 means shorter localization lengths

**Check.** In the Mott framework T0 is proportional to 1/(N(E_F) xi^3) (relation as given in C-027; C-017 record only), so larger T0 means shorter xi at fixed N(E_F), and a four-decade T0 range would mean xi varying by about 10^(4/3), about 20 times, at fixed N(E_F). That is the framework's own statement. It does not apply here as D-01 shows, and the xi values that follow from the paper's T0 (D-01 (c)) are not discussed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 7; D-01
- **Summary:** correct as a statement of the model, which D-01 finds not to apply.

### D-06: The T0-R scaling confirms disorder-driven localization as the governing mechanism

**Check.** The only evidence is D-03, a correlation between sheet resistance and a fitted slope. A rise of the fitted slope with R is expected for any series whose R(T) rises on cooling more strongly the more resistive the film, whatever the mechanism, and R is itself the disorder measure (C-07). "Confirms ... governing mechanism" needs a mechanism-specific test (D-01) and a measure of disorder independent of R (C-07).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01, C-07
- **Basis:** paper: Fig. 7; D-01; C-07
- **Would settle it:** a test that discriminates localization from other mechanisms, for example log-derivative analysis and magnetoresistance on films with composition and carrier density measured.
- **Summary:** a correlation of R with a fitted slope confirms no mechanism.

### D-07: Superconducting films fall on the same T0-R trend

**Check.** Fig. 7 marks power density and p(N2) but not which films are superconducting, so the statement cannot be read from the figure. Fig. 8 shows only superconducting films, with T0 of 2e-3 to 0.12 K, a narrower range than Fig. 7, and its T0 values for films of the same power density differ from Fig. 7 (Q-6). The inference to "a common disorder-controlled electronic landscape" adds nothing that can be tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7 legend and symbols; Fig. 8
- **Would settle it:** Fig. 7 with superconducting films marked by Tc.
- **Summary:** Fig. 7 does not distinguish superconducting from non-superconducting films.

### D-08: Identification of 3D Mott VRH as the dominant mechanism at 15 to 50 K

**Check.** The identification rests on the curve shape (D-02) alone and inherits the problems of D-01 (T0 far below T; localization lengths larger than the film thickness; a window that, in the top panel of Fig. 6, includes the curved region above about 25 K; no analysis that separates other mechanisms). The paper's own account of the lowest temperatures, that "the intrinsic hopping behavior is obscured by resistance saturation or the onset of superconductivity" below about 15 K, sits against Fig. 5 and Fig. 7 using data down to 5 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6, 7; D-01
- **Would settle it:** as D-01.
- **Summary:** curve shape alone, with fitted T0 far below the temperatures used, does not identify the mechanism.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (D-04, D-05, D-06, D-08, E-02, E-04, G-01), D-03 (E-02)
- Registry changes made in this phase: D-02 split into D-02 (observation) and D-08 (interpretation) before scoring, and recorded in the registry.
