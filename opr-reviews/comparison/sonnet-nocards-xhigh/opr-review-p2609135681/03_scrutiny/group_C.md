# Phase 3: Group C (superconducting transition and upper critical field)

Date written: 2026-12-15. Passages and figures re-read for this group: Section III p. 3-4, Fig. 4(a, b), Eqs. 1 to 3, the ξ(0) formula, Conclusion. Values read from Fig. 4(b) are approximate (the 20 or so Hc2 points lie between 2.0 and 3.05 K and between 0 and 5 T; the curves are plotted in kOe). Sources opened: ref. 8 (abstract), refs. 26 and 27 (records only), Wang et al. arXiv:2012.06560 (full text, the Pauli limit and the full WHH parameters) [C-008], Saritas et al. arXiv:2509.17272 (ref. 9 of the paper, full text) [C-010]. All calculations are in `work/2609.13568v1/calc.py` and are reproduced in `07_verification.md`.

Two facts about Fig. 4(b) are used repeatedly. (1) The data cover 2.0 to 3.05 K, so reduced temperatures t of 0.66 to 1; the three curves lie on top of one another there, and differ only in the extrapolation below 2 K. (2) The three model curves reach H = 0 at slightly different temperatures by eye (about 3.05, 3.1 and 3.17 K for the free-exponent, WHH and parabolic curves), which means Tc is a fitted parameter, not a measured one; the number of free parameters (2, 2 and 3) and their uncertainties are not stated.

### C-01: systematic field suppression of the transition (Fig. 4a)

**Check.** Fig. 4(a) shows about 20 R(T) traces between 0.25 and 5 T moving smoothly to lower T and broadening, as described. The transition at 0.25 T already spans about 1 K from 10 to 90 percent of R(4.5 K), so the midpoint criterion matters (C-08). The film behind the figure is not identified.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: parabolic law is the poorest description (R² = 0.968)

**Check.** In Fig. 4(b) the parabolic curve (red dotted) leaves the data above about 4.5 T (below about 2.2 K), which is the 3 to 4 highest-field points; elsewhere the curves overlap. The ordering of the R² values (0.968, 0.983, 0.999) fits that picture. No uncertainties or point counts are given. The "BCS" label is a misnomer: Eq. 1 is an empirical interpolation for the thermodynamic critical field, not a BCS result for Hc2(T) (refs. 24 and 25 could be opened only as records) [C-017, C-018].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: failure of Eq. 1 "indicates that the films do not follow type-I scaling"

**Claim (verbatim).** "this failure indicates that the films do not follow type-I scaling." (p. 3)

**Internal evidence.** Eq. 1 is a one-parameter form for Hc(T) of a type-I superconductor, applied here to Hc2(T). Whether Hc2(T) is parabolic is not a test of type-I against type-II behaviour: a type-II Hc2 has a near-linear rise below Tc and any of several curvatures below it. A film with Hc2 of about 5 T at 2 K and Tc of about 3 K is type II because of the magnitude, not because a parabola fails.

**Literature.** WHH theory (refs. 26 and 27, records only) gives the type-II shape; not needed to see the inference does not follow [C-012, C-016].

**Alternatives.** Any non-parabolic Hc2(T), including a paramagnetically limited one.

**Standard practice.** Type-II character is established from the magnitude of Hc2 against the thermodynamic field, i.e. κ = λ/ξ (see C-13), or from magnetisation.

**Strongest reading.** The parabolic form fits the high-field points less well than the other two forms (C-02). It says nothing about type-I scaling.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 (Eq. 1 and the sentence after it); paper: Fig. 4(b)
- **Would settle it:** Not needed for the paper's conclusions; delete the sentence, or support it with magnetisation and κ.

### C-04: WHH "performs better ... consistent with dirty-limit orbital pair breaking"

**Claim (verbatim).** "The WHH model performs better (R² = 0.983), consistent with dirty-limit orbital pair breaking" (p. 3-4)

**Internal evidence.** The R² ordering is as stated (C-02). Two problems with the second half. (a) The paper says WHH "is fixed entirely by Tc and the slope of Hc2 at Tc". The slope of the plotted data just below Tc is about 7.1 T/K (read from Fig. 4b), matching the slope n·Hc2(0)/Tc = 7.3 T/K of the paper's own free-exponent fit. Eq. 2 anchored to that slope gives Hc2(0) of about 15.4 T and about 7.2 T at 2.0 K (my numerical solution), against 5.0 T measured: about 40 percent too high. The WHH curve shown reaches 10.9 T, a slope of 5.2 T/K, so its slope and Tc (H = 0 near 3.1 K) were fitted, not fixed by the model. (b) The measured flattening is what a paramagnetically limited film shows (C-07), and the orbital-only form cannot account for it.

**Literature.** Ref. 26 is the paper on spin and spin-orbit effects; Eq. 2 is its α = 0 limit [C-012]. Wang et al. show a WHH fit that includes the Maki and spin-orbit parameters and compare with the Pauli limit [C-008].

**Alternatives.** Pauli-limited pair breaking with spin-orbit scattering; a disorder- or inhomogeneity-broadened transition at the midpoint criterion; granularity.

**Standard practice.** Fit the full WHH form (α, λso) and report the parameters with uncertainties; compare Hc2(0) with 1.86·Tc (P-26, P-27).

**Strongest reading.** Over 2.0 to 3.05 K an orbital WHH curve with a fitted slope matches the data better than a parabola; the data are more strongly curved than an orbital WHH curve fixed by the near-Tc slope.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); paper: p. 3-4 (Eq. 2 and the sentence on its constraint); C-008
- **Would settle it:** The Hc2(T) points in a table and the full WHH fit with Maki and spin-orbit parameters.

### C-05: the free-exponent form is closest (R² = 0.999, n = 3.47)

**Check.** True of the curve shown, and the paper states that Eq. 3 is treated only empirically with one more free parameter than Eq. 2. No uncertainty on n or Hc2(0) is given. With data only at t ≥ 0.66, n is constrained by the curvature of about 20 points, and R² takes no account of the extra parameter (P-3, P-20). The statement as written is what the fit shows.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-06: standard BCS and WHH models "not well described" (H-7)

**Claim (verbatim).** "Magnetotransport measurements are not well described by the standard BCS model nor the dirty type-II Werthamer–Helfand–Hohenberg model." (Abstract; Section III p. 3-4; Conclusion p. 5-6)

**Internal evidence.** The abstract and Conclusion say neither model describes the data; Section III says the WHH model "performs better ... consistent with dirty-limit orbital pair breaking" and that the data show "the curvature expected for a dirty-limit type-II superconductor" (p. 3), and the Conclusion says the field dependence "departs from the WHH dirty-limit prediction". The three statements pull different ways. The comparison is by R² (0.968, 0.983, 0.999) on a 2.0 to 3.05 K window where all three curves overlap by eye; no uncertainties, no penalty for the extra parameter, and the two "standard models" tested are (i) an empirical interpolation (Eq. 1), which is not the BCS result for Hc2, and (ii) the orbital-only WHH limit, which omits the Maki parameter and spin-orbit scattering. The full WHH model (ref. 26 is the paper that contains those terms) was not tested [C-012]. The orbital WHH slope problem of C-04 shows a real discrepancy between the near-Tc slope and the 2 K field, which is what a Pauli-limited film would show and is not a failure of the dirty-limit WHH theory.

**Literature.** Wang et al. fit the WHH model with α and λso and quote 1.86·Tc as the free-electron Pauli field [C-008]. With Tc about 3.05 K that field is 5.7 T, below all three extrapolations (6.4, 10.9, 13.0 T).

**Alternatives.** Paramagnetic limiting, strong spin-orbit scattering, or an inhomogeneous or granular transition measured at the 50 percent point.

**Standard practice.** Test WHH with α and λso free; compare with the Pauli field; report parameter uncertainties and use data to well below Tc (P-14, P-26, P-27).

**Strongest reading.** Over 0.66 ≤ t ≤ 1, an orbital-only WHH curve with a fitted slope and an empirical parabola describe the data less well, by R², than a three-parameter power law; whether the full WHH model fails is not tested.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); paper: p. 3-4 (Eq. 2 and text); C-008
- **Would settle it:** The full WHH fit (Maki and spin-orbit parameters free) to Hc2 data extended to well below 2 K, with uncertainties.

### C-07: the free-exponent fit "yields µ0Hc2(0) ≈ 6.4 T" (H-8)

**Claim (verbatim).** "the free-exponent fit yields µ0Hc2(0) ≈ 6.4 T" (Abstract: "extrapolates to µ0Hc2(0) ≈ 6.4 T"; Section III p. 4; Conclusion p. 6)

**Internal evidence.** The fit does return 6.4 T for the parameters given (I recomputed Hc2(2.0 K) = 4.9 T from n = 3.47 and Tc = 3.05 K, matching the plotted 5.0 T), but the paper itself states that "none of them is anchored near T = 0" and that the three extrapolations differ (6.4, 10.9, 13.0 T). The value is fixed by the assumed functional form below 2 K (t < 0.66, not measured), and no uncertainty is given. The same paragraph quotes a "9.8 T" repeat and the Methods mention dilution-refrigerator data to 100 mK, but no Hc2 point below 2 K is shown (C-09). The extrapolation also sits above the Pauli field 1.86·Tc = 5.7 T [C-008], which the paper does not discuss; a film with Hc2(0) above that value needs strong spin-orbit scattering.

**Literature.** Ref. 8 (abstract) quotes critical fields of "6.40 T" for its ZrN films, whose Tc reaches 7.32 K [C-004]; the numerical match with a film of Tc about 3 K is noted and is not explained.

**Alternatives.** Different functional forms equally fit 2.0 to 3.05 K and give other values (the paper's own 10.9 and 13.0 T); a Pauli-limited low-T saturation near 5.7 T.

**Standard practice.** Measure Hc2 to t ≈ 0.3 or lower (a dilution refrigerator is available per the Methods) and report the value as measured, not as a fit parameter (P-3, P-10, P-14, P-27).

**Strongest reading.** A three-parameter power law fitted to 2.0 to 3.05 K data extrapolates to 6.4 T; a range of roughly 5 to 15 T is allowed by the data and by the paper's own models.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); paper: p. 4 (the sentence on anchoring); C-008
- **Would settle it:** Hc2 data below 2 K (the paper's dilution-refrigerator films), with the field range beyond 6 T.

### C-08: fits are unanchored near T = 0 and extrapolations differ

**Check.** Fig. 4(b) shows data only between 2.0 and 3.05 K; the 6.4, 10.9 and 13.0 T extrapolations are the values stated, and the paper says so openly. The caption/text says "above 1.8 K" while the lowest plotted Hc2 point is at 2.0 K (the 5 T trace crosses 50 percent at about 2.0 K).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-09: repeat measurements to 9.8 T "similar" and again best fitted by the free exponent

**Check.** No figure, table or numbers support it. On the paper's preferred fit Hc2 is 5.4 T at 1.8 K and never exceeds 6.4 T (its zero-temperature value), so a 9.8 T field would show no transition at any temperature; if "similar results" means transitions were seen above 6.4 T, they would contradict the 6.4 T extrapolation, and if it only means that fields reached 9.8 T, the statement says nothing about the fit. Which film, what range and what R² are all missing.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4 (no figure or table); paper: Fig. 4(b)
- **Would settle it:** The 9.8 T data and fits, shown with the Hc2 points.

### C-10: "extracted coherence length of 7 nm" (H-9)

**Claim (verbatim).** "The films have an extracted coherence length of 7 nm." (Abstract; Section III p. 4; Conclusion p. 6)

**Internal evidence.** The formula ξ(0) = [Φ0/(2π µ0 Hc2(0))]^(1/2) is the Ginzburg-Landau relation. I recomputed 7.17, 5.49 and 5.03 nm for 6.4, 10.9 and 13.0 T, matching the paper's 7, 5.5 and 5.0 nm. The value depends on the zero-temperature extrapolation (C-07) and so on the model, with no uncertainty. A second estimate from data that need no extrapolation, the near-Tc slope (about 7.1 T/K), with the GL relation ξ(0) = [Φ0/(2π Tc |dHc2/dT|)]^(1/2), gives about 3.9 nm, about half of the quoted value (my calculation from a figure reading). The film (R□, N2 flow, Tc) is not identified in the abstract, and "the films" is a statement for one film.

**Literature.** Ref. 8 quotes 7 nm [C-004] (see C-11).

**Alternatives.** A short mean free path in these resistive films, with ξ set by the dirty limit and the near-Tc slope.

**Standard practice.** Quote ξ(0) from the measured slope at Tc or from low-T data, with an uncertainty; say which film (P-3, P-4, P-16).

**Strongest reading.** For one unidentified film, ξ(0) is between about 4 nm (from the near-Tc slope) and 7 nm (from the free-exponent extrapolation).

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b) and p. 4 (formula and the three values)
- **Would settle it:** Hc2 and its slope at Tc with uncertainties for each superconducting film, and Hc2 data to low T for the same film.

### C-11: agreement with "the 7 nm reported for reactively sputtered ZrN" (ref. 8)

**Check.** Ref. 8's abstract reports ZrN films with Tc up to 7.32 K, critical fields of 6.40 T and a coherence length of 7 nm [C-004], so the number quoted is correct. The comparison is between films with different Tc (7.32 K against about 3 K here) and a different thickness; the abstract does not say whether the 7 nm follows from the same formula and a measured or extrapolated Hc2. The abstract also gives 6.40 T, the number the present paper obtains by extrapolation; this is not mentioned in the paper. The full text could not be opened, so only the number is checked.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-12: ξ(0) several times smaller than the column width, so superconductivity develops within columns

**Claim (verbatim).** "This is several times smaller than the columnar widths of ≈ 25 nm measured by SEM, indicating that superconductivity develops within individual columns rather than averaging across them." (p. 4)

**Internal evidence.** The numbers hold for every estimate: 3.9 to 7.2 nm against 21 to 34 nm (Fig. 3d; mean 28.9 nm from my reading of the nine points, "≈ 25 nm" in the text), so ξ is 3 to 8 times smaller. The inference does not follow. ξ smaller than the grain size is true of nearly every polycrystalline superconducting film and does not show that pairing is confined to columns or that the order parameter does not average across boundaries. The transition seen (R falling to zero at 3 K in these films) needs coherence across the whole array (the paper says as much at the end of Section III). Which film is meant is not stated, and the widths in Fig. 3(d) are for other films.

**Literature.** Granular-superconductor theory (Beloborodov et al.) sets the superconducting or insulating behaviour of an array by the intergrain conductance relative to the quantum of conductance, not by the ratio of ξ to the grain size [C-009].

**Alternatives.** Homogeneous superconductivity with weak boundary scattering; grain-boundary-coupled Josephson network; pair-breaking by disorder inside columns. Nothing in the paper excludes them (P-7, P-30).

**Standard practice.** A confinement claim needs Tc and Hc2 against column width at fixed composition, or local probes (P-30).

**Strongest reading.** The quoted ξ values are several times smaller than the measured column widths; that superconductivity is confined to columns is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d); paper: p. 4 (formula and values); C-009
- **Would settle it:** Tc and Hc2 of films with different column widths at the same composition and R□.

### C-13: superconducting films show type-II behaviour

**Check.** Hc2 of about 5 T at 2 K for Tc about 3 K and ξ of order 5 nm puts the films far into the type-II regime: with the London penetration depths of 378 to 473 nm of ZrN films in ref. 9 (Saritas et al., opened) and ξ = 7 nm, κ = λ/ξ is of order 50 [C-010]. The paper's argument for it (the failure of Eq. 1, C-03) is not the reason it holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group C summary

- Verdicts: 6 Supported (C-01, C-02, C-05, C-08, C-11, C-13), 5 Partially Supported (C-04, C-06, C-07, C-10, C-12), 2 Unsupported (C-03, C-09), 0 Contradicted, 0 Cannot Evaluate (13 claims)
- Claims that other groups depend on: C-07 (C-10), C-10 (C-12, E-03, E-04), C-12 (E-03, E-04), C-06 (F-01).
- Registry changes made in this phase: none. The planned verdict for C-07 changed from Unsupported to Partially Supported (the value is what the stated fit returns, and the narrower statement that it is a model-dependent extrapolation stands); the reason is given in `07_verification.md`.
