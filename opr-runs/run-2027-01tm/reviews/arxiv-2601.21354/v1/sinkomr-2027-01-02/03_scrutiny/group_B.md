# Phase 3: Group B, AC susceptibility and upper critical field

### B-01: Tank-circuit detection

**Claim (verbatim).** "This provides an effective method for detecting the onset of superconductivity using the same coil employed for NMR measurements." (Sec. 4.1, p.7; Fig. 4(b))

**Check.** Fig. 4(b) shows smooth, monotonic suppression of the transition with field. The plotted sign (frequency falling on entering the superconducting state; diamagnetic screening of a coil normally raises it) and the size (26%) are not explained; the plotted quantity may be (f0 - fs)/f0. This does not affect onset detection.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b)
- **Summary:** Clear field-dependent transitions are seen in the tank frequency.

### B-02: Deviation from WHH

**Claim (verbatim).** "The results deviate from the Werthamer-Helfand-Hohenberg model" (Abstract; Sec. 4.1, p.7; Fig. 4(c))

**Internal evidence.** The measured points curve upward: at 2.17 GPa the slope grows from about 0.3 T/K near Tc to about 0.43 T/K between 2.4 and 1.95 K, and at 1.35 GPa from 0.2 to 0.33 T/K. Orbital WHH curves downward. Solving the dirty-limit WHH equation with Tc and the slope next to Tc (0.28, 0.21, 0.07 T/K) gives 0.48, 0.27 and 0.026 T at the lowest measured temperatures, against 0.63, 0.35 and 0.06 T measured. With a steeper 0.33 T/K at 2.17 GPa the curve gives 0.55 T, still below. The dashed curves drawn are parabolas, not WHH (B-03), but the deviation does not depend on them.

**Literature.** Qi et al. report positive curvature near Tc in MoTe2, deviating from single-band WHH [C-005]. Hu et al. find WHH with a paramagnetic term satisfactory for a 1T′ crystal at 1.5 GPa [C-004]; that is another sample and probe. A paramagnetic term only lowers the WHH curve.

**Alternatives.** The curvature could come from multiband effects, inhomogeneity, powder averaging or the 0.5% criterion. This concerns its cause, not the deviation.

**Standard practice.** Plot the WHH solution for the stated initial slope (P-14).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(c) points; C-005
- **Summary:** The measured Hc2(T) curves upward and lies above a WHH curve built from its slope near Tc.

### B-03: The WHH expression used

**Claim (verbatim).** "the orbital-limiting upper critical field Hc2 can be expressed as Hc2(T) = Hc2(0)[1 − (T/Tc)^2], where Hc2(0) = −0.693 Tc dHc2/dT" (Sec. 4.1, p.7)

**Internal evidence.** Differentiating the stated parabola at Tc gives dHc2/dT = -2 Hc2(0)/Tc, so Hc2(0) = -0.5 Tc dHc2/dT. The two halves of the sentence cannot both hold. The factor 0.693 belongs to the WHH dirty-limit solution, which has no closed parabolic form.

**Literature.** Hu et al. quote Hc2orb(0) = -0.693 Tc dHc2/dT and use the full WHH formula [C-004].

**Strongest reading.** The initial-slope relation is right; the temperature dependence attached to it is not. Redrawn correctly, the curves lie further below the low-temperature data, so no conclusion changes (B-02).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4.1, p.7; C-004
- **Would settle it:** Recompute the dashed curves from the WHH equation.
- **Summary:** The parabola implies Hc2(0) = -0.5 Tc dHc2/dT, not -0.693; WHH is not a parabola.

### B-04: Quoted WHH zero-temperature fields

**Claim (verbatim).** "we obtained zero-temperature upper critical fields of Hc2(0) = 0.75 T, 0.42 T, and 0.096 T for 2.17 GPa, 1.35 GPa, and 0.68 GPa, respectively" (Sec. 4.1, p.7)

**Internal evidence.** The values equal 0.693 Tc |dHc2/dT| for slopes of 0.28, 0.21 and 0.071 T/K. These match the points of Fig. 4(c) next to Tc, so the numbers follow from the WHH initial-slope relation. The slopes and the fit window are not stated, and because the data curve upward the result depends on the window: at 0.68 GPa a slope taken over all points is about twice as large. The curves drawn with these values are parabolas (B-03), whose slope at Tc is 1.39 times the slope used.

**Strongest reading.** Orbital-limit estimates from the slope next to Tc.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1, p.7; Fig. 4(c)
- **Would settle it:** State the initial slopes, their fit windows and uncertainties.
- **Summary:** The values match the 0.693 relation with slopes next to Tc, which are unstated and window-dependent.

### B-05: Power-law description

**Claim (verbatim).** "are well described by Hc2(T)=Hc2(0)[1−T/Tc]^α" (Abstract)

**Check.** The plotted solid curves pass through the points. Refitting the curves gives alpha = 1.22, 1.36, 1.82 at 2.17, 1.35, 0.68 GPa. This supports the functional form over t >= 0.5 (t >= 0.8 at 0.68 GPa), not the extrapolation (B-06, B-08) or the Table II entries (B-07).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(c)
- **Summary:** The two-parameter power law follows the points over the measured range.

### B-06: Hc2(0), Tc and alpha at 2.17 GPa

**Claim (verbatim).** "The latter fit yields Hc2(0)=1.50 T, Tc=3.81K, and α=1.1 at 2.17GPa" (Abstract; Table II)

**Internal evidence.** Points reach 0.635 T at 1.96 K. The solid curve traced from the figure is matched by Hc2(0) = 1.505 T, alpha = 1.22 (Tc fixed at 3.81 K); 1.50 T with alpha = 1.1 lies 7% above the drawn curve (rms 0.067 in ln H). Below 1.5 K nothing is measured. The WHH relation applied to the same data gives 0.75 T (B-04), so the zero-temperature value depends on the model by a factor of two. No uncertainties are given.

**Literature.** Mueller et al. note that their power-law prefactor differs from the true Hc2(0) because the curve bends over at low T [C-008].

**Standard practice.** Quote parameters with uncertainties and the fit range (P-3).

**Strongest reading.** Tc is about 3.7-3.8 K; Hc2 reaches 0.64 T at 1.96 K; extrapolations give roughly 0.75-1.5 T at T = 0.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(c); Table II
- **Would settle it:** Hc2 measurements below 0.5 K.
- **Summary:** The plotted curve needs alpha near 1.2; Hc2(0) is an extrapolation from t >= 0.5 with no uncertainty.

### B-07: Table II at 1.35 GPa

**Claim (verbatim).** "1.35 2.97 1.21 1.4" (Table II, p.7 (row: pressure, Tc, Hc2(0), alpha))

**Internal evidence.** 1.21 x (1-1.48/2.97)^1.4 = 1.21 x 0.381 = 0.461 T; the data point is 0.35 T (+-0.01). At 1.02 K the formula gives 0.67 T, the solid curve 0.50 T, a constant ratio of 0.74-0.75 along the curve. The curve is reproduced by Hc2(0) = 0.885 T, alpha = 1.36 (alpha = 1.4 gives 0.905 T). So Hc2(0) is about 0.9 T. The star for this pressure in Fig. 12 is also near 2.85 K, not 2.97 K.

**Alternatives.** A different Tc does not rescue the entry: the points themselves lie well below the tabulated curve.

**Strongest reading.** The plotted fit gives about 0.9 T at 1.35 GPa. The increase of Hc2 with pressure still holds from the measured points and the Sec. 4.1 values (B-09).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II; Fig. 4(c)
- **Would settle it:** Correct Table II, or show the curve that the tabulated numbers describe.
- **Summary:** With these values the formula gives 0.46 T at 1.48 K; the paper plots and measures 0.35 T.

### B-08: Table II at 0.68 GPa

**Claim (verbatim).** "0.68 1.94 1.14 1.8" (Table II, p.7 (row: pressure, Tc, Hc2(0), alpha))

**Internal evidence.** The five points span 0-0.06 T and 1.56-1.94 K. The tabulated curve fits them, but 1.14 T is the value at T = 0 of a function fitted only at t >= 0.8; 1.14/0.06 = 19. The WHH-relation value for the same points, 0.096 T (Sec. 4.1), is 12 times lower.

**Standard practice.** No zero-temperature value can be quoted from this range without a model justified independently.

**Strongest reading.** Hc2 is 0.06 T at 1.56 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c), 0.68 GPa points
- **Would settle it:** Measure Hc2 at 0.68 GPa below 0.5 K.
- **Summary:** The largest measured field is 0.06 T at t = 0.8, about 19 times below the extrapolated value.

### B-09: Pressure dependence of Hc2(0)

**Claim (verbatim).** "The analysis reveals an increase in Hc2(0)" (Sec. 5, p.18)

**Internal evidence.** At every temperature where two pressures can be compared, the measured Hc2 is larger at the higher pressure, and both Tc and the slope next to Tc rise (0.07, 0.21, 0.28 T/K). The orbital values of Sec. 4.1 rise accordingly: 0.096, 0.42, 0.75 T. The power-law values of Table II are a weaker support: the 0.68 GPa entry is a long extrapolation (B-08), and the 1.35 GPa entry does not match the plotted curve, which gives about 0.9 T (B-07).

**Strongest reading.** Hc2 increases with pressure; the size of the zero-temperature values is model-dependent.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c); Sec. 4.1, p.7
- **Summary:** Measured fields, slopes near Tc and orbital estimates all rise with pressure, although Table II itself has errors.

### B-10: Pressure dependence of alpha

**Claim (verbatim).** "The analysis reveals an increase in Hc2(0) and a decrease in α with increasing pressure" (Sec. 5, p.18 (the decrease in alpha))

**Check.** Only the alpha part of the sentence is judged here (Hc2(0) is B-09). Table: 1.8, 1.4, 1.1. Refitted from the plotted curves: 1.82, 1.36, 1.22. No uncertainties, and the fit ranges differ between pressures.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c); Table II
- **Summary:** Both the table and curves refitted from the figure show alpha falling with pressure.

### B-11: Strong coupling from Hc2

**Claim (verbatim).** "The latter fit yields Hc2(0)=1.50 T, Tc=3.81K, and α=1.1 at 2.17GPa, suggesting that the superconductivity lies in a strong-coupling regime." (Abstract; Sec. 4.1 p.7; Sec. 5)

**Internal evidence.** No derivation or benchmark links alpha or Hc2(0) to the coupling constant. Hc2(0) scales with Fermi velocity, disorder and Tc, so it rises when Tc rises at any coupling. alpha falls toward 1 with pressure, while the text places the stronger coupling at higher pressure.

**Literature.** The cited form comes from MgB2 work where positive curvature is attributed to the clean limit and described with a two-band model; strong coupling is not what it is used to show [C-008]. Point-contact data report a large second gap (2Delta/kTc = 4.15-5.0) and suggest strong coupling [C-009]; that is outside evidence, not a result of this analysis, and was read as an abstract.

**Alternatives.** Multiband superconductivity, clean-limit effects, anisotropy averaging in a powder and inhomogeneity all give positive curvature.

**Standard practice.** Coupling strength is inferred from gap ratios, specific-heat jumps or electron-phonon coupling (P-15).

**Strongest reading.** Hc2(T) has upward curvature; this is compatible with several mechanisms.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1, p.7; C-008
- **Would settle it:** A gap ratio 2Delta/kB Tc or specific-heat jump on these samples.
- **Summary:** Neither alpha > 1 nor a rising Hc2(0) measures the coupling strength.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none across groups
- Registry changes made in this phase: none
