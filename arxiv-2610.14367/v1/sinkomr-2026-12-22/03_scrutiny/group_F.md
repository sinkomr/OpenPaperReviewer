# Group F: Resistivity scaling

### F-01: Resistivity versus temperature at 45°

**Claim (verbatim).** "Temperature dependent longitudinal resistivity" (Fig. 4a,c and caption, p. 18)

**Internal evidence.** Digitised markers: Fig. 4a / Suppl. Fig. 3c = 0.501 ± 0.001; Fig. 4c / Suppl. Fig. 3a = 0.498 ± 0.001 over 10 to 100 K. Suppl. Note 4 defines ρ_l(45°) = (ρxx + ρzz)/2, so a ratio of one half at every temperature means ρzz = 0 to within the reading error. So ρ_l appears to equal ρxx/2 by calculation, and in 4a,c the LH and RH labels are crossed relative to Suppl. Fig. 3. Fig. 4b (LH) is plotted against the 4c values (half the LH ρxx) and 4d against 4a.

**Literature.** Not applicable.

**Alternatives.** A label swap in Fig. 4 or in Suppl. Fig. 3 explains the crossing but not the exact factor of one half.

**Standard practice.** Plot the measured ρ_l for each device (P-12).

**Strongest reading.** ρ_l rises on cooling. The plotted values are not shown to be an independent measurement at 45°.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a,c, Suppl. Fig. 3a,c, Suppl. Note 4
- **Would settle it:** Raw ρ_l(T) at 45° for each device, and ρzz(T).
- **Summary:** Fig. 4a (LH) is exactly half of the RH rho_xx of Suppl. Fig. 3, and 4c (RH) half of the LH one, at all ten temperatures.

### F-02: Quadratic scaling fit

**Check.** My refit of the digitised points reproduces the drawn curves. Ten points over a factor of five in ρ_l fit a quadratic; the abscissa itself is questioned in F-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b,d
- **Summary:** A quadratic in rho_l follows the ten points of each panel.

### F-03: Tabulated scaling coefficients

**Claim (verbatim).** "Fitted coefficients in equation (5) for scaling cross-axial nonlinear Hall effect with longitudinal resistivity for each chirality." (Table 2; Suppl. Table 2)

**Internal evidence.** Quadratic fits to the drawn curves: LH β = -4.0×10⁶, γ = 8.1×10¹⁰, δ = 2.3×10¹⁵ (SI); table -0.36×10³, 0.83×10⁷, 2.27×10¹¹. RH 4.0×10⁶, -1.5×10¹¹, -1.9×10¹⁵; table 0.38×10³, -1.49×10⁷, -1.87×10¹¹. Check: δρ² at ρ = 2.5×10⁻⁴ with the printed δ is 1.4×10⁴ V/A², the plot shows 1.6×10⁸. In Suppl. Table 2, γ is low by 10⁴ and the RH β by about 10.

**Literature.** Not applicable.

**Alternatives.** A units-label error; the leading digits and signs agree with the curves.

**Standard practice.** Correct units and give uncertainties.

**Strongest reading.** The leading digits and signs of the table match the drawn curves.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2, Fig. 4b,d, Suppl. Table 2, Suppl. Fig. 3
- **Would settle it:** Corrected tables.
- **Summary:** The printed powers of ten do not reproduce the plotted curves: out-of-plane beta, gamma and delta are low by about 10⁴.

### F-04: Sign reversal of coefficients

**Claim (verbatim).** "The sign-reversal of the full coefficient set upon switching crystal chirality is consistent with the result" (Results p. 11)

**Internal evidence.** Refit of digitised points (10⁸ V/A², ρ in 10⁻⁴ Ω·m): LH β = -0.06 ± 0.11, γ = 0.11 ± 0.18, δ = 0.22 ± 0.06; RH 0.02 ± 0.07, -0.15 ± 0.11, -0.19 ± 0.04.

**Literature.** Suárez-Rodríguez et al. see opposite signs of all terms for opposite handedness, with uncertainties [C-003].

**Alternatives.** Signs of β and γ set by scatter.

**Standard practice.** Quote uncertainties.

**Strongest reading.** The quadratic coefficient changes sign between the two devices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2, Fig. 4b,d
- **Would settle it:** Coefficients with uncertainties.
- **Summary:** delta reverses clearly; beta and gamma are consistent with zero in a refit of the points.

### F-05: Sign argument against side jump

**Claim (verbatim).** "However, this is clearly inconsistent with the experimental results shown in Table 2 that γ and δ have the same sign for each chirality." (Results p. 11)

**Internal evidence.** Eq. (6): γ = (C0sj - C1sj + C01 - 2C11)ρ_l0. C0sj and C01 do not appear in δ, so γ can take either sign however large C1sj is. Intrinsic dominance alone predicts γ = 0 and β = 0, since Cin is absent from both; a nonzero γ is itself an extrinsic term. In the refit γ is 0.6 to 1.3 standard errors from zero.

**Literature.** Parameterisation from Du et al. [C-008].

**Alternatives.** Side jump plus a static-disorder term C0sj larger than C1sj reproduces same-sign γ and δ.

**Standard practice.** Determine each C from independent variation of static and dynamic disorder.

**Strongest reading.** The data do not fit a model with only dynamic side jump, if γ is real.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (6), Fig. 4b,d; C-008
- **Would settle it:** Scaling with several disorder levels and uncertainties.
- **Summary:** gamma contains independent terms, so a shared sign with delta excludes neither side jump nor skew scattering; gamma is also not significantly nonzero.

### F-06: Dominance of the intrinsic term

**Claim (verbatim).** "the intrinsic BCD contribution for the cross-axial nonlinear transverse transport of Te is dominant" (Results p. 11; Conclusion)

**Internal evidence.** Cin enters only δ, added to C1sj and C11; one quadratic coefficient cannot fix three unknowns. The in-plane data, where the authors set Cin = 0, are fitted by a dominant ρ² term (Suppl. Fig. 3), so a ρ² dependence is produced in these devices without any intrinsic part. The abscissa itself is doubtful (F-01).

**Literature.** Du et al. give the same combination for the leading coefficient [C-008].

**Alternatives.** Side jump, skew scattering and any ρ²-type geometric factor.

**Standard practice.** Separate intrinsic and extrinsic parts, for example with disorder varied independently of temperature.

**Strongest reading.** The cross-axial signal grows roughly as ρ_l², which is compatible with, and does not select, an intrinsic origin.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. (5)-(6), Fig. 4, Suppl. Fig. 3, Suppl. Note 4; C-008
- **Would settle it:** Independent control of disorder, or a quantitative match to theory at the measured Fermi level.
- **Summary:** delta = Cin + C1sj + C11 cannot be split by these data, and the in-plane signal, with no intrinsic term, scales the same way.

### F-07: In-plane side-jump attribution

**Claim (verbatim).** "γ and δ have opposite sign for the in-plane configuration, where the NHE is entirely independent of the BCD and is rather governed by the side-jump mechanism" (Discussion p. 11; Suppl. Table 2)

**Internal evidence.** With the printed values γρ/δρ² at ρ = 3×10⁻⁴ is about 10⁻⁵; with γ corrected by 10⁴ (F-03) it is about 0.06. A refit of the points gives γ = -0.01 ± 0.07 (LH) and 0.01 ± 0.12 (RH) in 10⁹ V/A² per 10⁻⁴ Ω·m, both consistent with zero.

**Literature.** Suárez-Rodríguez et al. concluded for side jump because γ and β dominate and are of opposite sign, with uncertainties [C-003]. The present in-plane data are dominated by δ.

**Alternatives.** The attribution is carried over from ref. 41, measured on other devices.

**Standard practice.** Uncertainties on γ and its significance.

**Strongest reading.** The in-plane signal has no intrinsic BCD term (F-08); which extrinsic term dominates is not shown here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Suppl. Fig. 3, Suppl. Table 2; C-003
- **Would settle it:** In-plane scaling data with resolved γ.
- **Summary:** The in-plane linear term is negligible and not resolvable from the points, so these data do not show side-jump dominance.

### F-08: No intrinsic term in-plane

**Check.** Consistent with A-02 and with the same statement in [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Suppl. Note 1; C-003
- **Summary:** Follows from the diagonal BCD tensor.

## Group F summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-06
- Registry changes made in this phase: none
