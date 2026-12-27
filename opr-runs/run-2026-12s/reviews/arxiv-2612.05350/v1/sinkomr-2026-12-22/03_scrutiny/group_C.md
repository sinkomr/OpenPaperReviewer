# Group C: Regimes, mechanism and phase diagram

### C-01: crossover from vortex motion to paraconductivity

**Claim (verbatim).** "The temperature- and field-dependent nonreciprocal coefficient reveals a crossover from vortex-motion-dominated transport to fluctuation-induced paraconductivity" (abstract)

**Internal evidence.** The only quantitative support is the inset of Fig. 2f, at 1 T: a (T − T_BKT)^(−3/2) curve over about 2.2–3.2 K and a (1 − R/R_N)² curve over about 8–16 K. Between 3 and 8 K, which holds most of the signal at most fields, neither is drawn. T_BKT, prefactors, fit ranges and residuals are not given, and no R(T) Halperin-Nelson or I–V exponent analysis fixes T_BKT independently. At other fields no fit is shown.

**Literature.** Both forms are the ones used by Itahashi et al. for SrTiO3, where T_BKT came from a Halperin-Nelson fit to R(T), R_N was defined, and the γ curves showed distinct kink and peak structures at the crossover [C-001].

**Alternatives.** A (T − T0)^(−3/2) curve with T0 free can follow a steep rise over 1 K whatever its cause; here the rise is a ratio of two quantities near zero (B-04). The high-T tail of γ falls as R approaches R_N for any signal that needs superconductivity, including a thermal one (B-02).

**Standard practice.** Independent T_BKT, stated ranges, fits at several fields (P-10).

**Strongest reading.** At 1 T, γ(T) has a low-temperature upturn and a high-temperature tail whose shapes are compatible with the vortex and paraconductivity forms.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f inset; C-001
- **Would settle it:** T_BKT from R(T) and V(I) at each field, then γ fitted with that value fixed; the assignment fails if the exponent or T0 does not match.
- **Summary:** Two narrow-range fits at one field, without an independent T_BKT, do not establish the regimes.

### C-02: fits of the two regimes in the inset

**Claim (verbatim).** "the high-temperature response can be described by the paraconductivity contribution, while the low-temperature response is consistent with the vortex-motion contribution." (§2.1)

**Internal evidence.** The dashed curves in the inset follow the data in their windows; the wording is about compatibility. No parameters or T_BKT are given.

**Literature.** Forms as in [C-001].

**Alternatives.** Other forms were not compared.

**Strongest reading.** The claim as a statement of compatibility, at 1 T only and over the drawn windows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2f inset; C-001
- **Would settle it:** fit parameters, ranges and residuals.
- **Summary:** Compatibility holds only at 1 T and over limited, unstated windows.

### C-03: the phase diagram

**Claim (verbatim).** "The evolution of |γ| with temperature and magnetic field allows us to construct the phenomenological nonlinear transport phase diagram shown in Figure 2g." (§2.1)

**Internal evidence.** The "R^2ω max" and "R^2ω = 0" points are read directly from Fig. 2c and agree with it. The rule that places the "vortex motion" (1–3 T), "paraconductivity" (1–7 T) and BKT points is not stated. A BKT point is plotted at 0 T, where R^2ω = 0 and γ is undefined, and no R(T) or I–V analysis is shown that would give it. The regime boundaries extend to 0 K and to fields without points, from a G-L fit with no parameters.

**Literature.** The 2D G-L form cited for the boundaries describes an upper critical field [C-004 discusses its limits]; no source is given for applying it to crossover lines.

**Alternatives.** The vortex and paraconductivity boundaries could be fit-window edges, not physical lines.

**Standard practice.** State the criterion for every marker (P-10).

**Strongest reading.** A map of where R^2ω peaks and vanishes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2g and caption; C-004
- **Would settle it:** the criterion and data behind each marker, including the 0 T BKT point.
- **Summary:** Peak and zero lines are data; the regime boundaries have no stated criteria.

### C-04: BKT transition and field-generated vortices in the low-temperature regime

**Claim (verbatim).** "In the low-temperature vortex-motion regime (i), the system undergoes a Berezinskii-Kosterlitz-Thouless (BKT) transition, and vortices generated under in-plane magnetic fields are driven by the transport current." (§2.1)

**Internal evidence.** No BKT analysis of R(T) or V(I) is shown. Fig. 2a draws vortex lines along the in-plane field with a density graded through the film thickness; nothing measures that. BKT physics concerns thermally excited vortex–antivortex pairs with cores normal to the film, not vortices induced by an in-plane field.

**Literature.** For a film thinner than λ, a vortex lying parallel to the surface is unstable when d < about 4.4 ξ(T) [C-003]. With d ≈ 10 nm and ξ ≈ 5–8 nm (7.8 nm at 5 K from Fig. 1e; about 5.4 nm extrapolated to 0 K with T_C ≈ 9.7 K), d/ξ ≈ 1.3–2 (estimate). The same source argues that such films can still dissipate through thermally activated perpendicular vortices tuned by the parallel field [C-003], so vortex dissipation is not excluded; the in-plane vortex lines of Fig. 2a are what lacks support. Wang et al. report thermally activated resistance in H∥ in Nd nickelate films and read it as evident vortex motion, contrary to complete exclusion [C-004].

**Alternatives.** Perpendicular vortex–antivortex pairs whose motion is biased by the in-plane field; vortices from a field tilt; inhomogeneous or granular superconductivity. The paper discusses inhomogeneity but does not test among these.

**Standard practice.** Show the BKT signatures and explain how in-plane flux enters a film of this thickness (P-10, P-13).

**Strongest reading.** Vortex motion is a possible origin. The paper calls Fig. 2a a proposed mechanism, but plots BKT points in Fig. 2g and states the vortex regime in the abstract without that hedge.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, §2.1; C-003; C-004
- **Would settle it:** V ∝ I^a(T) and Halperin-Nelson analysis, and dependence of γ on a controlled small out-of-plane field.
- **Summary:** No BKT evidence is shown, and the in-plane vortex lines drawn are not expected in a film this thin without further argument.

### C-05: nonuniform reduction as a source of inversion breaking

**Claim (verbatim).** "The out-of-plane polarity potentially arising from nonuniform topochemical reduction can break inversion symmetry and may give rise to asymmetric vortex dynamics." (§2.1)

**Check.** The sentence is explicitly conditional. Asymmetric residual oxygen and nonreciprocity have been reported in La-based nickelate superlattices [C-002]; it was not measured in this film.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Stated as a possibility, with a relevant precedent in a related system.

### C-06: signal vanishes with superconductivity

**Check.** R^2ω falls to zero within the plotted scale above about 12–13 K (Fig. 2c, e), where R^ω reaches R_N (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, e
- **Summary:** The normal state shows no signal on the plotted scale.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
