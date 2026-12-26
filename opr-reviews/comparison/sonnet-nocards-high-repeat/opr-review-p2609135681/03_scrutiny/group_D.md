# Group D: Normal-state transport and hopping

Numbers in this group that the review derived from the figures are marked "read from Fig." and are approximate (pixel-level readings of the plots).

### D-01: 150-250 K weakly temperature-dependent disordered metal

**Check.** No figure shows resistance above 50 K except the normalisation at 90 K in Fig. 1; the 150-250 K regime and its description are asserted without data (P-10, P-18). The Methods say most films were measured from 300 K.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III p. 4; Figs. 1-8
- **Would settle it:** R(T) from 300 K to 3 K for representative films.

### D-02: Smooth crossover from metallic to hopping between 150 K and 50 K

**Check.** Same gap as D-01: no 50-150 K data are shown, and "breakdown of high-temperature transport models" names no model or fit. The sentence also lacks a dash ("150 K 50 K").

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III p. 4
- **Would settle it:** R(T) over 50-150 K with the models tested.

### D-03: Low-temperature transport well described by 3D Mott VRH

**Claim (verbatim).** "In the insulating regime, low-temperature transport is well described by 3D Mott variable-range hopping (VRH)" (Abstract)

**Internal evidence.** Fig. 5 (one unnamed 200 nm film, R not given) plots ln R against T^-1/4, T^-1/2 and 1/T. On the T^-1/4 axis the data run from T^-1/4 of about 0.38 to 0.67, i.e. T of about 50 K down to 5 K (not 15-50 K, as the caption says), and ln R changes only from about 6.35 to 6.49: the resistance rises by about 16 % (e^0.145 = 1.16) over a factor of ten in temperature. The slope of ln R against T^-1/4 is about 0.49 K^1/4, giving T0 of about 0.49^4 = 0.058 K, which agrees with the T0 range of Fig. 7. With T0 about 0.06 K and T between 5 and 50 K, T0/T lies between 1e-3 and 1e-2, so the exponent (T0/T)^1/4 in the Mott law is only 0.19-0.33. The standard hopping length in the Mott picture is (3/8)(T0/T)^1/4 times the localization length, which here is 0.07-0.12 (the formula is recalled and not verified in this run, C-015); a hopping length smaller than the localization length means the variable-range picture does not apply. The Fig. 7 values T0 of 1e-5 to 0.7 K are all far below the 15-50 K window, so the same objection holds for every film. The three linearizations differ by small curvature on a tiny resistance change, with no fit statistic (D-05). Fig. 6 shows three films at different substrate temperatures; one dataset was "smoothed to improve fitting accuracy" with no method given, and panels are unlabeled.

**Literature.** The Mott 3D law ln R ~ (T0/T)^1/4 and its validity condition are textbook material [C-015] (unverified: the abstract opened does not contain the criterion); the Efros-Shklovskii law is from [C-019]. The paper cites neither. Related ZrNx hopping papers (refs. 32-36) are in the list but not cited.

**Alternatives.** A resistance rise of 16 % on cooling by a factor of ten in T is ordinary for weak localization plus electron-electron interaction corrections in disordered 3D metals, for a residual-resistance contribution, or for a simple thermal-activation or power-law form. None is tried (P-8, P-26). Two-fluid conduction through grain boundaries in a columnar film is another. The T^-1/2 linearization, whose differences from T^-1/4 are small in Fig. 5, is also not excluded by any quantitative test.

**Standard practice.** A VRH claim normally shows the local activation energy (reduced-activation-energy or w(T) analysis) over a wide range of R, a consistent localization length from T0, and a resistance change spanning several orders of magnitude (P-8, P-26).

**Strongest reading.** For one film between 5 and 50 K, ln R is closer to linear in T^-1/4 than in 1/T; the hopping mechanism itself, and the "insulating regime" label, are not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. 6, Fig. 7, Sec. III pp. 4-5; C-015 (unverified); C-019
- **Would settle it:** a local-activation-energy analysis of several films over a wide temperature range, with weak-localization and interaction fits as competitors.

### D-04: 3D Mott VRH is the dominant mechanism between 15 K and 50 K

**Claim (verbatim).** "We therefore identify 3D Mott VRH as the dominant conduction mechanism between 15 K and 50 K." (Sec. III)

**Internal evidence.** The only evidence is Fig. 5 (D-05) for one film. The hopping criterion calculated in D-03 is not met, and the resistance change over the window is a small fraction. The window given (15-50 K) differs from the plotted one (5-50 K) (D-07). "Dominant mechanism" is a stronger statement than "best of three linearizations".

**Alternatives.** As D-03; none excluded.

**Strongest reading.** Of three forms tried, ln R versus T^-1/4 looks most linear for one film.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Sec. III p. 5
- **Would settle it:** the analysis named in D-03.

### D-05: T^-1/4 gives the most extended linear regime

**Check.** In Fig. 5, the 1/T curve is clearly curved; the T^-1/2 curve is nearly parallel to the T^-1/4 curve, with slight upward curvature. The ranking is visible by eye for 1/T and weak for T^-1/2; no fit range or goodness-of-fit is given, and the vertical span is 0.14 in ln R, so differences between T^-1/4 and T^-1/2 are within what small systematic errors could change. Established: 1/T is disfavoured; Mott and Efros-Shklovskii are not quantitatively separated.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium

### D-06: VRH range narrows as deposition temperature rises

**Check.** The text gives agreement with Mott VRH "down to ∼ 15 K" for room-temperature films, deviation "below ∼ 8 K" for 250 ◦C films, and "little evidence ... above 1.9 K" at 500 ◦C. A deviation only below 8 K means VRH holds over 8-50 K for the 250 ◦C films, a wider range than 15-50 K for room temperature, so the 250 ◦C step does not show narrowing unless the upper limit also moved, which is not stated. The 500 ◦C film does show little temperature dependence (Fig. 6 lowest panel, ln R flat to about 0.02). Fig. 6 panels are not labeled by substrate temperature and Table I's temperatures conflict (B-03).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 5; Fig. 6; Table I

### D-07: T0 extraction window

**Claim (verbatim).** "Figure 7 measures the the Mott VRH characteristic temperature T0, extracted from low-temperature fits (15–50 K)" (Sec. III, p. 5)

**Internal evidence.** The Fig. 7 caption says "(5–50 K)", Sec. III line after Fig. 8 says "15–50 K range" for Tc versus T0, and the Fig. 5 caption says 15-50 K while its data run to about 5 K. Sec. III also states that below about 15 K "the intrinsic hopping behavior is obscured by resistance saturation or the onset of superconductivity", which would invalidate a 5-50 K fit for superconducting films.

**Strongest reading.** T0 was extracted over a window between 5 and 50 K at its lower end; which one is unclear.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III p. 5 vs Fig. 7 caption, Fig. 5 caption and axes
- **Would settle it:** the window used for each film's T0, and T0 recomputed over both windows.

### D-08: Sheet resistance spanning almost three orders of magnitude

**Check.** R□ values given: 52.8-1300 ohm/sq (Fig. 2), about 50-1300 (Fig. 3d), about 25-700 (Fig. 7, read from the log axis with its single tick at 100 ohm/sq): at most a factor of about 50, i.e. 1.7 orders. A third decade is not shown for any film; the insulating films of Fig. 1 (4 and 6 sccm) have no absolute R given.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 2; Figs. 2, 3d, 7

### D-09: T0 increases monotonically with R□ over four orders of magnitude

**Claim (verbatim).** "with the characteristic temperature T0 increasing monotonically with sheet resistance over four orders of magnitude." (Abstract)

**Internal evidence.** In Fig. 7, T0 runs from about 6e-5 K to about 0.7 K (4.1 decades) while R□ runs only from about 25 to about 700 ohm/sq (1.4 decades); the "four orders" belongs to T0, not to R□ (D-08). The log-log slope averages 2.8. The trend is increasing overall but not strictly monotonic: at R□ of about 130-230 ohm/sq T0 ranges from about 2e-3 to 1.2e-2 K (factor 6), and the group at 500-700 ohm/sq spans 0.06 to 0.7 K. Both T0 and R□ come from the same R(T) measurement; a film whose R rises more on cooling has a larger T0 and is typically a more resistive film, so some correlation is expected without any localization (P-8). Fig. 8's T0 values for the 4.39 W/cm2 films (about 0.1 K) are not found among the 4.82 W/cm2 films of Fig. 7 (all at or below 0.012 K) (Q-9), so which films and fits underlie the plots is unclear (P-19).

**Literature.** None needed beyond D-03.

**Alternatives.** As D-03 (a smooth increase of fractional resistance rise on cooling with R□).

**Standard practice.** A scaling claim comes with an uncertainty for each T0 and a statement of how many independent films (P-3, P-20, P-21).

**Strongest reading.** Across about 25 films, fitted T0 increases with R□ with large scatter.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Fig. 8; Sec. III pp. 4-5
- **Would settle it:** T0 with uncertainties and the film list behind Figs. 7 and 8.

### D-10: Larger T0 means shorter localization length, consistent with disorder-driven localization

**Check.** In Mott theory T0 is inversely proportional to the cube of the localization length times the density of states (recalled; C-015 unverified), so the inference is standard if VRH applies, which D-03 does not establish. "Consistent with" is a weak test here because T0 and R□ derive from one curve. No independent localization-length measurement is offered.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-03

### D-11: T0 spans nearly four orders of magnitude, 1e-5 to 1e-1 K

**Check.** Fig. 7 shows about 6e-5 to about 0.7 K, which is 4.1 decades; the quoted upper end of 1e-1 K is below the largest plotted value, but the span claimed is right.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-12: T0 scaling confirms disorder-driven localization as the governing mechanism

**Claim (verbatim).** "the monotonic scaling of the characteristic hopping temperature T0 with sheet resistance confirms disorder-driven localization as the governing mechanism in the normal state." (Sec. IV)

**Internal evidence.** The scaling is shown only as a scatter plot (D-09), and its validity depends on D-03 and D-10, where the hopping criterion fails by the paper's own T0 values. The word "confirms" outstrips even a successful scaling. Disorder is not measured independently of R□ (B-05).

**Literature.** Nothing opened supports the attribution; refs. 19 and 10 indicate phase and composition changes with nitrogen supply [C-007], [C-008].

**Alternatives.** Composition and second-phase content; weak localization and interaction corrections; grain-boundary resistance. None excluded (P-8, P-27).

**Standard practice.** A "governing mechanism" claim is tested by at least two independent probes, for example R(T) with magnetoresistance or Hall data, plus composition (P-13).

**Strongest reading.** Films with higher R□ show a stronger fractional rise of resistance on cooling between 5 and 50 K, parametrised by a larger fitted T0.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Fig. 7, Fig. 5, Sec. IV; C-007; C-008
- **Would settle it:** magnetoresistance and Hall data on the same films, plus composition.

## Group D summary

- Verdicts: 1 Supported, 6 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03 (D-04, D-10, D-12), D-09 (F-01, F-02), D-12 (G-01)
- Registry changes made in this phase: none
