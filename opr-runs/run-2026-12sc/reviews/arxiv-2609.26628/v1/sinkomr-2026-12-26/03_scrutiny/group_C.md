# Group C: transport and upper critical field

### C-01: Onset at 5.5 GPa

**Claim (verbatim).** "Remarkably, a low-temperature sharp drop in resistance is observed starting at 5.5 GPa and becoming clearer above 9.8 GPa, signaling the onset of SC." (Results, p. 15; Fig. 6a,b)

**Internal evidence.** Fig. 6a: at 5.5 GPa R falls from about 2.39 to 2.34 mΩ below 3 K. No field dependence is shown and magnetization at 7.8 GPa is null (Fig. 7). p. 4 says the cubic Im-3 phase remains non-superconducting.

**Literature.** Shan et al. see the drop from 12 GPa [C-001].

**Alternatives.** Contact or electrode effect; a minor superconducting fraction from stress-induced R-3c; an impurity.

**Standard practice.** Field suppression of a partial drop before it is called superconducting (P-20).

**Strongest reading.** Superconductivity is seen from 9.8 GPa; 5.5 GPa shows an unexplained small drop.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6a; p. 4
- **Would settle it:** R(T) in field at 5.5 and 8 GPa.
- **Summary:** The 9.8 GPa data show a transition to zero; the 5.5 GPa feature is a 2% drop with no further test, in a phase the paper calls non-superconducting.

### C-02: Maximum onset Tc

**Claim (verbatim).** "The maximum Tc (onset) reaches 17.5 K at 28 GPa." (Results, p. 15; Abstract)

**Internal evidence.** Read from Fig. 6b: onset 17.3 ± 0.3 K; 50% point 13.7 K; zero near 11.5 K. No uncertainty is quoted, and the pressure was set at 300 K (Fig. s9 shows drift of +3 GPa on cooling from 8 GPa), a limitation the paper states.

**Literature.** Shan et al. report a 17.8 K onset at 35 GPa on single crystals [C-001].

**Alternatives.** Not a filament-level value: the same curve reaches zero and the 50% point is well defined.

**Standard practice.** Criterion stated (P-20).

**Strongest reading.** As claimed, with the pressure uncertain by a few GPa.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6b; C-001
- **Summary:** Fig. 6b shows onset near 17.3-17.5 K at 28 GPa, zero resistance and field suppression.

### C-03: Maximum midpoint Tc

**Check.** Read from Fig. 6b: 14.5 ± 0.2 K, consistent with the quoted 14 K to rounding (Fig. 1a plots the same point).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Summary:** The 22 GPa midpoint in Fig. 6b is about 14.5 K.

### C-04: Broadening at high pressure

**Check.** Fig. 6c shows transitions several kelvin wide from 43 GPa and finite resistance at 1.8 K at 70 and 78.8 GPa. The sentence does not choose between the causes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6c
- **Summary:** Fig. 6c shows the broadening and residual resistance; the reading is offered with both causes.

### C-05: Field suppression

**Check.** Fig. 6g and s7 show the shift at 16, 22 and 28 GPa. The label '14 kOe' in Fig. 6g should read 14 T (140 kOe), as Fig. 6f and Fig. s7 show.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 6g, s7
- **Summary:** Transitions shift down smoothly with field at three pressures.

### C-06: Width under field

**Check.** Visible in Fig. 6g and Fig. s7d-f; widths are not tabulated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 6g, s7
- **Summary:** The curves stay nearly parallel up to the highest fields.

### C-07: Two-band description of Hc2

**Claim (verbatim).** "This indicates that the breakdown of the single-band description is intrinsic. Thus, we performed the two bands WHH fitting." (Results, p. 17)

**Internal evidence.** The data exceed the single-band WHH curve strongly and the GL form slightly at low T. The two-band form has three free parameters per pressure.

**Literature.** Gurevich gives the two-band dirty-limit equation used [C-006]; Shan et al. reach the same reading at 27.6 GPa [C-001].

**Alternatives.** Distribution of Tc and Hc2 from pressure gradients in a powder (the paper argues against a broad one from the width under field, p. 16); strong-coupling enhancement of Hc2 (the calculated λ is near 1); anisotropy averaging. The last two are not tested.

**Standard practice.** State fit uncertainties and compare alternative causes (P-22).

**Strongest reading.** Hc2(T) is not described by the single-band WHH form; a two-band form is one consistent description.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6d-f; C-006
- **Would settle it:** Single crystals with field along defined axes, or an independent multiband probe.
- **Summary:** A two-band form fits better, but a slight upward curvature in a powder under pressure does not by itself show intrinsic multiband behaviour.

### C-08: Printed Hc2 equations

**Claim (verbatim).** "The single band WHH model follows the equation:" (Results, p. 16-17, Eqs. 2-3)

**Internal evidence.** At T = Tc, Eq. 2 gives (2πkTc/D e)[1 - 2ψ⁻¹(-ψ(1/2))], which is not zero because ψ⁻¹(-ψ(1/2)) is not 1/2. Eq. 3 lacks -ψ(1/2) in each bracket and divides λ− by nothing in the coefficients (1 ± λ−). The stated limit a0 ≈ λ11λ22/(λ12λ21) - 1 at λ− = 0 does not follow from the printed a0, which gives (λ11λ22 - λ12λ21)/√(λ12λ21).

**Literature.** Gurevich Eq. 31 uses U(x) = ψ(x+1/2) - ψ(1/2), a1,2 = 1 ± λ−/λ0 and a0 = w/λ0, with a0 entering as 2a0, so the factor 2 in the paper's a0 is right [C-006].

**Alternatives.** The fits may have used correct code; the plotted curves reach zero at Tc, which suggests so.

**Standard practice.** Equations used for fits are written as evaluated (P-22).

**Strongest reading.** The fitting curves are plausible; the printed equations cannot reproduce them.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 2-3; C-006
- **Would settle it:** Correct the equations and share the fitting code.
- **Summary:** Eq. 2 as printed does not give Hc2 = 0 at Tc, and Eq. 3 omits terms of the published two-band equation.

### C-09: Pressure dependence of band diffusivities

**Claim (verbatim).** "both band diffusivities decrease monotonically with pressure from 16 to 28 GPa, with 𝐷1 reduced from 4.8 to 3.8 μK/kOe and 𝐷2 from 20 to 14 μK/kOe." (Results, p. 17; Fig. 6h)

**Internal evidence.** Read from Fig. 6h: D1 = 4.81, 4.37, 3.66 (±0.03); D2 = 20.3, 18.6, 14.3; ratios 4.2, 4.3, 3.9. μK/kOe is not length² per time.

**Literature.** Not needed.

**Alternatives.** Values depend on the two-band model (C-07).

**Standard practice.** Units and uncertainties (P-4).

**Strongest reading.** Fitted diffusivities fall by roughly a quarter to a third from 16 to 28 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6h
- **Would settle it:** Corrected units and values in a table.
- **Summary:** The downward trend is plotted, but D1 at 28 GPa reads about 3.65, not 3.8, and the unit is not a unit of diffusivity.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
