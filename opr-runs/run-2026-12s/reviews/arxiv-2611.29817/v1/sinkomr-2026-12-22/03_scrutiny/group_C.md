# Phase 3: Group C, Current partition and derived quantities

### C-01: Current partition as an estimate of currents

**Claim (verbatim).** "we use a phenomenological current-partition model to estimate the dissipative and superconducting current contributions." (Abstract; Eqs. (1) to (3))

**Internal evidence.** Eq. (3) is IS/ID = 1 − ρ/ρref: a rescaled resistivity with no independent information. The step from a voltage to a share of current is assumed. A superconducting path in parallel with a resistive one would carry the whole current at zero voltage, so a finite voltage does not by itself fix a split. The text says the partition is not a direct spatial separation.

**Literature.** The same group's earlier paper develops the analysis around Tc [C-006, abstract only]. Flux-flow theory has the transport current partly superfluid and partly normal inside vortex cores [C-005, abstract], but does not give Eq. (3) as a measurement of either.

**Alternatives.** The same ρ(H) is described by flux flow or flux creep with no two-channel split.

**Standard practice.** An independent observable that the partition predicts and that could fail (P-5).

**Strongest reading.** IS/ID is a convenient normalised index of how far ρ is below the 15 K value.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (1) to (3); C-005
- **Would settle it:** A test of the partition against an independent measure of superfluid current or a flux-flow calculation.
- **Summary:** IS is 1−ρ/ρref by definition; that it equals a supercurrent is assumed, not tested.

### C-02: Choice of normal reference

**Claim (verbatim).** "To avoid underestimating the normal-state resistivity, we use the zero-field resistivity measured at 15 K as a normal-state reference value" (Sec. III B, p. 4; Eq. (2))

**Internal evidence.** The reason for not using the high-field value is sound. Fig. 2 shows ρ still rising with temperature between 10 and 15 K, so the normal value at 5 or 7.5 K is probably lower than the 15 K one; no sensitivity study is given.

**Literature.** Not applicable.

**Alternatives.** Extrapolating the normal ρ(T) or using a higher-field measurement.

**Standard practice.** Show how IS, n2D and µ move with ρref (P-4).

**Strongest reading.** A defensible upper choice of ρN, with an unquantified uncertainty of order 10 to 30%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** Recompute the derived quantities for a range of ρref.
- **Summary:** Reasonable reference, but its effect on every derived value is not shown.

### C-03: Plotted superconducting current

**Claim (verbatim).** "Estimated superconducting-current contribution, IS, obtained from the measured longitudinal resistivity, ρM_xx, using the phenomenological partition in Eq. (3)" (Fig. 4 caption, p. 4)

**Internal evidence.** Marked not headline: this is the figure; the abstract's claim of an estimate is C-12 and the trend is C-04. Eq. (3) with ρ = Rxx·4 nm from Fig. 7 and ρref = 463 or 423 µΩ cm does not give the plotted values. At 6 T: Si 7.5 K predicted 0.27 (1 mA) and 0.23 (2 mA), plotted 0.36 and 0.31; Si 5 K 1 mA predicted 0.77 to 0.78, plotted 0.80 at −6 T and 0.85 at +6 T; sapphire 7.5 K predicted 0.21 at both currents, plotted 0.19 and 0.31. Sapphire Rxx is the same at 1 and 2 mA (Fig. 7c), so IS/ID must be too. Pixel readings carry about ±0.01. Fig. 3 agrees with Fig. 7, not Fig. 4, for Si at 1 mA. Fig. 6 reproduces with the Fig. 4 values, so the difference carries into it.

**Literature.** Not applicable.

**Alternatives.** A different ρref for each trace, a different data set, or an unstated correction. The implied ρref varies from trace to trace (about 510 to 670 µΩ cm for Si), so one other constant does not explain it.

**Standard practice.** One data table behind all figures (P-6).

**Strongest reading.** The plotted curves have the right qualitative shape; their values cannot be reproduced from the paper's own resistance data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; paper: Fig. 7a,c; paper: Eq. (3)
- **Would settle it:** The numerical ρ(H) and ρref used for Fig. 4, trace by trace.
- **Summary:** Fig. 4 values differ by up to 0.10 of ID from Eq. (3) applied to Fig. 7.

### C-04: IS falls with field and temperature

**Check.** Every out-of-plane trace in Fig. 4 decreases monotonically with |H|, and the 7.5 K traces lie below the 5 K ones, as they must if ρ rises. The exact values are the subject of C-03.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The trend follows from Fig. 3 whatever the exact values.

### C-05: In-plane IS stays at ID

**Check.** In-plane ρ is at most about 1% of ρref, so IS/ID stays near 1 by Eq. (3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows directly from the small in-plane resistivity.

### C-06: Isolating the normal-conducting Hall resistance

**Claim (verbatim).** "to isolate the Hall response associated with the dissipative part, we normalize Rodd_xy by the dissipative-current fraction." (Sec. III C, p. 6; Eq. (7))

**Internal evidence.** Eq. (7) divides Rxy by ρ/ρref. No derivation shows that the result is the Hall resistance of a normal channel; in a parallel-channel picture the superconducting path would short the Hall voltage rather than leave it to be rescaled.

**Literature.** In the Bardeen–Stephen model the Hall angle in the mixed state equals the normal-state angle at the core field [C-005, abstract], so ρxy scales with ρxx and Hc2, not as Eq. (7) assumes for the carrier density.

**Alternatives.** Flux-flow Hall response with core and hydrodynamic terms, which the paper itself mentions [37].

**Standard practice.** Compare with the flux-flow Hall-angle expectation (P-11).

**Strongest reading.** Eq. (7) defines an effective quantity, Rxy·ρref/ρ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (7); C-005
- **Would settle it:** A derivation, or a test against normal-state Hall data and the flux-flow Hall angle.
- **Summary:** The rescaling is asserted; no derivation or test shows it isolates a normal Hall signal.

### C-07: Density independent of current

**Check.** Above about 2 T the 1 and 2 mA symbols in Fig. 6b,e agree within about 20% on a log axis spanning more than a decade; below about 0.5 T they differ more.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plotted densities at the two currents agree to about 20% above 2 T.

### C-08: Density at 7.5 K approaches the normal value

**Claim (verbatim).** "At 7.5 K, n2D_N increases with field and approaches the normal-state reference" (Sec. III C, p. 6; Fig. 6b,e)

**Internal evidence.** It rises to about 1e20 m^-2 at 6 T, about half of the reference (2.15e20 and 1.90e20). Because Eq. (8) gives n = (ρ/ρref)·H/(e·Rodd), the rise largely repeats the rise of ρ.

**Literature.** Not applicable.

**Alternatives.** A field-independent carrier density with a field-dependent ρ/ρref gives the same trend.

**Standard practice.** P-5.

**Strongest reading.** The defined quantity increases with field and reaches about half the normal value at 6 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6b,e; paper: Eqs. (7), (8)
- **Would settle it:** Data to fields where ρ reaches ρN.
- **Summary:** It rises, but only to about half the reference, and the rise mirrors ρ.

### C-09: Saturating density at 5 K

**Claim (verbatim).** "at 5 K, after defining the effective field from the onset of the stable high-field dissipative resistance, n2D_N initially increases with field but then remains nearly constant" (Sec. III C, p. 6; Eq. (9); Fig. 6b,e)

**Internal evidence.** The shape is set by Hon ≈ 2.0 T, which is chosen by eye and subtracted from H. Without it, using Fig. 6a for Si at 1 mA (|R^N| about 0.14 Ω at 3 T and 0.47 Ω at 6 T), n = H/(e·R) is about 1.3e20 and 8e19 m^-2: it falls with field instead. No fit or uncertainty for Hon is given.

**Literature.** An offset Hall law with a single-point ratio is not a standard carrier-density extraction; no source is cited for it.

**Alternatives.** Nonlinear Hall response analysed by its slope dR/dH, or no offset.

**Standard practice.** Show the sensitivity to Hon (P-4).

**Strongest reading.** With this particular offset the ratio is roughly constant above 3 T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (9); paper: Fig. 6a
- **Would settle it:** Recompute for Hon from 0 to 2.5 T and from the differential Hall slope.
- **Summary:** The 5 K trend reverses if the hand-chosen 2 T offset is removed.

### C-10: Mobility value

**Claim (verbatim).** "The model-derived mobility varies with magnetic field below Tc [see Fig. 6(c,f)] and is around 0.3 cm2/Vs at higher fields." (Sec. III C, p. 7; Fig. 6c,f)

**Internal evidence.** Marked not headline: the number is in the results only; the abstract's claim is C-12. Fig. 6c,f show about 0.5 to 1.1 cm2/Vs at ±6 T, above the dashed normal lines at 0.25 and 0.31. The lower values are the 7.5 K points, drawn faded (excluded) above about 4 T; the retained 5 K points are about 0.75 to 1.1. Eq. (10) with the Fig. 6b,e densities gives the same: µ = 1/(Rref·n·e), with Rref = ρref/t = 1158 Ω (Si), gives 1.0 cm2/Vs for n = 5.3e19 (5 K) and 0.57 for n = 9.4e19 (7.5 K). A value near 0.3 matches the Hall bar of Fig. S6c, not the figure cited.

**Literature.** Not applicable.

**Alternatives.** The number may have been taken from the Hall-bar or normal-state values.

**Standard practice.** P-6.

**Strongest reading.** At 6 T the plotted mobility is about 0.5 to 1.1 cm2/Vs, depending on film, temperature and current.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6c,f; paper: Eq. (10)
- **Would settle it:** A table of µ at 6 T for each trace.
- **Summary:** The cited figure and Eq. (10) give 0.5 to 1.1, not 0.3, cm2/Vs.

### C-11: Comparison with normal-state mobility

**Claim (verbatim).** "The normal-state carrier mobility reported above Tc was around 0.26–0.28 cm2/Vs [38]. The similar scale does not by itself identify the microscopic carrier" (Sec. III C, p. 7)

**Internal evidence.** The plotted 6 T values are 2 to 4 times the quoted normal range. The paper's own caveat concerns what a similar scale would mean, not whether the scale is similar.

**Literature.** The source value could not be checked (C-007, abstract only).

**Alternatives.** Not applicable.

**Standard practice.** P-6.

**Strongest reading.** Both are of order 0.1 to 1 cm2/Vs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-10
- **Basis:** paper: Fig. 6c,f
- **Would settle it:** As for C-10.
- **Summary:** Plotted values are two to four times the normal-state ones.

### C-12: Derived density and mobility

**Claim (verbatim).** "From this analysis, we estimate the field-dependent superconducting current together with Hall-derived effective dissipative carrier density and mobility." (Abstract)

**Internal evidence.** Substituting Eqs. (3), (7), (8) into Eq. (10) gives µ = t·Rodd·ρref/(ρ·ρref·H) = Rodd/(Rxx·H): the ordinary Hall angle divided by the field. ρref and the partition cancel exactly (at 5 K an extra factor H/(H−Hon) remains). Check, Si 7.5 K, 1 mA, 6 T: 0.255/(841·6) = 5.1e-5 m2/Vs = 0.51 cm2/Vs. The density is (ρ/ρref) times the ordinary Hall density. No uncertainties are given.

**Literature.** Flux-flow theory gives a Hall angle set by the core field [C-005], under which tanθ/H grows at low field without any change in carriers, as seen in Fig. 6c,f.

**Alternatives.** The field dependence of 'mobility' is the field dependence of tanθ/H.

**Standard practice.** State that µ is model-independent, and give uncertainties (P-2).

**Strongest reading.** The paper reports the measured Hall angle per tesla and a rescaled Hall density; neither shows a property of a separate dissipative population.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (3), (7), (8), (10); C-005
- **Would settle it:** Present tanθ/H directly and test it against a flux-flow model.
- **Summary:** The 'mobility' is just Rxy/(Rxx·H); the partition cancels out of it.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-12
- Registry changes made in this phase: none
