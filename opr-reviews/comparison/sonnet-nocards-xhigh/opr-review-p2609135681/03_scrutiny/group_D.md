# Phase 3: Group D (normal-state transport and hopping)

Date written: 2026-12-15. Passages and figures re-read for this group: Section III p. 4-5, Figs. 5, 6, 7, Conclusion. Sources opened: Lu et al., Appl. Phys. Lett. 105, 082407, arXiv:1408.6798 (full text) [C-007]; Beloborodov et al., Rev. Mod. Phys. 79, 469, arXiv:cond-mat/0603522 (full text) [C-009]; ref. 28 (abstract) [C-005]; ref. 29 (record only) [C-006]. Values read from plots are approximate. Calculations are in `work/2609.13568v1/calc.py` and are reproduced in `07_verification.md`.

Readings from the figures used below.

- **Fig. 5** (one 200 nm film). ln R runs from 6.345 to 6.485, a change of 0.14 (R changes by 15 percent). The abscissa T^-1/4 runs from 0.375 to 0.67, which is T of 50.6 K to 5.0 K, not the 15 to 50 K of the caption and text (T^-1/4 = 0.508 at 15 K). The straight Mott line has slope 0.475, so T0 = 0.475^4 = 0.051 K, which matches the Fig. 7 values (0.06 to 0.07 K) for the 2.41 W cm-2 films with R□ near 700 Ω/sq.
- **Fig. 6** (three unlabelled panels; the order is assumed to be room temperature, 250 C, 500 C from top to bottom). Top: ln R from 7.31 to 7.69 from 300 K to 3 K, nearly linear from T^-1/4 of about 0.35 to the lowest point (0.76, about 3 K). Middle: ln R has a minimum near 0.33 (80 K); the data lie below the line for T^-1/4 of 0.33 to 0.55 and on it from about 0.58 (9 K) to 0.75 (3 K). Bottom: ln R spans 2.368 to 2.377 (about 1 percent) over 0.4 to 0.85, falling on warming above 0.38.
- **Fig. 7.** T0 runs from about 6×10^-5 K (14 Ω/sq) to about 0.65 K (about 770 Ω/sq): 4.0 decades; the text says "~10^-5 to ~10^-1 K".

### D-01: weak temperature dependence at 150 to 250 K, "disordered metallic regime"

**Check.** No figure is cited. In Fig. 6 the middle and bottom films show R falling on cooling from 300 K (a metallic-like sign) with a minimum near 80 K and 45 K, while the top film's R rises on cooling over its whole range, with no metallic regime. So the statement fits two of the three films shown; for the others the data are not displayed. On a T^-1/4 axis 150 to 250 K occupies a few percent of the width, so the claim cannot be judged closely.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** R(T) from 300 K to base for each film class, plotted on a linear T axis.

### D-02: "smooth crossover from disordered metallic transport to hopping-dominated conduction" (150 to 50 K)

**Check.** Asserted in words. No data, derivative or model is shown for 50 to 150 K, and the "breakdown of high-temperature transport models" is not specified. The paper's own T0 values (D-04) put the fitted regime far above the temperatures where hopping is expected, so "hopping-dominated" is not established either. Only the minima in the Fig. 6 middle and bottom panels (80 K and 45 K) point to a crossover.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4 (no data cited); paper: Fig. 6
- **Would settle it:** d ln R / d ln T over 5 to 300 K for the same films.

### D-03: ln R against T^-1/4 is the most extended linear regime; T^-1/2 and 1/T curve

**Claim (verbatim).** "The most extended linear regime is obtained for ln R versus T −1/4, while the T −1/2 and 1/T representations exhibit systematic curvature over the same interval." (p. 4-5, Fig. 5)

**Internal evidence.** For the one film in Fig. 5 the T^-1/4 plot is straighter than the other two, and the 1/T plot is clearly curved. The comparison is by eye. All three plots span a change of 0.14 in ln R; the T^-1/2 curve departs from its line by only about 0.01 in ln R (7 percent of the range), with no residuals, R² or uncertainties shown. The abscissa covers 5 to 50 K while the caption and text say 15 to 50 K (and the Fig. 7 caption says 5 to 50 K). Only one film is shown; other exponents (1/3, a logarithmic form) are not tried, and the logarithmic-derivative (Zabrodskii) method used by Lu et al. is not applied [C-007].

**Literature.** Granular and weakly localised films show logarithmic or Efros-Shklovskii-like conductivity over narrow ranges [C-009].

**Alternatives.** Weak localisation and electron-electron interaction corrections, and granular-metal behaviour, also give weak, smooth resistance rises; the paper does not test whether such forms (logarithmic, other exponents) fit as well over a 15 percent change in R.

**Standard practice.** Hopping exponents are determined over a large resistance range, from a logarithmic derivative, with several films and a stated window (P-10, P-19, P-24, P-25).

**Strongest reading.** For one film, over 5 to 50 K, ln R is more nearly linear in T^-1/4 than in T^-1/2 or 1/T; the discrimination rests on deviations of about 0.01 in ln R.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; paper: Fig. 5 caption and p. 4 (window 15 to 50 K) against the Fig. 5 abscissa and Fig. 7 caption (5 to 50 K)
- **Would settle it:** The logarithmic derivative w = d ln R / d ln T for several films, over the stated window.

### D-04: "3D Mott VRH" describes the low-temperature transport (H-4)

**Claim (verbatim).** "In the insulating regime, low-temperature transport is well described by 3D Mott variable-range hopping (VRH)" (Abstract; Section III p. 4-5: "We therefore identify 3D Mott VRH as the dominant conduction mechanism between 15 K and 50 K."; Conclusion p. 6)

**Internal evidence.** Mott's theory requires the hopping distance to exceed the localisation length, R_M/a = (3/8)(T0/T)^(1/4) > 1 (Lu et al. eq. 2: "the average hopping distance RM must be larger than the localization length a") [C-007]. That needs T0/T > (8/3)^4 = 50.6. The paper's fitted T0 are at most about 0.65 K (Fig. 7; the text gives up to about 0.1 K) and the fitting temperatures are 5 to 50 K, so T0/T is between 10^-6 and 0.13 and R_M/a is between about 0.01 and 0.23 (0.07 to 0.12 for the Fig. 5 film, T0 = 0.05 K). The hopping energy (1/4)k_B T (T0/T)^(1/4) is 4 to 8 percent of k_B T for the Fig. 5 film. At 5 K the condition needs T0 of about 250 K, 400 times the largest value in Fig. 7. I reproduced T0 = 0.05 K independently from the slope of Fig. 5, so the T0 values are not a units slip. By the paper's own numbers the fitted regime is not variable-range hopping. This is also what Fig. 5 shows: R changes by 15 percent over the window, a weakly temperature-dependent film (R of about 0.6 kΩ). The Fig. 6 fits are similar: the bottom panel's "fit" is a nearly flat line (R changes by 1 percent), the middle panel's line fits only 3 to 9 K. Outside the fitted windows, the text (15 K, 8 K) and the figure (linearity to 3 K at room temperature; deviations at the high-T end at 250 C) disagree (D-05). The abstract's "insulating regime" is also at odds with the films used: the T0 of Fig. 8 come from the same fits on films with Tc of 2.1 to 3.8 K, and no hopping analysis is given for the strongly insulating Fig. 1 film.

**Literature.** Lu et al. state the criterion and compute localisation lengths from T0 to check it [C-007]. Granular-metal theory gives other low-temperature forms (logarithmic, Efros-Shklovskii-like) for films of this kind [C-009].

**Alternatives.** Weak localisation and electron-electron interaction corrections; granular-metal conduction (the film is columnar, B-06); activated conduction through boundaries; superconducting fluctuations above Tc. The paper tests only the exponents 1/4, 1/2 and 1 (D-03).

**Standard practice.** State and check Mott's condition, use a logarithmic-derivative analysis over several decades of R, and test the alternatives (P-7, P-10, P-23, P-24, P-25).

**Strongest reading.** Over 5 to 50 K the resistance of one film changes by 15 percent and is approximately linear in T^-1/4; this is a parametrisation of a weakly T-dependent resistance, not evidence of Mott variable-range hopping.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 7 (T0 up to about 0.65 K); paper: Fig. 5 and caption (window, slope, ln R change 0.14); C-007
- **Would settle it:** Zabrodskii analysis of the lowest-temperature data of the most resistive films (T well below T0 or with R/a computed from a measured N(EF)), showing R_M/a > 1.

### D-05: fit windows against deposition temperature (Fig. 6)

**Check.** The text says room-temperature films agree with VRH "down to ∼ 15 K" and films at 250 C "deviate from VRH behavior below ∼ 8 K". In the middle panel the opposite occurs: the data follow the line at the low-temperature end (3 to 9 K) and depart from it at the high-temperature end (above about 10 K). In the top panel the data stay on the line down to the lowest plotted point (3 K), below 15 K. The panels carry no labels, so the assignment of panels to deposition temperatures is itself inferred; the bottom panel (the "smoothed" film, ln R varying by 1 percent) is nearly flat. The sentence's limits are not the limits visible in the figure.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6 (middle and top panels); paper: p. 5 (the sentence)
- **Would settle it:** Labelled panels with the film, deposition temperature, fit window and raw (unsmoothed) data.

### D-06: 500 C films show little 3D Mott VRH above 1.9 K, mostly metallic

**Check.** The bottom panel of Fig. 6 shows ln R within 1 percent over 0.4 to 0.85 (about 39 K to 1.9 K), a decrease on cooling at T above about 45 K (metallic) and a weak rise below that of the order of the visible noise. The data shown are smoothed (the caption says "ZrN15 data was smoothed to improve fitting accuracy"), the method is not given, and the raw data are drawn under the black line. "Predominantly metallic" is a fair description.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-07: the Fig. 6 change indicates reduced disorder with higher deposition temperature

**Check.** Three films (room temperature, 250 C, 500 C) show a progressively smaller resistance rise on cooling in Fig. 6 (ln R rising on cooling by about 0.38 from 300 K to 3 K, 0.08 from the minimum at 80 K, and 0.01 from the minimum at 45 K), consistent with the usual picture that higher deposition temperature gives less resistive nitride films. The abstract of ref. 28 reports for ZrN on GaN that Tc decreases and the optical behaviour goes from metallic to dielectric as deposition is made colder [C-005]; ref. 29 was available only as a record and its title concerns nitrogen concentration [C-006]. "Disorder" is not measured separately (N/Zr, oxygen), so the sentence is a reading of R(T).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-08: disorder is "the primary control parameter" for metal-to-localised crossover (title claim)

**Claim (verbatim).** "In both cases, disorder emerges as the primary control parameter governing the crossover from metallic to localized transport in these films." (Section III, p. 5)

**Internal evidence.** What is shown is that two growth variables, nitrogen flow and substrate temperature, change R□ and the T-dependence of R. That "disorder" is what they change, and that it is primary, would need a measure of disorder separate from R□ and a comparison with other things nitrogen flow and temperature change. The films' composition is not measured (N/Zr, oxygen), XRD changes are small (B-02) and the column width (B-07) changes by a factor 1.6 against a factor 25 in R□. The "localised" end of the crossover rests on D-04, which fails.

**Literature.** Ref. 19 (abstract) reports that increasing N2 fraction changes ZrNx from stoichiometric ZrN to mixed ZrN and glassy alpha-ZrNx [C-003], i.e. changes of phase and stoichiometry; ref. 28 gives a Tc and optical trend with growth temperature [C-005].

**Alternatives.** Change of composition or phase (N-rich ZrNx), oxygen uptake, density and boundary barrier (granular transport), and carrier density, each of which also raises R□ with nitrogen flow. None is measured (P-7, P-29).

**Standard practice.** Disorder is measured, for example by residual resistivity ratio and mean free path, and composition is checked on the same films.

**Strongest reading.** Nitrogen flow and substrate temperature control R□ and the sign of dR/dT of these films; the underlying cause is not identified.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 6, 7 (R□ and R(T) change with the variables); paper: Fig. 3(d) and Fig. 2 (small structural changes)
- **Would settle it:** N/Zr and O content by XPS or RBS, and RRR with mean free path, on the same films as Fig. 7.

### D-09: T0 rises monotonically with R□ over four orders of magnitude (H-5)

**Claim (verbatim).** "with the characteristic temperature T0 increasing monotonically with sheet resistance over four orders of magnitude." (Abstract; p. 5, Fig. 7)

**Internal evidence.** Fig. 7 shows 25 films from about 14 to 770 Ω/sq with T0 from 6×10^-5 to 0.65 K (4.0 decades); the trend is increasing with R□, with scatter at fixed R□ of a factor of 3 to 10 (for example T0 of 1.2×10^-3 to 4×10^-3 K near 130 Ω/sq; 2×10^-3 to 1.5×10^-2 K near 220 to 250 Ω/sq), so "monotonic" holds for the trend, not point by point. There are no error bars. T0 = (slope of ln R against T^-1/4)^4, so four decades in T0 are one decade in slope: the span is compressed by the fourth power. The text gives the range as 10^-5 to 10^-1 K whereas the figure runs 6×10^-5 to 0.65 K, and the window is 5 to 50 K in the caption and 15 to 50 K in the text. No point at 1300 Ω/sq (Figs. 2, 3d) appears in Fig. 7, whose axis ends near 800 Ω/sq.

**Literature.** Not cited.

**Alternatives.** The correlation also arises for any mechanism that makes R(T) steeper at higher R□ (D-04).

**Standard practice.** Report T0 with fit uncertainties and window sensitivity (P-3, P-10).

**Strongest reading.** The fitted slope parameter T0 of 25 films rises with R□ across about four decades, with scatter of a factor 3 to 10.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-10: larger T0 means reduced localisation length, consistent with disorder-driven localisation

**Claim (verbatim).** "Within the Mott VRH framework, larger values of T0 correspond to reduced localization lengths, making the scaling with R□ consistent with disorder-driven l1 ocalization." (Section III, p. 5)

**Internal evidence.** The framework requires T0/T above about 50 (D-04). The relation is T0 = 18/(k_B a³ N(EF)) [C-007], so T0 also moves with the density of states N(EF), which is not measured. With N(EF) of 10^47 J^-1 m^-3 (the value Lu et al. assume), the paper's T0 imply a = 27 nm at 0.65 K, 57 nm at 0.07 K and 600 nm at 6×10^-5 K; with 10^49 J^-1 m^-3, a = 6, 12 and 130 nm. For T0 below about 1.6×10^-3 K (about nine of the 25 films in Fig. 7 at N = 10^47) a exceeds the 200 nm film thickness, which contradicts the three-dimensional assumption, and at N = 10^47 a exceeds the 25 nm column width for every film.

**Literature.** As in D-04 [C-007].

**Alternatives.** Changes of N(EF) or of the exponent, or conduction not of the hopping type.

**Standard practice.** Compare a from T0 with an independent length (mean free path, thickness, column width) (P-14, P-23).

**Strongest reading.** If the framework applied, larger T0 at fixed N(EF) would mean shorter a; as computed, the implied lengths are not consistent with a three-dimensional hopping picture for a large part of the set.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Fig. 7; C-007
- **Would settle it:** N(EF) (heat capacity or Hall data) for the same films, with a derived from T0 and checked against thickness.

### D-11: superconducting samples fall on the same T0-R□ trend, so a common disorder landscape

**Check.** Fig. 7 does not mark which films are superconducting, so the statement cannot be read from the figure. Fig. 8 lists 17 films with Tc, against 25 in Fig. 7, and the Fig. 2 caption says only the 788 Ω/sq film is superconducting; which films of Fig. 7 these are is not stated. The inference that superconductivity emerges "from a common disorder-controlled electronic landscape" also does not follow: lying on one T0-R□ curve says that the same fitting procedure gives T0 rising with R□.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7 (no distinction of superconducting films); paper: Fig. 8
- **Would settle it:** Fig. 7 with superconducting films marked and Tc given for each.

### D-12: scaling of T0 with R□ "confirms disorder-driven localization as the governing mechanism" (H-11)

**Claim (verbatim).** "the monotonic scaling of the characteristic hopping temperature T0 with sheet resistance confirms disorder-driven localization as the governing mechanism in the normal state." (Conclusion, p. 6)

**Internal evidence.** The evidence is the D-09 correlation. T0 is a parameter of a fit and R□ is the resistance of the same film, so a rise of one with the other is expected whenever more resistive films show a steeper R(T), by any mechanism. It does not confirm a mechanism; it is not an independent measurement (P-12). The mechanism it would confirm (Mott hopping, D-04) fails, and the implied localisation lengths exceed the film thickness for many films (D-10). "Confirms" and "governing mechanism" are stronger than any figure supports (P-13).

**Literature.** The review of granular systems treats the insulating behaviour of columnar or granular films as set by intergrain coupling [C-009].

**Alternatives.** Weak localisation and interaction effects, boundary-limited granular transport, changes of composition or carrier density (D-08).

**Standard practice.** A localisation claim needs independent evidence such as a diverging low-temperature resistance, a hopping analysis satisfying Mott's condition, and magnetoresistance of the expected sign and form (P-7, P-12, P-23).

**Strongest reading.** Fitted T0 values rise with R□, and the films' resistance rises on cooling more steeply as R□ increases; the mechanism is not identified.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Fig. 7; paper: Fig. 5; C-007
- **Would settle it:** A low-temperature (T well below T0 and below 5 K) R(T) for the most resistive films showing a stretched-exponential divergence with R_M/a above 1, with magnetoresistance.

## Group D summary

- Verdicts: 3 Supported (D-06, D-07, D-09), 3 Partially Supported (D-01, D-03, D-08), 4 Unsupported (D-02, D-10, D-11, D-12), 2 Contradicted (D-04, D-05), 0 Cannot Evaluate (12 claims)
- Claims that other groups depend on: D-04 (D-10, D-12, E-02, F-01), D-09 (D-10, D-11, D-12), D-08 (F-02).
- Registry changes made in this phase: none. The planned verdict for D-07 changed from Partially Supported to Supported (the sentence is a reading of three R(T) curves, supported by the opened abstract of ref. 28); reasons in `07_verification.md`.
