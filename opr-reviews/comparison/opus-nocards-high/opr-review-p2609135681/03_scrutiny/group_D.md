# Group D: Superconducting properties and upper critical field

Re-read before judging: Fig. 4 and pp. 3–4 of the text (Eqs. 1–3, the ξ relation). I digitized Fig. 4a (the 50 % crossing of each field curve) and Fig. 4b (data points and all three curves) and refitted the three forms; the scripts are in the work folder. The sample shown in Fig. 4 is not identified (R□, N2 flow and growth temperature are not given; Q-17).

### D-01: Field suppresses the transition

**Check.** Fig. 4a shows R/R4.5K curves from 0.25 to 5 T. The 50 % crossings move from about 2.68 K at 0.25 T to about 1.84 K at 5 T, and the transitions broaden with field. This is shown directly.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: Hc2 taken at the midpoint of the transition

**Claim (verbatim).** "Upper critical field, Hc2 (T), extracted from the midpoint of the resistive transition at each field" (Fig. 4 caption, p. 3)

**Internal evidence.** The points in Fig. 4b do not match the midpoints of the curves in Fig. 4a.
- Panel (a): 50 % crossings at about 2.68 K (0.25 T) down to about 1.84 K (5 T).
- Panel (b): points from about 3.0 K (lowest field) down to about 2.0 K (5 T).

At each field, the panel (b) point lies 0.15–0.35 K above the panel (a) midpoint. That is closer to the onset than to the midpoint (P-17, P-26). Either the two panels are different samples, or the criterion is not the midpoint. Neither is stated. The lowest-field point, at about 3.0 K, is near the zero-field Tc. This also sets the slope at Tc that fixes the WHH curve (Eq. 2).

**Literature.** A 50 % normal-state criterion is standard [C-003]. Where the criterion is changed, the extracted Hc2(T) and its curvature change too, so the criterion matters for the model comparison.

**Alternatives.** The normalization differs between panels (R4.5K against the normal state just above the transition), and a different reference resistance would move the "midpoint". A shift of 0.15–0.35 K is larger than this effect would give for curves that are flat above the transition, as these are.

**Standard practice.** State the criterion and show that the model comparison does not depend on it (onset, 50 % and 90 %).

**Strongest reading.** Hc2(T) was extracted with some resistive criterion between midpoint and onset, from the same or a similar film.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Fig. 4b; Fig. 4 caption
- **Would settle it:** a table of Hc2(T) at 10 %, 50 % and 90 % of the normal resistance from the Fig. 4a curves, refitted with each model

### D-03: The parabolic form is poorest; no type-I scaling

**Claim (verbatim).** "The parabolic form (Eq. 1) is the poorest description (R2 = 0.968), deviating from the measured Hc2 at higher fields; this failure indicates that the films do not follow type-I scaling." (Sec. III, p. 4)

**Internal evidence.** The curve labelled "BCS" in Fig. 4b is not Eq. 1. It fits H0(1 − t²)/(1 + t²) with H0 = 13.0 T and Tc = 3.17 K (rms 0.07 T). That H0 is the paper's "≈ 13.0 T". The best Eq. 1 parabola fits the points with rms 0.75 T, which needs Tc = 2.94 K, below the zero-field transition. Either way, the parabolic-type form is the poorest of the three, so the ranking stands. Which function gave R² = 0.968 is unclear (P-17, P-20). The inference is weak: Hc2 of a type-II film is not expected to follow the thermodynamic-field form, so the failure is not informative about type-I against type-II.

**Literature.** Ref. 24–25 are cited for the interpolation only; not read (not on the reading list).

**Alternatives.** None needed for the ranking.

**Standard practice.** Write the fitted function as used.

**Strongest reading.** A two-fluid-type interpolation describes Hc2(T) less well than WHH or the free exponent.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; Eq. 1; Fig. 4 caption
- **Would settle it:** the fitted function and parameters for each curve in Fig. 4b

### D-04: Hc2(T) is not described by BCS or dirty-limit WHH

**Claim (verbatim).** "Magnetotransport measurements are not well described by the standard BCS model nor the dirty type-II Werthamer–Helfand–Hohenberg model." (Abstract; also Conclusion: "departs from the WHH dirty-limit prediction")

**Internal evidence.** The text itself says the opposite of the abstract about WHH: "The WHH model performs better (R2 = 0.983), consistent with dirty-limit orbital pair breaking" (p. 4) (P-13, P-15). In the digitized Fig. 4b, orbital WHH (H(0) = 10.9 T, Tc = 3.15 K) passes close to the points over the measured range. It lies slightly above them at the lowest temperatures: about 5.3 T against about 5.0 T at 2.0 K, while the points bend over and the free exponent flattens. Over 2.0–3.0 K the models differ by a few tenths of a tesla. They differ by a factor of two only in the extrapolation to T = 0. The curve used is the orbital-only form, fixed by Tc and the slope at Tc: the slope is about 4.98 T/K and 0.693 × 3.15 K × 4.98 T/K = 10.9 T. The points are fitted only over 2.0–3.0 K (t ≥ 0.65). No uncertainty is given on R², which therefore separates the models only weakly (P-3, P-20).

**Literature.** The WHH paper the authors cite as Ref. 26 "is extended to include the effects of Pauli spin paramagnetism and spin-orbit impurity scattering" [C-004]. Spin pair breaking lowers Hc2 below the orbital curve at low T, which is the departure seen here. The Pauli limit is µ0HP = 1.84 T/K × Tc [C-003], ≈ 5.7–5.8 T for Tc = 3.07–3.15 K. This is below the orbital value of 10.9 T, giving a Maki parameter α = √2 Horb/HP ≈ 2.6–2.7. In a comparable nitride film, "the conventional scenario without spin related pair-breaking effects (α = 0) could not describe the experimental data", while WHH with α and spin-orbit scattering did [C-003]. The paper does not mention the Pauli limit (P-14, P-25).

**Alternatives.**
- Pauli paramagnetic limiting with spin-orbit scattering: WHH with α ≈ 2.6 and some λso [C-003, C-004].
- The Hc2 criterion (D-02), which moves the points by 0.15–0.35 K.
- Inhomogeneity or a distribution of Tc across columns, which can change the curvature.

**Standard practice.** When orbital WHH overshoots at low T, fit the full WHH with α and λso, compare with HP, and measure to lower T or higher field (P-25).

**Strongest reading.** Hc2(T) between 2 and 3 K bends away from the orbital-only WHH curve towards a lower T = 0 value. This is what full WHH with Pauli limiting predicts for these parameters. The data do not show a failure of the WHH framework, only of its orbital-only limit.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; Sec. III p. 4; C-003; C-004
- **Would settle it:** a fit with full WHH (α and λso free or with α fixed by the slope), and Hc2 measured below 1.8 K or above 5 T

### D-05: A free-exponent power law with n ≈ 3.47 captures the phase boundary

**Check.** I refitted the digitized points to Eq. 3. It gives H(0) = 6.37 T and n = 3.48, against the paper's 6.4 T and 3.47, and the curve matches the plotted one. As an empirical description of the data in 2.0–3.0 K it holds. The paper treats it as empirical and says it has an extra free parameter. No uncertainty is given for n (P-3), and the fit depends on the criterion (D-02).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-06: µ0Hc2(0) ≈ 6.4 T

**Claim (verbatim).** "and extrapolates to µ0Hc2(0) ≈ 6.4 T." (Abstract; Sec. III p. 4; Conclusion)

**Internal evidence.** The text and caption say that the extrapolation is model-dependent: 6.4, 10.9 and 13.0 T for the three forms, "constrained only by data above 1.8 K". All points are at t ≥ 0.65. The highest measured field is 5 T. The abstract and conclusion quote 6.4 T alone, because it comes from the best R², with no uncertainty (P-3, P-4, P-10, P-13). The best-R² form is the empirical one, which is the least constrained in extrapolation. Repeated measurements to 9.8 T are mentioned but not shown (D-07).

**Literature.** The Pauli limit is ≈ 5.7–5.8 T for this Tc [C-003]. Under Pauli limiting, a value at or slightly above HP is plausible (spin-orbit scattering raises it), and much above it is not. So the Pauli limit argues against 10.9 and 13 T, but the paper does not use this argument. Ref. 8's ZrN, with a higher Tc of 7.32 K, has 6.40 T [C-007].

**Alternatives.** Any value from about 5.5 to about 13 T fits the data, depending on the model; the low-T points and the Pauli limit point to the lower end.

**Standard practice.** Quote the range or a model-based uncertainty; measure to lower t.

**Strongest reading.** µ0Hc2(0) lies between about 5.5 and 13 T for this film. The lower end, near 6 T, is favoured by the curvature and by the Pauli limit.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b; Sec. III p. 4; C-003
- **Would settle it:** R(T) in fields up to 9.8 T (already measured) and below 1.8 K, with a full WHH fit

### D-07: Measurements to 9.8 T gave similar results

**Claim (verbatim).** "Measurements repeated in fields up to 9.8 T gave similar results and were again best described by the free-exponent form." (Sec. III, p. 4)

**Internal evidence.** These data, the sample and the fitted values are not shown. This is the one measurement that could anchor the low-T end, since at 5 T the points are already at 2 K (P-9).

**Literature.** Not applicable.

**Alternatives.** Not assessable.

**Standard practice.** Show the data or put them in supplementary material.

**Strongest reading.** A further run exists.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III p. 4
- **Would settle it:** the 9.8 T data and their fitted values

### D-08: Coherence length 7 nm

**Claim (verbatim).** "The films have an extracted coherence length of 7 nm." (Abstract; Sec. III p. 4; Conclusion)

**Internal evidence.** The GL relation is ξ(0) = [Φ0/(2πµ0Hc2(0))]^(1/2). It gives 7.17 nm for 6.4 T, 5.49 nm for 10.9 T and 5.03 nm for 13.0 T. These match the paper's 7, 5.5 and 5.0 nm (P-16). The value therefore carries the model dependence of D-06, about 5–7 nm, and no uncertainty (P-3, P-4). It comes from one unidentified film, but "The films" generalizes it to all films (P-19). Since ξ ∝ Hc2(0)^(−1/2), the dependence on the model is weaker than for Hc2(0): a factor of two in Hc2(0) gives about 30 % in ξ.

**Literature.** Ref. 8 reports 7 nm for reactively sputtered ZrN [C-007]; see D-09.

**Alternatives.** None for the arithmetic.

**Standard practice.** Give the range or uncertainty and the sample; state whether other films were measured.

**Strongest reading.** For the film in Fig. 4, ξ(0) ≈ 5–7 nm.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: Fig. 4b; Sec. III p. 4
- **Would settle it:** Hc2(T) for several films across the R□ range, with ξ(0) and uncertainties

### D-09: Agreement with the 7 nm of reactively sputtered ZrN

**Check.** Ref. 8 reports ZrN with "critical temperatures up to … 7.32 K, critical fields of … 6.40 T, and coherence lengths of … 7 nm" [C-007]; the numbers match the comparison. That film has more than twice the Tc of this one (about 3.1 K). Since ξ scales roughly as 1/Tc for similar diffusion constants, the agreement in ξ means that the two films differ in disorder or diffusivity rather than that they are alike. The citation is accurate. I read only the abstract.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-10: Superconducting films are (111)-textured and type-II

**Check.** In Fig. 2, the superconducting films (788 Ω/□ and below) show a dominant (111) reflection; peak intensity ratios are not given in numbers (see B-group). Type-II behaviour follows from Hc2 ≥ 5 T at 2 K, far above any thermodynamic critical field expected for a 3 K superconductor, and from field-broadened transitions. Whether every superconducting film was measured by XRD is not stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-08 (E-03, E-04); D-06 (D-08)
- Registry changes made in this phase: none
