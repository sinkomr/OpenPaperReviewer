# Group D: Field-induced Fermi liquid and magnetoresistance

Re-read before writing: Sec. II.c (pp. 4-5), Fig. 2(b)-(c) at 250 dpi, Supp. d-e, Figs. S3(b), S5.

### D-01: Maximum near 2 K and decrease below 1.5 K at 1 T

**Check.** The 1 T curve in Fig. 2(b) peaks at about 1.7-2 K (12.15 mΩ) and falls to 11.75 mΩ at 20 mK, as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: R = R0 + AT² for µ0H ≥ 2 T, well established for ≥ 3 T

**Claim (verbatim).** "Indeed, for larger fields µ0H ≥ 2 T, R(T) evolves towards a Fermi liquid behavior R(T) = R0 + AT2 at lowest temperatures. This power law is well-established for µ0H ≥ 3 T." (II.c, p. 4)

**Internal evidence.** Fig. 2(b) shows, from 2 T upward, curves that flatten towards T = 0 and rise with a positive curvature, the shape of a T² law; fitted A values are given for 2-18 T (Fig. 2c lower inset) and fall smoothly with field. Not shown: R versus T², a log-log plot of R − R0, the fitted exponent, the upper limit of each fit, or uncertainties on A (P-3, P-11 depart). Several curves show a small step near 0.8 K where two data sets are joined (Fig. 2b, 1-6 T); it lies near the upper end of the low-field fits.

**Literature.** T² resistivity in field-polarized heavy-fermion states is routine (e.g. UBe13 [C-010, abstract: "For 12 T ≽ H ≽ 4 T, the magnetoresistivity can be fitted by ρ(T,H) = ρ0(H) + A(H)T2"]).

**Alternatives.** An exponent between 1.5 and 2 over a short window can look quadratic; the agreement of A with γ² (D-05), an independent thermodynamic quantity, makes a Fermi-liquid form likely. Self-heating by 30 µA at 20 mK and thermometer magnetoresistance at 18 T (P-43, P-56, P-57) would flatten the lowest-T points and could mimic saturation; they are not addressed, but would bias A, not create T² behaviour over 1-5 K at 18 T.

**Standard practice.** A careful demonstration shows the exponent with its fitting window; here it is shown only through curve shapes and A values. This is a reporting gap, not a reason to doubt a routine result.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-03: T² range extends above 5 K at 18 T

**Check.** The 18 T curve in Fig. 2(b) rises smoothly from 7.15 to about 7.55 mΩ between 0 and 5 K with positive curvature throughout, consistent with T² to the top of the range; no fit is shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: T-independent Cel/T from 0.04 to 0.4 K at 7 T after nuclear subtraction

**Claim (verbatim).** "After subtraction of this nuclear part (see supplementary Section 4), a well-defined T -independent Cel/T emerged, extending e.g. from 0.04 K up to 0.4 K at µ0H = 7 T, over one T decade." (II.c, pp. 4-5)

**Internal evidence.** Fig. S3(b) shows Cel/T at 7 T nearly flat at about 0.3 J/mol K² between about 0.05 and 0.4 K, with point-to-point scatter of order ±10%; the 3-8 T curves are similar. The subtraction model (C/T = γ + α/T³) is stated, but the fitting window, the α values and their field dependence are not (P-47, P-59 depart). γ and α are fitted together over the range where the plateau is then reported, so the flatness is partly built in by the fit.

**Literature.** Not needed.

**Alternatives.** A misestimated nuclear term would tilt the low-T end of the plateau; the plateau extending up to 0.4 K, where the nuclear term is small, limits this. The "supplementary Section 4" is section d.

**Standard practice.** P-47: background-subtraction range and sensitivity not reported; P-10 complies (raw data in Fig. 1c).

**Strongest reading.** As written, with γ uncertain by the unreported effect of the nuclear fit.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-05: A scales with γ²

**Claim (verbatim).** "Notably, the field dependence of γ2 scales nicely with the field dependence of the A-coefficient of the resistivity, see Fig. 2(c), as expected for a Fermi liquid." (II.c, p. 5)

**Internal evidence.** Fig. 2(c) shows six points (2-8 T) on a straight line. Read from the figure (approximate; no table is given): (γ², A) ≈ (1.24, 485), (0.57, 255), (0.33, 155), (0.21, 113), (0.10, 65), (0.07, 48), in J² mol⁻² K⁻⁴ and µΩ K⁻². The line has a small positive intercept (about 20 µΩ K⁻²), so the ratio A/γ² rises from about 390 at 2 T to about 600-700 at 7-8 T. A linear relation holds; strict proportionality holds only approximately. No error bars are given (P-3, P-23 depart); the 7-8 T points have the smallest γ and the largest relative uncertainty from the nuclear subtraction.

**Literature.** In Fermi liquids A/γ² is expected to be constant for fixed carrier density and dimensionality [C-008].

**Alternatives.** Both A and γ fall monotonically with field, so some correlation is guaranteed; the near-zero intercept is the informative part and is present.

**Standard practice.** P-69 (ad hoc): the ratio is not given in absolute units.

**Strongest reading.** A is a linear function of γ² between 2 and 8 T with a small offset; A/γ² is constant to within a factor of about 1.6-1.8.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); C-008
- **Would settle it:** a table of γ(H) and A(H) with uncertainties and a fit of A = cγ² through the origin.

### D-06: Conclusive evidence for a field-induced Fermi-liquid state above 1 T

**Claim (verbatim).** "a T -independent Cel(T)/T = γ value, and a scaling A ∝ γ2 provides conclusive evidence for a field-induced Fermi liquid state for fields larger than 1 T." (II.c, p. 5)

**Internal evidence.** Three independent signatures (D-02 transport, D-04 thermodynamics, D-05 their correlation) point the same way for 2-8 T, and T² persists to 18 T. "Larger than 1 T" means the measured fields ≥ 2 T; at 1 T itself R(T) shows a maximum, not T² (D-01), so the boundary lies between 1 and 2 T. The abstract's "restores coherent metallic behavior" implies a coherent state existed before; at zero field it did not (B-05), and a large residual resistance remains at 18 T (57% of the zero-field value).

**Literature.** The combination T², constant γ and A ∝ γ² is the standard Fermi-liquid diagnosis [C-008].

**Alternatives.** A field-polarized paramagnet beyond a suppressed AFM phase is itself a Fermi liquid; that is consistent with, not alternative to, the claim.

**Standard practice.** Complies in kind (P-13), with the reporting gaps listed in D-02 and D-05.

**Strongest reading.** As written, for H ≥ 2 T, with "coherent" meaning Fermi-liquid T² transport on top of a large residual resistance.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-07: Strong decrease of the effective mass

**Check.** γ falls from about 1.85 to 0.29 J/mol K² between 1 and 8 T and A by a factor of ten (Fig. 2c insets); the inference of a reduced quasiparticle mass is the standard reading.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-08: R0 decreases by almost 40% from 0 to 18 T

**Check.** Read from Fig. 2(b): R(20 mK) = 12.45 mΩ at 0 T and 7.15 mΩ at 18 T, a decrease of 1 − 7.15/12.45 = 43%; Fig. 3(b) shows R/R0 = 0.57 at 18 T. "Almost 40%" slightly understates the decrease shown. This is a large negative magnetoresistance by any standard and needs no absolute resistivity.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-09: A versus γ² follows the Kadowaki-Woods relation

**Claim (verbatim).** "The T2 coefficient A versus γ2 from 2 T to 8 T following Kadowaki-Woods relation." (Fig. 2(c) caption)

**Internal evidence.** The Kadowaki-Woods relation is a statement about the value of A/γ² in µΩ cm mol² K² J⁻² across materials. The paper has only resistance (mΩ), because no geometric factor was obtained (II.a), and labels A in "µΩ-K−2", a resistance unit. The ratio therefore cannot be compared with the Kadowaki-Woods value; Fig. 2(c) shows only an approximately linear A(γ²) within this one sample (D-05).

**Literature.** The Kadowaki-Woods ratio is aHF ≈ 10 µΩ cm mol² K² J⁻² for heavy fermions [C-008]; UBe13 is a known outlier [C-008].

**Alternatives.** Not applicable.

**Standard practice.** P-41 departs (no resistivity), P-69 departs.

**Strongest reading.** A is approximately linear in γ² within this sample; no statement about the Kadowaki-Woods ratio is possible.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(c), II.a; C-008
- **Would settle it:** the absolute resistivity of the measured sample (geometry or a reference sample) to give A/γ² in µΩ cm mol² K² J⁻².

## Group D summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04 (E-02), D-08 (F-03, F-15, G-01), D-02 (G-01)
- Registry changes made in this phase: none
