# Group D: Scaling analysis and mechanism

Re-read before judging: Sec. III.A–B, Eq. (2), Fig. 3 (panels e–h rendered at 250 dpi), Figs. S10–S12, S14, S9.

### D-01: E2ω linear in Ex², slopes fall with temperature and saturate

**Check.** Fig. 3(a,b) at 2.25 T and Figs. S10–S11 at six fields show straight lines in Ex² whose slopes fall from 1.7 to ≈ 4–6 K and then level off; Fig. 3(c,d) and S12 show the coefficients and σxx falling together. Shown directly.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: E2ω/Ex² linear in σxx² at each field

**Check.** In Fig. 3(e,f), each field's series is close to a straight line in σxx² over its range (e.g. 2.25 T: ≈ 0.12–0.32 mS²). The linearity holds as stated; the intercepts are taken up in D-04.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: σxx² scaling points to skew scattering as primary origin

**Claim (verbatim).** "which points to dominant axis in Eq. (2) and skew scattering as the primary origin." (Sec. III.B)

**Internal evidence.** Eq. (2) assigns mechanisms to powers of σxx because, in the zero-field Drude limit, σxx ∝ τt (Sec. III.A: "At zero magnetic field, the Drude relation gives τt = σxx(0)m*/(pe²)"). The analysis, however, is done at B = 1.11–2.75 T. With µ = 68.8 m²/Vs, µB ≈ 76–189, so classically σxx = σ0/(1+(µB)²) ≈ pe/(µB²) ∝ 1/τt: the power of σxx no longer maps to the same power of τ, and the coefficient assignment of Eq. (2) does not carry over. Further, these fields are in the SdH regime, where σxx between 1.7 and 6.4 K changes mainly through thermal smearing of Landau levels. At 2.25 T, ℏωc = ℏeB/m* ≈ 4.0 meV; the damping argument 2π²kBT/ℏωc is ≈ 0.72 at 1.7 K and ≈ 2.7 at 6.4 K, so the LK factor X(T) = x/sinh x falls from ≈ 0.92 to ≈ 0.36. This is a large change without any change in scattering. Both E2ω/Ex² (oscillatory in B) and σxx then fall together because both are thermally damped. A smooth monotonic relation between them is expected whatever the scattering mechanism. The scatterer itself barely changes in this range: mobility is limited by remote impurities (A-04), not phonons. Finally, the coefficient changes sign from field to field (Fig. 3e), so it is not a material constant of one scattering process.

**Literature.** The scaling law was derived at zero field with scattering sources added by Matthiessen's rule and σ tuned through scattering times [C-002]. The experimental precedent uses B = 0 and 1.8–100 K, where phonons change σ, and fits the intercept [C-008]. Neither covers the Landau-quantized regime.

**Alternatives.** Thermal damping of any Landau-level-derivative response (including the gate-capacitive mechanism of [C-001], whose amplitude ∝ ∂ρ/∂n is damped like the SdH amplitude). The temperature data cannot separate these from skew scattering.

**Standard practice.** P-54: scaling only where σ is tuned through τ, with all coefficients fitted and reported (departs).

**Strongest reading.** At each field the second-order coefficient and σxx fall together with temperature, approximately as a linear function of σxx². This does not identify a mechanism.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III.A (Drude relation); Fig. 3(e–f); Fig. S12; Table I (τt); C-002; C-008
- **Would settle it:** a mechanism test in which τ is varied independently of Landau-level smearing (e.g. zero-field or low-field scaling with σ tuned by gate or phonons, or a kinetic calculation of the full temperature dependence at fixed B compared with Fig. 3).

### D-04: b and c nearly zero

**Claim (verbatim).** "As bixx and cixx in Eq. (2) are nearly zero, Figs. 3(g–h) essentially display the magnetic-field dependence of aixx" (Sec. III.B)

**Internal evidence.** No fitted values of b or c are reported. The series in Fig. 3(e,f) do not pass through the origin. Read from Fig. 3(e): B = 1.11 T runs from ≈ 0 at σxx² ≈ 0.80 mS² to ≈ 1.95×10⁴ µm/V at 1.6 mS², slope ≈ 2.4×10⁴ per mS², intercept ≈ −1.9×10⁴ µm/V. B = 1.48 T runs from ≈ −0.2 at 0.6 mS² to ≈ −3.0 at 1.0 mS², slope ≈ −7, intercept ≈ +4×10⁴. B = 2.25 T runs from ≈ 0.2 at 0.12 mS² to ≈ 3.1 at 0.32 mS², slope ≈ 14.5, intercept ≈ −1.5×10⁴. Each intercept equals or exceeds the largest signal in its series. With b = c = 0, E2ω/Ex² = aσxx² would vanish only at σxx = 0; instead each series vanishes at finite σxx (≈ 0.8 mS² at 1.11 T). The slopes read here agree with Fig. 3(g) (e.g. 14.5×10⁴ µm V⁻¹ mS⁻² = 14.5×10¹⁰ µm V⁻¹ S⁻² vs ≈ 12.3×10¹⁰ plotted at 2.25 T; ≈ 2.4 vs ≈ 2.9 at 1.11 T), so Fig. 3(g,h) shows slopes of lines with large offsets, not a.

**Literature.** Not needed; the inconsistency is within the figure.

**Alternatives.** The intercept could be absorbed by bσxx with c ≈ 0 only if b is large; either way b and c are not both near zero.

**Standard practice.** Report all fitted coefficients with uncertainties and residuals (P-44–P-46).

**Strongest reading.** Each series is linear in σxx² with an intercept comparable to its range.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(e,f) (series at 1.11, 1.48 and 2.25 T); Fig. 3(g)
- **Would settle it:** the fitted a, b, c with uncertainties for each field.

### D-05: Remote charged disorder is the dominant finite-field mechanism

**Claim (verbatim).** "Scaling analysis identifies long-range small-angle scattering from remote charged disorder as the dominant finite-field mechanism." (Abstract)

**Internal evidence.** The chain is: σxx² scaling ⇒ skew scattering (D-03), and linear transport ⇒ remote impurities dominate momentum scattering (A-04), so "the remote charged impurities constitute the scattering centers for the skew scattering" (p. 5). The first link is Unsupported (D-03). The second link is a non sequitur: the dominant momentum scatterer need not be the dominant source of skewness, and no calculation compares skew rates from remote and other scatterers. The QKE of S6 gives formal expressions but no numbers.

**Literature.** C-003 supports the remote-impurity reading of the mobility, not of the nonlinear signal.

**Alternatives.** As for D-03, including mechanisms that involve no skew scattering [C-001].

**Standard practice.** P-8, P-54 depart.

**Strongest reading.** Remote charged impurities dominate the linear mobility (A-04). Nothing further about the second-order mechanism is shown.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Sec. III.B p. 5; Fig. 3(e–f); A-04; C-002
- **Would settle it:** as for D-03, plus a quantitative calculation showing that remote-impurity skew scattering gives the measured magnitude and temperature dependence.

### D-06: |slope| nearly linear in B

**Claim (verbatim).** "if we plot the absolute value of slopes extracted from Figs. 3(e–f) as a function of B, the resulting curves are nearly straight lines" (Sec. III.B)

**Internal evidence.** Fig. 3(g): ≈ 2.9, 6.1, 7.9, 9.8, 12.3, 17.7 ×10¹⁰ at 1.11, 1.48, 1.67, 1.94, 2.25, 2.75 T. A line through the end points has slope ≈ 9.0×10¹⁰/T and intercept ≈ −7×10¹⁰, i.e. it reaches zero near B ≈ 0.8 T; the points scatter about it by ~10–15%. Six points, absolute values of slopes of alternating sign, no uncertainties (P-3, P-21); fields chosen at oscillation extrema (P-22).

**Strongest reading.** |slope| increases roughly linearly over 1.1–2.75 T, with an offset; it is not proportional to B.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(g,h)
- **Would settle it:** slopes with uncertainties at more fields, including both oscillation phases.

### D-07: Zeeman splitting explains linear growth with B

**Claim (verbatim).** "The net strength of the effective spin-momentum asymmetry set by λkyσz therefore grows linearly with the Zeeman splitting energy, which explains the observed linear increase of the nonlinear response with B." (Sec. III.B)

**Internal evidence.** No calculation of a(B) is shown; gz is not given. Zeeman-proportional growth would pass through the origin, while the data extrapolate to zero near 0.8 T (D-06). Landau-level spacing, filling and oscillation amplitude also change with B over this range, so a linear trend has several candidate causes. The plotted quantities are not a (D-04).

**Alternatives.** Growth of the oscillation amplitude with B through the Dingle factor exp(−π/ωcτq), which rises steeply over 1–3 T; nothing excludes it.

**Strongest reading.** A qualitative suggestion.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(g,h); Sec. III.B
- **Would settle it:** the model's computed a(B) with stated gz, compared with Fig. 3(g,h).

### D-08: Zero-field signal nearly temperature independent

**Check.** Fig. S14(c): E2ω_xxx/Ex² ≈ 3.4–3.6×10³ (units as plotted) from 1.7 to 15 K; transverse ≈ 0. Shown directly.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-09: Zero-field signal is disorder-mediated

**Claim (verbatim).** "The temperature-stable longitudinal signal is therefore disorder-mediated." (S9.A)

**Internal evidence.** The argument is by elimination: QMD and BCD vanish by symmetry for this drive (S9.C) and the clean response vanishes as ω → 0 (S9.D). This eliminates intrinsic band-geometry terms only. Extrinsic circuit or device effects that also give a T-independent longitudinal I² signal at B = 0 are not considered: a nonlinear current contact under voltage drive (B-05), or gate-capacitive density modulation by the drive potential, which gives V2ω ∝ ρ ∂ρ/∂n at B = 0 [C-001]. Fig. S6(b) shows a sharp ≈ 2 µV zero-field peak in a different data set, indicating that the zero-field signal varies between data sets (Q-9).

**Standard practice.** P-8, P-53.

**Strongest reading.** Intrinsic band-geometry contributions are excluded at B = 0 for this drive; the remaining signal's origin is open.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S9.A–D; Fig. S6(b); C-001
- **Would settle it:** the zero-field signal's dependence on gate capacitance or drive grounding, and on the current contacts.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05 (G-01)
- Registry changes made in this phase: none
