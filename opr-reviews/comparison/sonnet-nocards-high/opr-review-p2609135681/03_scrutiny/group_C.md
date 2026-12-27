# Group C: Normal-state transport and hopping analysis

### C-01: 150-250 K behaviour described but no data or fit shown

**Check.** No figure shows R(T) above 5 K for the full film set, no fit is shown, and the film or films concerned are not named. The related sentence that the data in this range are 'best described by a monotonic, metallic-like conduction model rather than activated or hopping-based transport' likewise has no fit. Fig. 1 shows R(T)/R(90 K) greater than 1 below 5 K for all films, so the films' resistance rises on cooling at low T even for the superconducting ones.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III p4 (no data shown)
- **Would settle it:** R(T) from 2 to 300 K for representative films, with fits.

### C-02: Crossover between 50 and 150 K asserted, not shown

**Check.** No data, fit or crossover criterion is shown for 50-150 K; the 'breakdown of high-temperature transport models' is not demonstrated. The sentence is missing a word ('150 K 50 K') in the PDF.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III p4 (no data shown)
- **Would settle it:** R(T) over 50-150 K with local-slope analysis.

### C-03: ln R changes 0.14 over the window; T0 far below T, so VRH validity condition fails

**Claim (verbatim).** "In the insulating regime, low-temperature transport is well described by 3D Mott variable-range hopping (VRH)" (Abstract; Sec. III p4-5; Sec. IV; Figs. 5-7)

**Internal evidence.** Fig. 5 plots one unnamed film over an axis spanning about 5-75 K (T^-1/4 from 0.34 to 0.67); the caption and text say 15-50 K. Across that range ln R changes by only 0.14 (6.345 to 6.485), that is, R changes by about 15 %. All three linearizations are nearly straight on that scale, and the paper's discrimination is the statement that T^-1/4 gives 'the most extended linear regime'; no R-squared, residual or log-derivative analysis is shown. Reading the slope of ln R against T^-1/4 in Fig. 5 (about 0.42) gives T0 = slope^4 of about 0.03 K (reviewer estimate from the plot, recomputed; Fig. 7 shows T0 from about 6e-5 to 0.65 K). Mott VRH requires the hopping length to exceed the localization length, a = 0.4 xi (T0/T)^(1/4) (C-009), so T0/T must be much larger than 1. Here T0/T is 6e-4 to 2e-3 at 50-15 K, giving a of about 0.06-0.08 xi, and about 0.02 xi for the smallest T0. The T0 values are therefore not hopping parameters in the sense of the model; the fit just parameterizes a weak resistance rise. The films of Figs. 5-7 have R□ of about 15-1300 ohm/sq at 200 nm (0.3-26 milliohm cm), far from an insulator, and the 6 sccm film of Fig. 1 (R□ not given) is the only one shown to diverge on cooling.

**Literature.** C-009 (full text of an open preprint) gives the most probable hopping length as 0.4 xi (T0/T)^(1/4), which grows with falling temperature. The paper's refs 34-36 on hopping in ZrNx, ZrOxNy and Re-Si are listed but never cited in the text, and ref 36 is a different system; they were not read.

**Alternatives.** Weak localization and electron-electron interaction corrections in a disordered 3D or 2D metal (small, nearly logarithmic or T^-1/2 rises of R); granular-tunnelling (Arrhenius-like) conduction; thermally activated trapping. All give 15 % changes of R. The paper compares only the ES and Arrhenius forms and does not consider these.

**Standard practice.** For hopping, a log-derivative (Zabrodskii) analysis of the local exponent over a range where R changes by at least a decade, T0 compared with the measurement temperatures, and the implied localization length with the film thickness (P-24, P-25). (checklist items P-9, P-11, P-13, P-15, P-24, P-25)

**Strongest reading.** Between about 5 and 75 K a weak, smooth rise of resistance on cooling is fitted by ln R proportional to T^-1/4 a little more closely than by T^-1/2 or 1/T. That the transport is Mott variable-range hopping is not established, and the fitted T0 values are outside the regime where the model applies.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 (change of ln R, slope); paper: Fig. 7 (T0 values against 15-50 K window); C-009
- **Would settle it:** Log-derivative analysis of R(T) over a wider range, with T0 compared with T and the implied localization length.

### C-04: T^-1/4 slightly straighter for one film; no quantitative discrimination

**Claim (verbatim).** "The most extended linear regime is obtained for ln R versus T −1/4" (Sec. III, p4, Fig. 5)

**Internal evidence.** In Fig. 5 the T^-1/4 line follows the data slightly longer than the T^-1/2 and 1/T lines, whose curvature is visible, over a change of ln R of 0.14. Linearity is judged by eye on one film; no fit quality measure, no result for other films and no range-by-range comparison is given. With a 15 % change of R, curvature differences between linearizations are small.

**Literature.** No outside source for the discrimination criterion.

**Alternatives.** Any smooth decreasing function of T fits similarly (see C-03).

**Standard practice.** Quantitative comparison of the three forms over several films (P-11). (checklist items P-9, P-11, P-23)

**Strongest reading.** For one film, T^-1/4 is marginally straighter over about 5-75 K than the two alternatives plotted.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** R-squared or log-derivative comparison for all films.

### C-05: Fit window stated as 15-50 K and 5-50 K; Fig. 5 spans about 5-75 K

**Check.** The fit window for T0 is given as 15-50 K in the text and the Fig. 5 caption, as 5-50 K in the Fig. 7 caption, and the Fig. 5 data extend over about 5-75 K. The text also says VRH holds 'below about 50 K' and to 'about 15 K'. Which window gave the T0 values of Figs. 7 and 8 is therefore not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7 caption; Fig. 5; Sec. III p4-5
- **Would settle it:** State the fit window and give T0 for stated windows.

### C-06: Three unlabelled panels differ in range of linearity; labels and smoothing are not given

**Check.** The three panels of Fig. 6 are not labelled with sample, R□ or substrate temperature, so the text cannot be matched to the panels; the text mentions room temperature, 250 C and 500 C and Table I lists 300-500 C (A-03). The top panel shows a linear region and low-T deviation, the middle an upturn at the low-T end, the bottom a nearly flat ln R. The caption says one film's data (ZrN15) were smoothed before fitting, with no description of the smoothing. 'Good agreement' is by eye.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 6; paper: Table I
- **Would settle it:** Label panels with sample, R□ and temperature; show unsmoothed data.

### C-07: Trend agrees with an MBE ZrN study; one film per temperature and disorder unmeasured

**Claim (verbatim).** "This change indicates a reduction in disorder with increasing deposition temperature, consistent with prior growth studies in which lower deposition temperatures lead to more insulating behavior under otherwise comparable conditions." (Sec. III, p5 (refs 28, 29))

**Internal evidence.** The observation is one film per substrate temperature (Fig. 6). 'Disorder' is not measured by anything other than the same R(T) shape; composition and nitrogen content, which depend on temperature in sputtering, are not measured.

**Literature.** C-005 (abstract, opened): ZrN on GaN by molecular beam epitaxy shows decreasing Tc and a change from metallic to dielectric optical behaviour as deposition temperature is lowered. That supports the cited trend, in a different growth method and substrate. Ref 29 (C-007, record only; its title concerns nitrogen concentration) could not be opened and may not concern deposition temperature.

**Alternatives.** Temperature-dependent nitrogen sticking or oxygen incorporation; differences in stress or grain size; different power or N2 flow on the three films (not stated).

**Standard practice.** Composition and grain structure on films grown at different temperatures with all other parameters fixed. (checklist items P-8, P-28)

**Strongest reading.** Films grown hotter show a narrower VRH-like window and more metallic behaviour (one film each), and the trend agrees in direction with MBE ZrN (C-005). That the change is a reduction in disorder, as opposed to composition, is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 6; C-005
- **Would settle it:** Films at several substrate temperatures with composition data.

### C-08: Fitted T0 rises with R□ over 25 films; this describes a fit parameter, not hopping

**Claim (verbatim).** "with the characteristic temperature T0 increasing monotonically with sheet resistance over four orders of magnitude" (Abstract; Sec. III p5; Fig. 7)

**Internal evidence.** Fig. 7 shows T0 rising from about 6e-5 K at about 15 ohm/sq to 0.4-0.65 K at about 700 ohm/sq (axis ticks read in this review), a span of 4 decades of T0 for 1.7 decades of R□ (the 'four orders' is T0, not R□; see A-07). The trend increases with scatter of about a factor of ten at fixed R□ in the middle of the range (T0 1e-3 to 1e-2 K near 130-260 ohm/sq), and the dashed curve is a quadratic fit in log-log space; 'monotonic' is not tested quantitatively. The text gives the T0 span as about 1e-5 to 1e-1 K; the plotted values are 6e-5 to 0.65 K, so both ends differ from the text by a factor of five or more while the span is similar. T0 is a fit parameter proportional to the fourth power of the log-slope of R(T), so it is expected to rise with R□ for any resistance whose temperature dependence strengthens as R□ grows, whether or not the conduction is hopping (C-03).

**Literature.** No outside source.

**Alternatives.** The trend between two quantities derived from the same R(T) data (R□ and T0) can arise from weak-localization-type corrections that scale with R□.

**Standard practice.** Rank correlation with uncertainty on T0 (P-3, P-21). (checklist items P-3, P-20, P-21)

**Strongest reading.** The fitted T0 rises with R□ across the 25 films of Fig. 7, from about 6e-5 K to about 0.65 K, with scatter.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7

### C-09: Implied localization lengths are comparable to or larger than the film; N(EF) unmeasured

**Claim (verbatim).** "Within the Mott VRH framework, larger values of T0 correspond to reduced localization lengths, making the scaling with R□ consistent with disorder-driven l1 ocalization." (Sec. III, p5)

**Internal evidence.** T0 = 18/(k_B N(EF) xi^3) in Mott VRH, so a larger T0 does imply a smaller xi at fixed N(EF). With the values of Fig. 7, and taking, as an assumption of mine, N(EF) of 1e22 per eV per cm^3, xi would be about 35 nm for T0 of 0.5 K, about 90 nm for 0.03 K and about 600 nm for 1e-4 K (recomputed), that is, from the grain width to three times the film thickness. A localization length larger than the film thickness and the column width does not describe localization within a 200 nm film, and these values cannot be used to infer 'disorder-driven localization'. N(EF) is not measured (no Hall or specific-heat data).

**Literature.** C-009 states that T0 is related to the density of states at the Fermi level and the localization length.

**Alternatives.** Changes of N(EF) or carrier density with nitrogen content change T0 without changing xi.

**Standard practice.** Hall data and N(EF); xi compared with grain and film dimensions (P-25). (checklist items P-24, P-25, P-28)

**Strongest reading.** If VRH applied, larger T0 would mean smaller xi; for the T0 values here the implied xi is not smaller than the grain or the thickness for most films.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Fig. 7; C-009
- **Would settle it:** Carrier density and N(EF) per film and a self-consistent VRH analysis.

### C-10: Disorder is not measured independently of transport; composition changes with N2 flow

**Claim (verbatim).** "In both cases, disorder emerges as the primary control parameter governing the crossover from metallic to localized transport in these films." (Sec. III, p5)

**Internal evidence.** Disorder is represented only by R□ and by T0, both from transport. XRD is said to show no change in crystallinity (A-06), no mean free path, kF*l or Hall data are given, and nitrogen content is not measured: 'nitrogen content' in the text means the N2 flow. Changing N2 flow by a factor of five changes the film stoichiometry.

**Literature.** C-004 (abstract): increasing N2 fraction moves ZrNx films from near-stoichiometric ZrN to mixed phases, including an amorphous ('glass') phase, in the authors' own ref 19; C-006: Zr3N4, an ordered-vacancy compound, is an insulator. Both point to a phase or composition change as a way of reaching insulating films.

**Alternatives.** Stoichiometry or phase change (nitrogen-rich ZrNx, Zr3N4-like), oxygen incorporation, grain-boundary phases. The paper does not measure composition.

**Standard practice.** RBS or XPS composition, Hall carrier density, mean free path (P-28). (checklist items P-8, P-13, P-28)

**Strongest reading.** Substrate temperature and N2 flow change the resistance and the form of R(T) in this film set. That disorder, as opposed to composition, is the controlling parameter is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III p2-5; C-004; C-006
- **Would settle it:** Composition (N/Zr, O/Zr) and Hall data for each film.

### C-11: Fig. 7 does not distinguish superconducting from other films

**Check.** Fig. 7 codes symbols by power density and colour by p(N2); it does not mark which films are superconducting, so the statement cannot be read from the figure. The inference to a 'common disorder-controlled electronic landscape' is not tested.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7 legend
- **Would settle it:** Mark superconducting films in Fig. 7.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 7 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-09
- Registry changes made in this phase: none
