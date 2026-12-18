# Group E: Second-harmonic modulation and the effective electrostriction coefficient

### E-01: SH intensity follows E_THz(t), −3% at −0.3 MV/cm, linear in field

**Check.** Fig. 4h shows ΔI_SH/I0 reaching ≈ −0.03 (± 0.003) at the negative field extremum, following E_THz(t); Fig. 4i has about 15 points close to a line through zero (scatter ≈ ± 0.004). Supp. Fig. S6 shows a quadratic dependence on the probe power and Fig. S7 a cos θ dependence on the THz polarization angle (+0.016 at 0°, −0.016 at 180°, ± 0.003). The observation is clear. Both S6 and S7 are what any signal that is linear in E_z and proportional to the SH intensity would show, including linear-optical modulation of the SH light (E-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A −3% field-linear SH modulation that follows the waveform is evident in Fig. 4h,i.

### E-02: ΔP_NL/P0 ≈ −1.5%

**Claim (verbatim).** "the observed SHG modulation corresponds to a relative change in nonlinear optical polarization … of approximately −1.5%" (p. 12)

**Internal evidence.** The arithmetic (half of −3%) is right. The step to a nonlinear polarization assumes that the detected SH change is entirely a change of the nonlinear polarization of the crystal. The detected quantity is the SH power transmitted through a 0.5-mm crystal, with the fundamental and SH both travelling through it. The paper's own data show that linear transmission at both wavelengths changes by amounts of the same size: ΔT/T0 at 400 nm is −3.5% at −0.3 MV/cm (Supp. Note 6), against ΔI_SH/I0 = −3.0% at −0.3 MV/cm; at 800 nm the transmission changes by −3% at −0.4 MV/cm, about −2.3% at −0.3 MV/cm by the linear dependence of Fig. 4c; and I_SH scales as the fundamental squared. The SH trace of Fig. 4h and the 400-nm transmission trace of Fig. 4e have the same sign and a similar shape and size (main negative extremum ≈ −0.031 against ≈ −0.035; the positive lobe near 0.25 ps ≈ +0.025 against ≈ +0.035; read at 300 dpi). The simplest linear-optical estimate, with no modelling of phase matching, comes close to the whole SH change: for a uniform index change each Fresnel interface carries half of the two-interface ΔT/T0; the fundamental enters through the 800-nm entrance interface and enters the SH intensity squared, and the SH leaves through one 400-nm interface. At the field of the SH dip as drawn in Fig. 4h and 4i (≈ 0.24 MV/cm, not the −0.3 MV/cm quoted) this gives ≈ 2 × 0.94% + 1.24% ≈ −3.1%, against −3.1% observed; with the quoted −0.3 MV/cm it gives ≈ −4.0% against −3.0%. This is a plausibility check (±30% on the readings), not a model. A 4% index change at both wavelengths, if uniform, also changes the phase mismatch: Δk L from the paper's indices is ≈ 1.2 × 10³ rad (Δk = 4π (n2ω − nω)/λ, n2ω − nω = 0.157, L = 0.5 mm), and a change of 8% in the index difference (from the paper's own Δn/n values at the two wavelengths, −4.05% and −4.34%) shifts it by ≈ 100 rad, many Maker fringes, with no modelling of how that enters the detected SH. No measurement separates these linear-optical effects from a change of the nonlinear polarization (no SHG in a geometry or crystal where the linear transmission is unchanged, no reference crystal).

**Alternatives.** A pure linear-optical change in transmission and phase matching that would give the same sign, a similar size and the same cos θ and linear-field dependences; the paper does not exclude it.

**Standard practice.** THz-field-induced SHG is normally interpreted with the linear-optical changes at ω and 2ω measured and divided out, or in a thin sample where propagation and phase matching are negligible (P-26).

**Strongest reading.** A −3% THz-linear change of the transmitted SH intensity is observed; that half of it is a −1.5% change of the nonlinear polarization is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 12; Fig. 4e,h; Supp. Note 6 and 9; Fig. 4c
- **Would settle it:** SH measured with the linear transmission at ω and 2ω recorded in the same shots and divided out, or in a thin film.
- **Summary:** The SH change is of the size a uniform linear-optical (Fresnel) change at 800 and 400 nm would give, so a linear-optical origin is not excluded.

### E-03: ΔP3/P_S taken equal to ΔP_NL/P0

**Check.** The assumption is stated, not tested: it requires the SH polarization to be proportional to P_S and to nothing else that the field changes. The χ(2) of LiNbO3 is a nonlinear coefficient d33 in the 3m tensor (Supp. Note 9), not a measure of P_S; a field-induced change of d33 through the electro-optic or EFISH-type term g_zzzz (Supp. Eq. S8) is a different quantity from a change in P_S. Supp. Note 9 notes that such field-induced SH modulation occurs in many non-ferroelectric materials too (liquids, BBO, GaP), which also shows that it is not a measure of polarization change specifically.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: p. 12; Supp. Note 9 (list of materials)
- **Would settle it:** an independent measure of ΔP (for example the THz-radiated field or a calibrated linear-dielectric measurement) to compare with the SH estimate.
- **Summary:** An untested assumption that SH modulation measures the change of spontaneous polarization, in a paper that itself lists non-polar materials with the same effect.

### E-04: Effective electrostriction coefficient and the "marked departure from static"

**Claim (verbatim).** "we further quantify the effective electrostriction coefficient, revealing a marked departure from static polarization-lattice coupling." (Abstract; p. 12: Q33 = 2.03 × 10⁻³ m⁴/C², "eight times smaller than the estimated static value ~ 1.65 × 10⁻² m⁴/C²")

**Internal evidence.** Recomputed from the paper's inputs: Q33 = (Δc/c) / (2 P_S ΔP3) with Δc/c = 1.43 × 10⁻⁵ at 0.14 MV/cm, ΔP3/P_S = 1.5% × (0.14/0.3) = 0.70%, P_S = 0.71 C/m²: Q33 = 1.43 × 10⁻⁵ / (2 × 0.71 × 0.0050) = 2.0 × 10⁻³ m⁴/C² (agrees), and static 6 × 10⁻¹² / (2 × 0.71 × 8.854 × 10⁻¹² × 29) = 1.65 × 10⁻² (agrees); the ratio is 8.1. The two ingredients, however, come from different crystals and geometries at the same nominal free-space amplitude: Δc/c from the z-cut crystal with the THz at 58.6° from the normal (B-05: the c-axis field inside is ≈ 0.044 E), and ΔP/P_S from the x-cut crystal with E ∥ c in the plane (tangential field, transmitted fraction t = 2/(1 + n) ≈ 0.31 with n ≈ √ε33 ≈ 5.3–5.5, using the paper's ε33 = 28.6–30). The ratio of the two internal-field factors is t/ζ = 0.31/0.044 ≈ 7.2 (range 6.8–7.4 over ε33 = 28.6–30 and in-plane ε of 28.6–43). Referring each response to the field inside its own crystal multiplies Q33 by that factor: 2.03 × 10⁻³ × (6.8–7.4) = 1.4–1.5 × 10⁻² m⁴/C², that is 85–90% of the paper's static 1.65 × 10⁻². Reading Fig. 4h and 4i at 300 dpi, the −3% point lies at ≈ 0.24 MV/cm (the field trace dips to ≈ −0.24 MV/cm and the data of Fig. 4i end at ≈ 0.235 MV/cm, the line reaching 3% at ≈ 0.24), not at −0.3 MV/cm; with that field the SH input at 0.14 MV/cm is 0.87%, Q33 = 1.6 × 10⁻³ and the corrected value is 1.1–1.2 × 10⁻² m⁴/C², 67–73% of the paper's static value. The static comparator matters as well: the paper's other static d33 (16 pm/V) would give a static Q33 of 4.4 × 10⁻² and the corrected value would be 25–35% of it, a factor 3–4 below, so a residual departure is neither shown nor excluded. (Sensitivity: the factor scales with ε33 through ζ ∝ 1/ε33 and is insensitive to the in-plane ε; absorption, which the paper's own Table S1 makes large at 1.7 THz, would change it.) So the claimed eightfold departure is accounted for by the difference in internal field between the two geometries to within the spread of the inputs. Independently, E-02 shows the polarization input may be a linear-optical artefact, and E-06 shows the static comparator is uncertain by a factor of 2.7.

**Literature.** [44], [S32]–[S34] could not be opened (C-009, C-006, C-007); only the paper's values are used. [45] (BaTiO3, photocarrier-induced decoupling; opened, C-014) is a different mechanism and does not bear on this.

**Alternatives.** (1) Internal-field mismatch (above). (2) A linear-optical origin of the SH change (E-02). (3) Quasi-static versus dynamic piezoelectric response at 1.7 THz. None is excluded by a measurement.

**Standard practice.** A coefficient built from two experiments must refer both to the same physical field, in the same crystal (P-22, P-15), with uncertainties (P-3).

**Strongest reading.** Under the paper's assumptions and its two free-space amplitudes, a ratio of 2.0 × 10⁻³ m⁴/C² results; it carries no information on departure from static coupling, because the internal-field correction alone (≈ 7×) brings it to within 15–35% of the paper's static value (depending on the field read for the SH point), a difference smaller than the 2.7× spread of the paper's own static d33 values.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-05, E-02, E-03
- **Basis:** paper: p. 12; Fig. 1b; Supp. Note 5 (58.6°); Supp. Note 9 (ε33 = 30 and the x-cut geometry with E parallel to c); Supp. Note 10; Fig. 4h; Fig. 2b
- **Would settle it:** both responses measured on one crystal and geometry, with the internal field from the interface equations, SH with the linear transmission divided out.
- **Summary:** About a factor 7 of the eightfold "departure" is the internal-field difference between the z-cut and x-cut geometries; the remainder is within the comparator's spread and the SH input is confounded.

### E-05: SHG magnitude consistent with the linear dielectric response

**Check.** ΔP/P_S = ε0 (ε33 − 1) E/P_S = 8.854 × 10⁻¹² × 29 × 3 × 10⁷ / 0.71 = 1.08% (recomputed, agrees with 1.1%); the observed 1.5% is 36% higher, called "comparable". The calculation uses the free-space field and static ε33, not the field in the x-cut crystal (t ≈ 0.31), which would lower the estimate to ≈ 0.34% and make the observed value 4.4 times larger. The statement also sits uneasily with E-04: if the polarization response is that of a normal dielectric, then the claimed departure of Q33 comes entirely from the strain input, B-05.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Note 9; p. 12
- **Would settle it:** the same estimate with the internal field.
- **Summary:** Right to 36% with the free-space field; the agreement depends on that choice.

### E-06: Static Q33 of 1.65 × 10⁻² m⁴/C²

**Check.** Q33 = d33 / [2 P_S ε0 (ε33 − 1)] = 6 × 10⁻¹² / (2 × 0.71 × 8.854 × 10⁻¹² × 29) = 1.65 × 10⁻² (recomputed, agrees). It uses d33 = 6 pm/V; the paper's other cited static value is 16 pm/V, which would give 4.4 × 10⁻². The factor of 2.7 between the two values is not carried into the "eight times". Whether the static d33 is that of a free or a clamped crystal, relevant at THz frequencies, is not discussed. The values in [37], [38] could not be checked.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Note 10; p. 4
- **Would settle it:** the static comparator with its source, boundary condition and uncertainty.
- **Summary:** The arithmetic is right; the comparator is uncertain by 2.7× on the paper's own two values.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04 (F-01)
- Registry changes made in this phase: none
