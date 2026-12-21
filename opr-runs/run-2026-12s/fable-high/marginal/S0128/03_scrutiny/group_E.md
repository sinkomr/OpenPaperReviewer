# Group E: Model and attribution

Passages re-read for this group: p. 6; Methods pp. 9–11, Eqs. (7)–(11); Fig. 4c; Extended Data Fig. 5. Units of α_xy are 10⁻² A K⁻¹ m⁻¹.

### E-01: Fisher and Langer as the origin of the idea

**Claim (verbatim).** "The effects of longitudinal spin fluctuations on the transport phenomena have long been studied since Fisher and Langer discussed the anomalies in electrical resistivity near the magnetic transition53." (p. 6)

**Internal evidence.** By citation.

**Literature.** The abstract of ref. 53 says that "the dominant contribution to the magnetic resistivity … of a metal is due to the short-range spin fluctuations" and that dρ/dT should vary like the magnetic specific heat [C-007]. It does establish the long history of spin-fluctuation effects on transport near magnetic critical points. The abstract speaks of short-range fluctuations and does not single out longitudinal ones; the full text was not read.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Spin-fluctuation anomalies in resistivity near magnetic transitions have been studied since Fisher and Langer; "longitudinal" is the paper's gloss as far as the abstract shows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-007
- **Would settle it:** A sentence that describes ref. 53 in its own terms.
- **Summary:** The cited abstract supports spin-fluctuation resistive anomalies at magnetic critical points but speaks of short-range, not specifically longitudinal, fluctuations.

### E-02: The model result for α_xy^SFNE

**Claim (verbatim).** "Guided by this intuitive picture, we set … by introducing a phenomenological constant Λxy. Then, in performing the frequency integral of Eq. (8), we assume that the damping coefficient has an imaginary part" (Methods, p. 10; the result is Eqs. (10), (11))

**Internal evidence.** Checks that pass: F(Q) of Eq. (11) is the closed form of ∫₀^Q x⁴/(x² + μ)² dx (verified by differentiation and numerically), the kind of momentum integral a Gaussian propagator gives; F = Q at T_C, matching the cusp heights 0.5, 1.0, 2.0 of Extended Data Fig. 5b; and −0.025 × F(0.5) reproduces the plotted curve (−1.25 at T_C, −0.117 at 1.2 T_C, −0.048 at 0.8 T_C) (P-16). Steps that cannot be followed: v_x(q) in Eq. (8) is not defined; the vertex is not derived but set by Eq. (9); the frequency integral is said to require a complex damping Γ = Γ1 + iΓ2, taken over from superconducting fluctuations; the caption cites an Eq. (12) that is absent; the Kubo formula is cited to ref. 52, an experimental preprint with no such formula [C-005] (P-2).

The larger gap is one of symmetry. A Nernst response must change sign when the field and magnetization are reversed; that is what the experiment isolates (the H-odd part, Eqs. (5), (6)). In Eq. (10) the temperature dependence is F(μ_GL), and μ_GL = |a_GL| + b_GL m_eq² is even in the magnetization. The oddness can only sit in Λ_xy or Γ2, yet Λ_xy is "a phenomenological constant", "T-independent", and neither is given any dependence on H or M. As plotted, the curve is finite on the paramagnetic side with the same constant, where at zero field it must vanish, and it would not contribute to an H-odd signal. If Λ_xy Γ2 is taken proportional to the magnetization, as symmetry requires to leading order, the result acquires a factor M(H, T): M_s(T) below T_C, and above it the induced magnetization, which falls steeply with temperature. The plotted temperature dependence has neither factor (P-26).

**Literature.** In the calculation the paper says it follows, α_xy is obtained "to linear order in magnetic field" [C-004]: the field enters explicitly.

**Alternatives.** Not applicable.

**Standard practice.** A derivation that can be followed, and a result with the required symmetry (P-2, P-26).

**Strongest reading.** A Gaussian-fluctuation integral with a cusp at T_C, multiplied by an undetermined prefactor whose dependence on magnetization, field and temperature is left out.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (5), (6), (8)–(11); p. 6; Extended Data Fig. 5; C-004; C-005
- **Would settle it:** The vertex of Eq. (9) derived, with its dependence on M and H explicit, and α_xy^SFNE recomputed with that factor for the conditions of the experiment.
- **Summary:** The integral and the plotted curve are internally consistent, but the prefactor is a constant with no dependence on field or magnetization, which a field-odd Nernst response must have.

### E-03: The calculation reproduces the measured α_xy

**Claim (verbatim).** "which shows a cups shape around TC and clearly reproduces our experimental results of αxy especially in the paramagnetic regime" (p. 6; Fig. 4c)

**Internal evidence.** The curve has two free numbers, both set by hand: "we set Q = 0.5 and |e|ΛxyΓ2/12π²ξ0²ε0v0 = −0.025 … to qualitatively discuss the origin" (p. 11). The prefactor fixes the height at T_C (−1.25 against the a = 0 point −1.11 ± 0.27) and Q the width. No independent estimate of either is offered, and no measure of agreement is given (P-20, P-21). With the curve recomputed from Eq. (11):

- a = 0, paramagnetic side: data −0.59 ± 0.26, −0.39 ± 0.25, −0.26 ± 0.32, −0.15 ± 0.25 at T/T_C = 1.035, 1.075, 1.11, 1.147; curve −0.48, −0.30, −0.22, −0.16. Agreement within the error bars, on four points whose error bars are 40–170 % of their values.
- a = 0.2, paramagnetic side: data −0.235 ± 0.09, −0.13 ± 0.14, −0.075 ± 0.16 at 1.033, 1.077, 1.117; curve −0.49, −0.29, −0.20. The curve lies above the data by a factor of two or more, and by about three error bars at the first point.
- Ferromagnetic side, both samples: data −0.44 to −0.91 between 0.8 and 0.955 T_C; curve −0.05 to −0.26. The curve is 3 to 17 times too small, which the paper acknowledges.

So the agreement is with one sample, on one side of T_C, after two adjustments. The feature being reproduced is itself marginal (C-05), and for a = 0.2 the data have no maximum at T_C to reproduce.

**Literature.** None needed.

**Alternatives.** Any curve that is finite at T_C and decays over about 0.1 T_C above it passes through the four a = 0 points; the tail of the induced magnetization does so as well (C-01). The comparison does not discriminate (P-12).

**Standard practice.** Parameters fixed independently or fitted with a stated goodness of fit; both samples and both sides of T_C compared on one scale.

**Strongest reading.** With amplitude and cutoff chosen by hand, the model curve passes within the error bars of the four a = 0 points above T_C. It does not describe a = 0.2 above T_C or either sample below it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05, E-02
- **Basis:** paper: Fig. 4c; Methods p. 11; Eq. (11)
- **Would settle it:** Independent estimates of Λ_xy, Γ2 and the cutoff, and a fit to both samples over the full range with a goodness-of-fit measure.
- **Summary:** Two hand-set parameters bring the curve within the large error bars of four a = 0 points above T_C; it misses a = 0.2 by a factor of two and the ferromagnetic side by 3 to 17.

### E-04: Demonstration of a Nernst effect driven by longitudinal spin fluctuations

**Claim (verbatim).** "In conclusion, we demonstrate the Nernst effect driven by the longitudinal spin fluctuations." (p. 7; title; p. 6)

**Internal evidence.** The attribution rests on three things. (1) A signal that survives T_C while the Hall effect does not: shown only as an in-field S_xy against a zero-field Hall intercept (C-01, C-02). (2) A peak of α_xy at T_C: one point at 1.2–1.4 error bars in a = 0, no peak at T_C in a = 0.2, and dependent on an undocumented sign and on the temperature registration (C-05, C-06, B-08). (3) A calculation that "validates" the picture: a two-parameter curve that agrees with four points of one sample and lacks the field-odd factor a Nernst response needs (E-02, E-03). The measured S_xy itself shows no enhancement at T_C; it falls monotonically through it in both samples (Fig. 4a,b), unlike the concept drawing of Fig. 1.

**Literature.** The paper's own references show that a Nernst signal near T_C in an applied field has ordinary precedents [C-005] and that the Mott relation is not tested by the comparison made [C-001], [C-010].

**Alternatives.** (i) Conventional anomalous response to the magnetization induced by 0.33 T, 0.12 T at T_C for a = 0; not considered in the paper. (ii) A spread of Curie temperatures or a temperature offset between instruments. (iii) Magnetic scattering or drag contributions persisting to T_C (D-03). (iv) For a = 0.2, possibly effects of the canted structure that ref. 35 reports for Cr-substituted MnSb [C-006]. No measurement in the paper has a different outcome for any of these and for the proposed mechanism (P-7, P-11). The specific signatures of a critical longitudinal fluctuation effect, its suppression and rounding by field and its scaling with reduced temperature, are not measured: one field, one sample per composition, steps of about 18 K.

**Standard practice.** For a new mechanism: the field dependence, a second sample or method, the full temperature range, and alternatives excluded by measurement (P-11, P-12, P-13).

**Strongest reading.** In 0.33 T the transverse thermoelectric signal of two (Mn,Cr)Sb samples persists to somewhat above T_C, and a fluctuation picture is one candidate explanation of that tail. That is a different and much weaker statement than a demonstrated mechanism; the claim as written has no narrower form that the evidence establishes.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-01, C-02, C-05, D-06, E-02, E-03
- **Basis:** paper: Fig. 4a,b,c; Methods pp. 8–11 (0.33 T, intercept definition, Eqs. 9–11); Extended Data Fig. 2a; C-001; C-005
- **Would settle it:** S_xy and ρ_xy measured on the same bar against field and in 2–5 K steps through T_C, compared with M(H, T): a contribution that does not scale with M(H, T) and is suppressed by field as critical fluctuations are would support the claim.
- **Summary:** The attribution rests on an in-field versus zero-field comparison, a one-point peak and a two-parameter curve without the required field-odd factor; ordinary explanations are not tested.

### E-05: Why the model fails in the ferromagnetic region

**Claim (verbatim).** "differ from each other in the ferromagnetic region probably because we phenomenologically introduce the coefficient Λxy as a T-independent parameter" (p. 6)

**Internal evidence.** No calculation or estimate is offered; the sentence is hedged ("probably"). A simpler reason is available from the paper's own framework: below T_C the conventional anomalous α_xy of the ordered state is present (the paper says it "is expected to vanish" only at T_C), and the plotted data are the total α_xy, not a fluctuation part. The comparison in the ferromagnetic region is therefore between a total and one proposed component, and a difference is expected whatever Λ_xy does.

**Literature.** None needed.

**Alternatives.** As above; also the missing magnetization factor in the prefactor (E-02).

**Standard practice.** Subtract or model the conventional term before comparing.

**Strongest reading.** The model does not describe the ferromagnetic side; the reason is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: p. 6; Fig. 4c
- **Would settle it:** A decomposition of α_xy below T_C into a conventional part and a fluctuation part, with the model compared to the latter.
- **Summary:** The explanation is offered without support; the total α_xy below T_C includes the conventional anomalous term, which alone would account for a difference.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04 (F-01, F-02, F-03)
- Registry changes made in this phase: none
