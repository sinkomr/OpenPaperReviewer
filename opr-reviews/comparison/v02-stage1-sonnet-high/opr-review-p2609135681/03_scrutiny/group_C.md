# Group C: Magnetotransport, Hc2 and coherence length

### C-01: Not well described by BCS or WHH

**Claim (verbatim).** "Magnetotransport measurements are not well described by the standard BCS model nor the dirty type-II Werthamer–Helfand–Hohenberg model." (Abstract)

**Internal evidence.** Fig. 4b gives about 20 Hc2 points between ≈2.0 K and ≈3.05 K (fields up to 5 T) and three fits: parabolic R² = 0.968, WHH R² = 0.983, free exponent R² = 0.999. An R² of 0.983 is not by itself a poor description; no residuals, parameter uncertainties or information criterion are given, and the free-exponent form has more free parameters than the WHH form. All the data lie at T/Tc ≥ 0.65 (Tc ≈ 3.05 K), where the three forms differ least; they differ mostly at low T where no data exist (the paper says so itself, see C-06). As drawn, the WHH and BCS curves reach zero field at ≈3.15 to 3.2 K while the data reach zero at ≈3.05 K, so their Tc or slope was not matched at the Tc end. A consistency check: the WHH value 10.9 T implies a slope at Tc of 10.9/(0.69 × 3.2 K) ≈ 4.9 T/K [C-001 gives Hc2(0) = 0.69 Tc |dHc2/dT|], whereas the free-exponent fit implies n·Hc2(0)/Tc = 3.47 × 6.4/3.05 ≈ 7.3 T/K; the two fits do not share a slope at Tc, where WHH is best defined. The WHH form used is orbital-only; the cited WHH paper's title includes "electron spin and spin-orbit effects" [C-012, metadata only], and those parameters are not tried. The text (p3-4) also says the field dependence "exhibits the curvature expected for a dirty-limit type-II superconductor" and that WHH "performs better ... consistent with dirty-limit orbital pair breaking", which sits uneasily with the abstract's wording.

**Literature.** The same group's TiN paper treats WHH as "Nominally ... well founded in the region close to Tc" [C-001], i.e. a near-Tc slope extrapolated, which is what is done here. The cited theory is standard; no outside source was found that reports WHH failing for ZrN.

**Alternatives.** Positive curvature or flat low-T Hc2 is common in granular or inhomogeneous films, and a midpoint criterion in a broadened transition (Fig. 4a) shifts Hc2; these give deviations from WHH without the free exponent having any physical meaning.

**Standard practice.** WHH with spin-orbit and Pauli parameters, a stated Tc/Hc2 criterion, data down to ≈0.3 Tc, fit uncertainties (P-3, P-11, P-21, P-26, P-27).

**Strongest reading.** Over 2.0 to 3.05 K, an orbital-only WHH curve and a quadratic form fit slightly less well (R² 0.983, 0.968) than a three-parameter power law (0.999). That does not establish that standard theory fails for this film.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; paper: Sec. III p4; C-001
- **Would settle it:** Hc2(T) down to about 0.3 Tc (dilution-refrigerator data exist for some films, per Sec. II), with fit uncertainties and the full WHH form.
- **Summary:** R² differences over a narrow near-Tc window do not show that WHH or BCS fail.

### C-02: Systematic suppression with field

**Check.** Fig. 4a shows about 20 R(T) curves between 0.25 and 5 T moving to lower T and broadening monotonically. This is the standard behaviour and is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4a shows monotonic suppression and broadening with field.

### C-03: Curvature expected for a dirty-limit type-II superconductor

**Check.** Hc2(T) in Fig. 4b is concave with respect to T near Tc and flattens at lower T, which is qualitatively WHH-like. The statement is qualitative and is partly undone by the paper's own claim (abstract, C-01) that WHH does not describe the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; paper: Sec. III p3-4
- **Would settle it:** the WHH comparison with spin-orbit parameters and data to lower T.
- **Summary:** Qualitatively WHH-like curvature, while the abstract says WHH fails.

### C-04: Free-exponent power law, n ≈ 3.47, extrapolating to 6.4 T

**Claim (verbatim).** "The phase boundary is instead captured by a free-exponent power law … with n ≈ 3.47,and extrapolates to µ0 Hc2 (0) ≈ 6.4 T" (Abstract; Eq. 3, Fig. 4b)

**Internal evidence.** Eq. 3 describes the 2.0 to 3.05 K data well (R² = 0.999), which shows the form is flexible enough. The value 6.4 T comes from extrapolating from 2.0 K (T/Tc ≈ 0.65) down to 0 K, with n = 3.47 fixing a plateau; the same paper says "none of them is anchored near T = 0" and that the three forms give 6.4, 10.9 and 13.0 T. n and Hc2(0) have no uncertainties. The paper treats Eq. 3 "only empirically" in the text, but the abstract states 6.4 T without that qualification. The reported "similar" results to 9.8 T (see C-07) are not shown. Recomputation: with the stated n and Tc ≈ 3.05 K the implied slope at Tc is ≈7.3 T/K; fit uncertainty is not given.

**Literature.** A ZrN abstract reports critical fields of 6.40 T for films with Tc up to 7.32 K [C-003]; this paper's film has Tc ≈ 3 K, so the numerical match with its 6.4 T is not the same measurement or sample type, and the paper does not mention it.

**Alternatives.** The true Hc2(0) is not constrained between about 6.4 and above 13 T by the data shown. Transition broadening, granularity and the midpoint criterion add model dependence.

**Standard practice.** Fit uncertainties and the window sensitivity of n (P-3, P-11), data to lower T (P-26).

**Strongest reading.** In 2.0 to 3.05 K Hc2(T) is well fitted by a power law with n ≈ 3.5; the extrapolated Hc2(0) is model-dependent between ≈6 and ≈13 T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; paper: Sec. III p4; C-003
- **Would settle it:** Hc2 measured at T well below 1.8 K (to about 0.3 K) on the same film.
- **Summary:** The power-law fit is shown; 6.4 T is an unanchored extrapolation, as the paper itself says.

### C-05: Parabolic form is the poorest; films are not type-I

**Check.** The ranking R² 0.968 < 0.983 < 0.999 is as stated. The inference "do not follow type-I scaling" does not follow from a poor fit to Eq. 1: Eq. 1 is a generic two-fluid/Gorter-Casimir shape that is also used for Hc2 of type-II superconductors, so its failure is not a test of type-I versus type-II. Type-II character is instead shown by the 5 T field at 2 K (Fig. 4b).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; paper: Sec. III p4
- **Would settle it:** drop the inference or cite the field scale (Hc2 ≫ any thermodynamic field) as the type-II evidence.
- **Summary:** The R² ordering stands; the type-I inference from it is a non sequitur.

### C-06: Fits not anchored near T = 0

**Check.** Fig. 4b: the lowest data point is at ≈2.0 K (Fig. 4a goes to 1.8 K); the extrapolations differ by a factor ≈2 (6.4 to 13.0 T). The statement is correct and is a limit that bears on C-04 and C-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4b data end near 2 K and the extrapolations differ by about a factor 2.

### C-07: Repeats to 9.8 T

**Check.** No data are shown. The statement is also hard to reconcile with the paper's own numbers: Hc2 is ≈5 T at 2.0 K (Fig. 4b), so at T ≥ 1.8 K there is no transition above about 5 to 6 T and a 9.8 T measurement can only constrain the fit if it reaches well below 1.8 K or was made on another film; and if transitions were seen at 9.8 T this would conflict with the extrapolated 6.4 T. Neither is explained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Sec. III p4; paper: Fig. 4b
- **Would settle it:** the 9.8 T data, with film and temperature range.
- **Summary:** No data are shown and 9.8 T sits above the fitted Hc2(0).

### C-08: Coherence length of 7 nm

**Claim (verbatim).** "The films have an extracted coherence length of 7 nm." (Abstract)

**Internal evidence.** Recomputation of Eq. 4, ξ = [Φ0/(2π µ0 Hc2(0))]^(1/2), with Φ0 = 2.0678e-15 Wb: 6.4 T gives 7.17 nm, 10.9 T gives 5.49 nm and 13.0 T gives 5.03 nm, matching the paper's 7, 5.5 and 5.0 nm. The arithmetic is right. The 7 nm inherits the unanchored 6.4 T of C-04, so the supported statement is a model-dependent 5 to 7 nm. The paper also argues (p5) that "the resistive transition marks the onset of phase coherence across the columnar array rather than the loss of pairing within columns"; if so, a resistive-midpoint Hc2 does not give the pair-breaking field, and the ξ derived from it is not a within-column coherence length (see E-09). The film used is not identified (no R□ or Tc).

**Literature.** A ZrN abstract reports 7 nm for films with Tc up to 7.32 K [C-003].

**Alternatives.** Use of a different Hc2 criterion, field orientation, or fit window changes ξ; ξ(0) of a granular film also depends on the intergrain coupling.

**Standard practice.** ξ quoted with its Hc2 criterion and an uncertainty from the fit and the extrapolation (P-3, P-4, P-17).

**Strongest reading.** ξ(0) ≈ 5 to 7 nm, depending on the extrapolation form, from resistive-midpoint Hc2 for one unidentified film.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Eq. 4; paper: Sec. III p4; C-003
- **Would settle it:** Hc2(T) to low T on an identified film, with ξ from more than one criterion.
- **Summary:** The arithmetic is right; 7 nm is the high end of a 5 to 7 nm model-dependent range.

### C-09: Agreement with the 7 nm in reference [8]

**Check.** The record for ref. [8] states "coherence lengths of 14 and 7 nm, respectively" for HfN and ZrN [C-003], so the number matches. The cited films have Tc up to 7.32 K against about 3 K here, so the match of one number need not show the same physics. Only the abstract was read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** The cited ZrN abstract reports 7 nm; the films differ in Tc.

### C-10: ξ several times smaller than the columns

**Check.** 25 nm/7 nm ≈ 3.6 (and 3 to 7 for the range 21 to 34 nm in Fig. 3d against 5 to 7 nm); "several times" holds. The ≈25 nm value matches the more resistive films of Fig. 3d; the Fig. 4 film is not identified, so its width is not known. The inference drawn from this ratio is judged in E-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The ratio is 3.6 using the paper's numbers.

## Group C summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-08, C-10 (E-08, E-09)
- Registry changes made in this phase: none
