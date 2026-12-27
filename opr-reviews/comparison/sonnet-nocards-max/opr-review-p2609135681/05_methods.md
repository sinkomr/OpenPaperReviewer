# Phase 5: Methods deep-dive

This file looks at the methods of arXiv:2609.13568v1 as a whole: eight topics, then the close-out of every Phase 1 checklist item, then the effect on verdicts. Readings of figures are mine (digitised from the PDF renders) and are marked "my reading"; none of them is a number the paper prints unless said so. Sources named as [C-0nn] are in the citations table (`citations.json`; the table in Appendix B of the synthesis).

## Topic 1: Film growth, composition and the missing no-beam control

**What the paper does.** Sec. II and Table I (p. 2): 200 nm ZrN on high-resistivity (100) Si in a commercial UHV sputtering system, base pressure 1 x 10^-7 Torr; 3 in Zr target; argon fixed at 30 sccm and nitrogen varied (1.1 to 6.0 sccm in Fig. 1), with the nitrogen supplied only through an end-Hall ion source at 100 eV and 0.5 A (about 70 mW/cm2). The text gives power densities of 3.18 to 4.82 W/cm2; Table I and the legends of Figs. 7 and 8 include 2.41 W/cm2 (A-06). The substrate temperature was varied "for some samples"; Table I prints "300 C to 500 C" while the text and captions describe room-temperature, 250 degrees C and 500 degrees C films (A-07). Thickness is 200 nm by profilometer, with no uncertainty (A-05). No film was grown without the ion beam, no composition (N/Zr ratio, oxygen) was measured, and the films are identified in the figures only by nitrogen flow (Fig. 1), by a power legend (Figs. 7 and 8) or not at all (Figs. 2 to 6).

**What standard practice requires.** A statement about what the ion beam does needs a no-beam film grown in the same chamber at the same flow and power; the TiN and NbN studies the paper cites for IBAS both make that comparison [C-001, C-002]. For ZrNx, nitrogen content sets Tc and the degree of insulation (a superconducting dome with a strongly insulating phase for x above 1) and is measured, in [C-003] by EDX. A deposition-temperature series is run with the other parameters fixed and labelled [C-005]. A table lists every film with its growth parameters and results.

**Assessment.** Gap. Nothing separates the effect of the beam from that of flow, power, temperature or nitrogen content; flow and power change together across the films of Figs. 7 and 8, so the control parameter of each trend is not identified; composition is not measured although it is the variable that [C-003] shows controls ZrNx. The sheet resistance of the least resistive films implies resistivities of about 0.3 mOhm cm (14.5 Ohm/sq, my reading of Fig. 7, times 200 nm) to 1.1 mOhm cm (52.8 Ohm/sq of Figs. 2 and 3), which is some 25 to 90 times the room-temperature resistivity of epitaxial ZrN of 12.0 microOhm cm [C-012]; the paper does not discuss this, and it points to nitrogen-rich, oxygen-containing or porous films. The base pressure is also 20 times higher than that of the same group's TiN work (5 x 10^-9 Torr) [C-001]. Sound: target, gas flows, deposition pressure, ion energy and current, distances and geometry are stated at a normal level of detail, and the thickness was checked ex situ.

**Claims affected.** A-02, A-06, A-07, A-08, B-01, B-04, C-07, E-06, G-01, G-04, G-05.

**What would close it.** A table of every film (flow, power, substrate temperature, thickness, R, Tc); a no-beam series at matched flow and power; N/Zr and oxygen content; a flow series at fixed power and a power series at fixed flow; a labelled deposition-temperature series at fixed flow and power with the R(T) of each film.

## Topic 2: Structural characterisation by XRD and SEM

**What the paper does.** Fig. 2 shows theta-2theta scans of four films (52.8, 266, 788 and 1300 Ohm/sq) with dashed lines at the expected cubic ZrN (111), (200) and (220) positions (33.8, 39.2 and 56.6 degrees); the text reports little change in crystallinity, a shift of the (111) reflection to lower angle as R rises and a (200) peak that strengthens as R falls; the Conclusion reports "strong ZrN(111) texture". No instrument, radiation, step size, alignment or peak-fitting procedure is given, and there are no peak widths or uncertainties. Fig. 3a to c are cross-section SEM images of three films (747, 215 and 52.8 Ohm/sq), assigned by eye to zones T, 2 and 3 of the structure zone diagram [23] (C-06); Fig. 3d plots column width against R for nine films (my count) with no measurement protocol. My reading: the (111) maximum is at 33.73 degrees for three films and 33.57 degrees for the 1300 Ohm/sq film, widths are about 0.4 to 0.55 degrees for all four, the (200) height above background is not monotonic (3.9, 1.8, 2.3 and 2.5 for the four films), the implied change of spacing is 0.2 to 0.5 per cent, and column width falls from about 34 to 21 nm while R rises 24-fold (log-log slope about -6.7).

**What standard practice requires.** A peak shift read as a change of lattice spacing needs a zero or sample-height check, or an internal standard, and an uncertainty. A texture statement needs a texture measure (rocking-curve width, texture coefficient or pole figure) and a comparison film; the same group's TiN paper reports that (111) dominates both its conventional and its IBAS series and states that the beam did not promote any other orientation [C-001]. A zone assignment computes the diagram's variables for each film [23, not read: see C-013]. A column width is a distribution measured over a stated number of columns and locations.

**Assessment.** Gap, with a sound descriptive core. The scans and images are shown, a (111)-dominated pattern is visible in all four scans, and the SEM trend of narrowing columns with rising R is clear in Fig. 3d. What is missing is every quantity needed to turn the descriptions into measurements: peak positions and widths with uncertainties, any texture measure, the SEM measurement protocol, and the diagram variables. The only structural change reported, a shift of 0.07 to 0.16 degrees in one film, is of the size an alignment error can produce. The scale bars of Fig. 3a to c imply apparent heights of about 260, 200 and 195 nm against 200 nm stated (tilted views, so lower bounds; my reading).

**Claims affected.** A-05, C-01, C-02, C-03, C-04, C-05, C-06, C-07, C-08, C-09.

**What would close it.** Instrument and geometry, a zero check, peak positions and widths in a table with uncertainties for every film; rocking curves or texture coefficients; the number of columns measured and their distribution; computed zone variables or removal of the zone labels.

## Topic 3: Resistive transitions, Tc and the upper-critical-field analysis

**What the paper does.** Fig. 1 shows R(T)/R(90 K) for six films at 1.1 to 6.0 sccm; no definition of Tc is given and the 3.0 sccm film was not measured below 1.68 K. Fig. 4a shows R(T) of one film (not identified) at several fields; Fig. 4b plots 15 values of Hc2 against T taken from "the midpoint of the resistive transition at each field" and three fitted forms: the parabola of Eq. (1) labelled BCS/Gorter-Casimir, the orbital dirty-limit WHH form of Eq. (2), and a free-exponent power law (n of about 3.47); quoted R2 are 0.999, 0.983 and 0.968, Hc2(0) is 6.4, 10.9 and 13.0 T and the coherence length is 7, 5.5 and 5.0 nm. The data cover t = T/Tc from 0.64 to 1 and fields up to 5 T; a repeat to 9.8 T "gave similar results" is not shown (D-10). My reading and refits: the plotted points lie 0.2 to 0.4 K above the half-resistance level of the Fig. 4a curves with a drifting criterion (D-04); the free-exponent form gives R2 = 0.9995 with n near 3.2 and an uncertainty of about 0.3, Eq. (1) gives R2 = 0.995 (not 0.968), orbital WHH gives 0.989 (not 0.983), and a full WHH form with Pauli paramagnetism and spin-orbit scattering, with the same number of free parameters as the power law, fits better still (rms 0.20 against 0.27 kOe). At T/Tc of 0.9 and 0.95 the Ginzburg-Landau length xi(T) is 22 and 31 nm for xi(0) = 7 nm (textbook relation, my arithmetic), comparable to the 25 nm columns (F-03).

**What standard practice requires.** The transition criterion is stated and shown on the transition curves, and the same criterion is used throughout [C-001 states its criterion and shows its transitions]. WHH theory includes Pauli paramagnetism and spin-orbit scattering [C-008, C-009], so a test of WHH uses that form, or at least marks the Pauli limit, before concluding that the theory fails. A fit confined to t of 0.64 or more does not constrain the zero-temperature value, so extrapolations carry uncertainties and the models are compared on their extrapolations. A curve labelled with a theory name is the theory's equation for the fitted quantity.

**Assessment.** Gap, with sound parts. Sound: Fig. 4a and 4b are smooth, internally consistent data; the power-law form describes the points well; xi(0) follows from Hc2(0) by the stated formula (7.2, 5.5 and 5.0 nm from 6.4, 10.9 and 13.0 T, recomputed). Gaps: the film is not identified; the stated criterion does not match the plotted points; no uncertainties anywhere; only the orbital limit of WHH is tested, and the "BCS" curve is the type-I parabola, drawn as a different function from Eq. (1); the single Abstract value of 6.4 T is an extrapolation from t of 0.64 or more that other forms (and my refits, 6 to 10 T) do not reproduce.

**Claims affected.** D-01 to D-11, F-03, F-05.

**What would close it.** Identify the film; show R(T, H) with the criterion line drawn; extend Hc2(T) to lower temperature (films were measured to 100 mK); fit the full WHH form with the Pauli limit marked; give uncertainties for n, Hc2(0) and xi(0); show the 9.8 T repeat.

## Topic 4: The variable-range-hopping analysis of R(T)

**What the paper does.** Fig. 5 plots ln R of one 200 nm film against T^-1/4, T^-1/2 and 1/T, with the caption giving a 15 to 50 K window and the axes running over 5 to 50 K; the T^-1/4 form is called "the most extended linear regime", and the text concludes that 3D Mott VRH describes the transport. Fig. 6 shows three films grown at different substrate temperatures, with measured, "smoothed" and Mott-fit traces; the caption says "ZrN15 data was smoothed" and gives no method. Fig. 7 gives T0 for 25 films (my count) from "3D variable-range hopping fits" (5 to 50 K in the caption, 15 to 50 K in the text). No uncertainty is given for any T0, no free exponent or local slope is shown, T0 is not related to a density of states or a localization length, and no source for Mott or Efros-Shklovskii theory is cited. My reading: over 15 to 50 K the film's R rises by about 7 per cent (about 15 per cent over 5 to 50 K; the digitised curve ends near 48 K); the best straight line in ln R against T^-p has p near 0.11 (rms 5.5e-4), against 1.7e-3 for p = 1/4; the logarithmic slope w = -d ln R / d ln T falls only from 0.069 (6 K) to 0.056 (50 K), so that d ln w / d ln T is about -0.10, whereas the Mott form with the fitted T0 would have w falling from 0.084 to 0.050, a slope of -0.25; the fitted T0 is 0.077 K for 15 to 50 K and 0.054 K for 5 to 50 K, so T0/T is only 0.0015 to 0.005. In Fig. 6 the dashed Mott lines coincide with the data only at the low-temperature end, the reverse of the text's "down to ∼ 15 K" and "below ∼ 8 K" (E-05).

**What standard practice requires.** The Mott exponent is tested against a free exponent or a local-slope analysis over a window where ln R varies by a large factor, and the derivation assumes resistances that vary exponentially, so that the weakest link controls [C-010]. T0 is compared with a localization length through the density of states, T0 = 21.2/(kB a^3 N(EF)), and the benchmark study reports T0 of order 10^4 to 10^6 K (T0^1/4 of 11 to 33 K^1/4) [C-011]. Near a disorder-driven superconductor-insulator transition, logarithmic, activated and hopping forms follow one another with hopping only in a narrow range [C-019], and granular metals have their own forms [C-020], so alternatives must be excluded before a Mott exponent is assigned. Smoothing is described and raw data shown beside it.

**Assessment.** Gap, and it is the most consequential one in the paper. Sound: of the three forms plotted in Fig. 5, ln R is most linear against T^-1/4, as stated (E-04), and the T0-R trend of Fig. 7 is a real feature of the plotted values (Topic 5). Gaps: the window has too small a change of R and T0 far below T; a weaker power law or a logarithm fits the plotted data at least as well; T0 is 4 to 10 orders of magnitude below the values in the benchmark study [C-011] and implies a localization length of 26 to 940 nm (for N(EF) of 0.5 to 2 x 10^22 per eV cm3, assumed), comparable to or much larger than the 25 nm columns and not smaller; the smoothing of one film is undescribed; the fit windows differ between caption and text.

**Claims affected.** E-01 to E-10, F-02, F-04, G-02, G-03.

**What would close it.** For every film, a free-exponent and local-slope analysis over the full range and the fit-window dependence of T0; data in a range where ln R changes by a factor of ten or more, or an honest statement that Mott exponents cannot be assigned; a density-of-states estimate (Hall effect or specific heat) to turn T0 into a length; raw beside smoothed data.

## Topic 5: Correlation of T0, R and Tc across films (Figs. 7 and 8)

**What the paper does.** Fig. 7 plots T0 against R for 25 films with a legend by sputtering power; the text states that T0 "increases monotonically" with R over "four orders of magnitude" and is "consistent with disorder-driven localization". Fig. 8 plots Tc against T0 for 17 films and the text states "no systematic dependence" and a "decoupling". No coefficient, uncertainty, confidence interval, test or selection rule is given; the legends of Figs. 7 and 8 disagree on one power (4.82 and 4.39 W/cm2), and it is not stated which films appear in each figure. My reading: the Spearman coefficient of T0 on R is 0.97 (log-log slope 2.4 +/- 0.15, scatter 0.32 decade), with 18 of 300 pairs reversed; five films with R of 600 to 760 Ohm/sq have T0 from 0.058 to 0.68 K (a factor of 12); in Fig. 8 the pooled Spearman coefficient is -0.06 (n = 17, p = 0.83), the group means of Tc for the three power levels are 3.5, 2.7 and 2.2 K, all Tc are at least 2.1 K, and within the lowest-power group Tc falls as T0 rises (r = -0.96, n = 3).

**What standard practice requires.** Report n, the selection rule, the effect size with a confidence interval and the films of each series separately, and look for confounders; a null result from a sample truncated in the response variable (here no films with Tc below 2.1 K) and confounded with a growth parameter carries little weight. A quantity derived from the same R(T) curves as the abscissa is a second summary and not an independent measurement. Tc is related to sheet resistance by a scaling law in thin superconducting films, including NbN [C-018], which the paper does not use although the same group's TiN paper does [C-001].

**Assessment.** Gap, with a sound core. The monotonic rise of T0 with R is a genuine feature of the plotted points in my digitisation, and I count it as supported (E-07). But four decades of T0 correspond to about one decade of T0^1/4, a tenfold change of slope in a window where R varies by 7 to 15 per cent (E-08); T0 and R share a source; the absence of a Tc-T0 trend is shown for a truncated, power-confounded sample without an interval (F-01), and the "decoupling" and its explanation by the ratio of xi to column width (F-02, G-03) rest on further untested steps.

**Claims affected.** B-06, E-07, E-08, E-09, E-10, F-01, F-02, F-03, F-04, G-02, G-03.

**What would close it.** A table of the films in Figs. 7 and 8 (R, T0 with window and uncertainty, Tc, power, flow); Tc against R with the scaling of [C-018]; coefficients with intervals for each growth series; Tc below 2 K shown or the truncation stated.

## Topic 6: Data processing and consistency between figures, text and tables

**What the paper does.** The processing chain from raw data to the headline numbers has four parts. (i) R(T) is normalised (Fig. 1 to R at 90 K), R is quoted without stating at which temperature, and one film is smoothed by an undescribed method (Fig. 6). (ii) Hc2(T) comes from a midpoint criterion that does not match the plotted points (Topic 3). (iii) T0 comes from a fit window that is 15 to 50 K in the text and 5 to 50 K in the Fig. 7 caption. (iv) The abstract and Conclusion quote summary numbers. Cross-checks: the text states a range of "almost three orders of magnitude" of R, against 14.5 to 1300 Ohm/sq (under two decades) in the plotted films (B-05); the power range disagrees between text, Table I and the legends (A-06); Table I's deposition temperature disagrees with the films described (A-07); the Fig. 5 caption window disagrees with its axes; Fig. 6 disagrees with the text (E-05); the statement that superconducting samples fall on the T0 trend cannot be checked because Fig. 7 does not mark them (E-10).

**What standard practice requires.** Each quantity has the same value wherever it appears; each processing step is described so that it can be repeated and the raw data are shown beside the processed data; headline numbers can be recomputed from the figures. Steps interact, so a stated criterion, window or smoothing is reported together with its effect on the result.

**Assessment.** Gap, with sound parts. Sound: the xi(0) arithmetic recomputes; the free-exponent R2 matches; Figs. 1 and 4a show raw transitions. The steps interact in two chains whose uncertainties are not carried: criterion, points, fit form, Hc2(0), xi(0) (D-04, D-06, D-07); and window, T0, correlation with R, "localization" and "decoupling" (E-03, E-07, F-02, G-02). A change in the window or criterion moves n, Tc and T0 by large factors (n by 3.2 to 3.9 and Tc by 3.1 to 2.7 K under a midpoint shift; T0 by 40 per cent under a window change; my reading), while Hc2(0) and xi(0) move by under 5 per cent for a given form.

**Claims affected.** A-05, A-06, A-07, B-05, D-04, D-06, D-07, D-10, E-04, E-05, E-10.

**What would close it.** Correct Table I and the legends; state the temperature at which R is quoted; describe the smoothing and show raw beside smoothed; state windows and criteria once and use them throughout.

## Topic 7: Statistics, replication and uncertainty

**What the paper does.** No figure carries an error bar and no quantity an uncertainty. Goodness of fit is given as R2 only (for three-, two- and one-parameter forms with different numbers of free parameters). Figs. 4 to 6 rest on one film each, not identified; the numbers of films in Figs. 2, 3d, 7 and 8 are not stated. There is no repeated growth under nominally identical conditions, so growth-to-growth scatter is unknown. No statistical test is reported.

**What standard practice requires.** State the unit of replication and the number of independent samples; give effect sizes with intervals; compare fit forms by a criterion that accounts for the number of parameters; disclose the analysis choices (which films, which windows, which models). No outside source is needed for this standard: it is the content of core checklist items P-3, P-4 and P-20 to P-23.

**Assessment.** Gap. With 15 points and three parameters, n and Tc are not constrained (the free-exponent form fits equally well over a range of n); the T0 scatter at fixed R is a factor of 12 for five films, so any interval would be wide; and no film is repeated.

**Claims affected.** B-04, C-01, D-03, D-06, D-07, E-07, F-01, F-02, G-01.

**What would close it.** Uncertainties on every headline quantity with their derivation; repeated films at one set of conditions; the film count per figure; fit comparisons that account for parameter number.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** There is no data-availability statement and no mention of supplementary material or code. The 9.8 T repeat of the Hc2 measurement is described but not shown (D-10). Some films were measured to 100 mK, yet the Hc2 data of Fig. 4 stop at about 2 K.

**What standard practice requires.** A data-availability statement naming where the R(T), Hc2, XRD and SEM data and fit scripts can be found, or why not; supplementary material for results described but not shown.

**Assessment.** Gap. A reader cannot recompute T0, Hc2(0), column widths or peak positions from the paper; I had to digitise the figures, which limits every number I derived from them.

**Claims affected.** D-10 and every claim checked from digitised data (Topics 2 to 6).

**What would close it.** A data and code statement with a repository; the 9.8 T data; per-film R(T) files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability statement | departs | Topic 8; D-10 |
| P-2 | Analysis repeatable from description | departs | Topics 2, 3, 4, 6; C-01, D-04, E-03 |
| P-3 | Uncertainty on headline quantities | departs | Topic 7; D-03, D-06, D-07 |
| P-4 | Uncertainty carried into derived quantities | departs | Topics 3, 7; D-06, D-07 |
| P-5 | Calibration and geometry described | departs | Topics 2, 3; A-05 |
| P-6 | Control comparison for each result | departs | Topic 1; A-02, B-04, G-01 (no film without the beam; expected XRD positions and three alternative forms are shown) |
| P-7 | Windows and exclusions disclosed | departs | Topics 4, 5; E-03, F-01 |
| P-8 | Alternatives tested, not argued | departs | Topics 1, 4, 5; E-03, F-02, F-04, G-02 |
| P-9 | Raw-to-plot steps described | departs | Topic 6; D-04, E-05 |
| P-10 | Raw shown beside processed | complies | Topics 3, 4; R(T), transitions and scans are shown (exceptions: per-film T0 fits, smoothed film) |
| P-11 | Features survive processing changes | departs | Topics 3, 6; D-04, D-06, E-03 |
| P-12 | Tier-3 evidence excludes alternatives | not applicable | no tier-3 claim in the registry |
| P-13 | Independent kinds of evidence | departs | Topics 4, 5; E-03, F-02, G-02 |
| P-14 | Abstract matches body results | departs | Topic 6; B-05, C-01, G-01, G-02 |
| P-15 | Values beyond established limits discussed | departs | Topics 1, 3, 4; D-06, E-03 |
| P-16 | Same value everywhere it appears | departs | Topic 6; A-06, A-07 |
| P-17 | Derived numbers recomputable | departs | Topics 3, 6; D-05, D-11, B-05 |
| P-18 | Figures show what text says | departs | Topics 3, 4, 6; D-04, E-05, E-10, A-05 |
| P-19 | Separate panels show different data | complies | Topic 6 (no repeated traces seen by eye; no image-forensic check made) |
| P-20 | Number of independent samples stated | departs | Topic 7; all figures |
| P-21 | Effect sizes with uncertainties | departs | Topics 5, 7; E-07, F-01 |
| P-22 | Analysis choices disclosed | departs | Topics 5, 7; F-01, E-03 |
| P-23 | Scatter as measurement should give | not enough detail to tell | Topics 5, 7 (no noise estimate for T0 or Tc) |
| P-24 | Hopping window adequate, T0 of usual size | departs | Topic 4; E-03 |
| P-25 | Exponent tested against other forms | departs | Topic 4; E-03, E-04 |
| P-26 | T0 consistent with microstructure | departs | Topic 4; E-09, F-04 |
| P-27 | Hc2 criterion consistent and shown | departs | Topic 3; D-04 |
| P-28 | Full WHH tried before rejecting WHH | departs | Topic 3; D-11 |
| P-29 | Fit range discriminates models | departs | Topic 3; D-06 |
| P-30 | Composition measured and related | departs | Topic 1; G-05 |
| P-31 | Ion-beam effect isolated by control | departs | Topic 1; A-02, G-01 |
| P-32 | Growth parameters separated | departs | Topic 1; B-04, A-08 |

## Effect on verdicts

No verdict changed. The Phase 4 readings and the joint view of the methods confirmed the Phase 3 verdicts; the one change made in the Phase 3 files was a wording change in D-05 (the Bardeen-Cooper-Schrieffer abstract, C-015, was read at abstract level) and in C-06 (the year of [23]), neither of which alters a verdict, severity or confidence.
