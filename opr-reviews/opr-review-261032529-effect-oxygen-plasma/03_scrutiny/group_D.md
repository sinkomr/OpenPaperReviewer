# Group D: Switching currents and their analysis

Re-read: Sec. II.B.2, III.B.2, IV.C, Appendix A; Fig. 3 (page 7) and Fig. 4 (page 10), viewed as images; Tables I and II.

### D-01: Switching currents at 4.2 K

**Check.** Recomputed Jsw = Isw/(500 nm × d_XRR): 6.21, 4.92, 5.91, 5.44 MA/cm². These match the text, and the 5%, 13% and 21% differences are correct. Each value is the larger of two sweeps, with no distribution or uncertainty (P-13, P-15). The thicknesses come from [23] (A-05), which affects the conversion to density but not the measured currents.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: No systematic dose dependence at 4.2 K

**Claim (verbatim).** "The switching current densities of 4.9–6.2 MA/cm2 at 4.2 K show no systematic dependence on the plasma dose." (Abstract; Sec. III.B.2)

**Internal evidence.** The densities are not monotonic in dose (6.2, 4.9, 5.9, 5.4), and the currents even less so (354, 290, 378, 351 µA). As a description of these four values the claim holds. The caveats concern what it can support. Each dose is a single wire (P-12, P-43). All three treated densities lie below the untreated one, by 5–21%, and the density reductions are in part the counted oxide thickness. Two sweeps per point do not give a switching distribution. The paper does not explain the B_20s value, which is 18% below A_0s in current.

**Alternatives.** Wire-to-wire variation (for example edge roughness after etches of different durations) of order 10–20% would mask or mimic a dose effect. It is not quantified.

**Strongest reading.** In these four wires the 4.2 K switching current shows no monotonic dependence on dose.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-03: Temperature dependence follows the dirty-limit KL depairing current

**Claim (verbatim).** "Their temperature dependence follows the dirty-limit depairing current of Kupriyanov and Lukichev" (Abstract; Sec. III.B.2, Eqs. (1)–(2), Fig. 3)

**Internal evidence.** Tcfit is set from 4–5 near-transition points and held fixed, and the KL closed form (Eq. 2, from [36]) is fitted with one free amplitude, giving R² = 0.987–0.999. Fig. 3(a) shows systematic misfit. For A_0s the data lie above the fitted curve from about 8.5 to 12 K. In Fig. 3(b) B_20s saturates 9% below and D_60s 5% above the KL prediction, attributed to the finite fit window "within 1.2 standard deviations of the extrapolation uncertainty", an uncertainty that is not given (P-41). There are no residuals (P-40) and no comparison with an alternative form, such as (1−t²)^(3/2) or an edge-barrier law, which at R² ≈ 0.99 would probably fit as well (P-42). The fitted temperature scale Tcfit exceeds the resistive Tc by 0.6–1.6 K, so the agreement is with KL after a free rescaling of temperature, not on the resistive Tc scale. The closed form gives KL(0) = 0.41, so it saturates at 0.41^(2/3) = 0.55 in Fig. 3(b), not at the exact 0.53. The caption's 0.55–0.56 may partly reflect this rather than only the finite window.

**Literature.** Clem and Kogan give the exact dirty-limit ratio jd(0)/jGL(0) = 1.491/3.865 = 0.386 [C-001]. Charaev et al. give the closed-form KL(T) used here [C-002]. The abstract of [35] states that jc(T) deviates from the GL (Tc−T)^(3/2) law away from Tc [C-008].

**Alternatives.** Other Ic(T) forms that reduce to (1−t)^(3/2) near Tc and saturate at low T, such as edge-barrier-limited switching. The paper does not test them.

**Standard practice.** Residuals, free-Tc fits, and comparison with alternative models (P-39–P-42).

**Strongest reading.** With a sample-specific temperature scale Tcfit, the KL dirty-limit shape describes Jsw(T) for t ≈ 0.3–1 to within about 10%. Discrimination from other saturating forms is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), (b); Sec. III.B.2; C-001; C-002
- **Would settle it:** fit residuals and a comparison with an alternative Ic(T) model, with Tc fixed to the resistive value as a check.

### D-04: Tcfit offset comparable to NbTiN wires

**Claim (verbatim).** "Tcfit exceeds the resistive midpoint by 0.6–1.6 K. A comparable offset between the supercurrent and resistive temperature scales has been reported for disordered NbTiN wires [38]." (Sec. III.B.2)

**Check.** Hortensius et al. report that a KL fit "gives us a critical temperature Tc = 11.1 K, in contrast to Tc determined from low-bias R(T) measurements of 9.5 K", a 1.6 K offset, and that they "systematically observe such a difference" [C-003]. The citation supports the statement. That the offset spans 1 K across four nominally similar wires here is taken up in E-02.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: Diffusion coefficient

**Claim (verbatim).** "The electron diffusion coefficient, D = 0.53 cm2/s, was determined from the upper critical field of an untreated film deposited with the same process (Appendix A). The same value is used for all four samples" (Sec. III.B.2; Appendix A)

**Internal evidence.** Recomputed with Eq. (A1): D = 4kB/(πe × 2.07 T/K) = 0.530 cm²/s. Bc2(0) = 0.69 × 11.55 K × 2.07 T/K = 16.5 T (16.6 in the paper), and ξ(0) = 4.45 nm. Fig. 4 shows a linear Bc2(T) consistent with the stated slope. The method and the numbers are sound for the Hall-bar film. Two points. The Hall bar is a different film (Tc 11.55 K against 12.13 K for A_0s). Using the same D for the treated samples is an assumption that the authors plan to test (Sec. V). The midpoint criterion and the field range (near Tc) are stated.

**Literature.** Charaev et al. report D = 0.56 cm²/s for sputtered NbN [C-002], in line with the paper.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-06: Depairing currents 13.6–17.8 MA/cm²

**Claim (verbatim).** "The resulting depairing currents lie between 13.6 and 17.8 MA/cm2, i.e., between 875 and 1012 µA (Table II)." (Sec. III.B.2; Eq. (3))

**Internal evidence.** Recomputed for A_0s: Δ0 = 2.0 kB × 12.13 K, ρopt = 213.2 µΩ cm, D = 0.53 cm²/s. This gives Jdep(0) = 17.8 MA/cm² and Idep = 1012 µA. For D_60s it gives 13.6 MA/cm² and 875 µA. Both match Table II. ξ = 4.09 nm and λ = 412 nm also check.

**Literature.** Clem and Kogan give jd(0) = 1.491 N(0)e Δ0^(3/2) √(D/ħ) with σn = 2e²N(0)D [C-001], which yields the prefactor 1.491/2 = 0.745 of Eq. (3). Bolle et al. report 2Δ0/(kB Tc,DC) = 4.00 for 10 nm PE-ALD NbN, i.e. β0 = 2.0 [C-004]. Both inputs are confirmed.

**Strongest reading.** The calculation is correct for the inputs chosen. Uncertainties are not propagated (P-16), and the result depends on choosing ρopt (see D-07).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-07: Depairing efficiency 39–46%

**Claim (verbatim).** "the extrapolated switching currents reach 39–46% of the depairing current calculated from the optical resistivity and the diffusion coefficient" (Abstract; Table II)

**Internal evidence.** Recomputed η: 0.403, 0.390, 0.446, 0.464, matching Table II. η scales as ρ, as β0^(−3/2) and as √D. Using ρdc instead of ρopt raises Jdep's denominator by 2.49, giving η ≈ 1.0. That is the entire range from "less than half of their intrinsic limit" to "at the limit". The paper argues for ρopt (the grain interior carries the supercurrent) but does not test the choice. In a granular film the superfluid stiffness across boundaries is also reduced, which is an argument for ρdc. β0 = 2.14 [34] instead of 2.0 would lower η by about 10%. Jsw(0) is an extrapolation (D-03), and no uncertainty is given for η (P-16).

**Literature.** Charaev et al. compute jCdep from the dc "residual resistivity" of the strip core, not an optical value [C-002]. The paper's choice therefore differs from the practice of the source of its closed-form expression.

**Alternatives.** η ≈ 1 with ρdc. Nothing in the paper decides between the two values.

**Strongest reading.** Using ρopt, β0 = 2.0 and D = 0.53 cm²/s, Isw(0)/Idep(0) ≈ 0.39–0.46, with no dose trend. The absolute value depends on the resistivity chosen, by up to a factor 2.5.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Tables I and II; Eq. (3); C-002
- **Would settle it:** an independent measurement of the superfluid density (kinetic inductance or THz λ) on these films to fix the resistivity entering Jdep.

### D-08: Agreement with the width dependence of [37]

**Claim (verbatim).** "in agreement with the width dependence reported for nanowires from the same process"; "approximately 0.43 interpolated at 500 nm" (Abstract; Sec. IV.C)

**Internal evidence.** η = 0.39–0.46 brackets the quoted 0.43. Whether [37] computed its efficiency with optical or dc resistivity, and with which β0 and D, is not stated. A like-for-like comparison cannot be confirmed (P-47). The thesis gives no page or figure.

**Literature.** [37] could not be found online in this run [C-009].

**Strongest reading.** The numbers quoted from [37] bracket this paper's η, but whether the comparison is like for like cannot be checked.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Sec. IV.C; C-009
- **Would settle it:** the thesis figure and the resistivity and gap used there.

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02 (E-08), D-07 (E-03, E-07)
- Registry changes made in this phase: none
