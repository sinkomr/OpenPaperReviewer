# Group E: Two-gap analysis and mechanism

### E-01: Two gaps needed in field

**Claim (verbatim).** "such spectra cannot be described well by a single superconducting gap, but a two gap fit with a 10% contribution of a large gap (∆s ) and a major (∼ 90%) contribution of a small gap (⟨∆b ⟩⊥ ) provide an excellent fit." (p. 11, Fig. 4(b))

**Internal evidence.** The single-gap curve shown carries unit weight and misses the data.

**Calculation (this review).** With Γs read as 0.088 meV (E-02) the two-term sum gives peak 1.048 and zero bias 1.004 (data: 1.046, 1.003). So does a one-gap model with no second gap: 0.11 × (zero-field parameters of Fig. 1(a)) + 0.89 × 1 gives peak 1.047 and zero bias 1.0025. That unadjusted model falls up to 0.005 below the two-term curve between 0.6 and 1 mV (peak excess 0.047). Refitting the one gap to the two-term curve (Δ = 0.50 meV, Z = 0.59, Γ = 0.11 meV, area fraction 0.13, rest flat) reproduces it to within 0.0008 at all biases. The same form matches the Fig. 3(e) curve to 0.002 and the Fig. 2(b) inset curve to 0.0015, the latter with Γ = 0.20 meV. These compare model curves, not raw data.

**Strongest reading.** Most of the zero-field Andreev signal is gone and a remainder with nearly the zero-field shape survives; a second gap is not required by the features compared.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(b), Fig. 1(a)
- **Would settle it:** Fit 'one gap × area fraction + constant' to the raw spectra and compare residuals with the two-gap fit.
- **Summary:** A partial-area single gap plus a flat channel reproduces the two-gap curve, so a second gap is not required.

### E-02: Printed two-gap parameters

**Claim (verbatim).** "(b) Spectrum at H = 0.4 kG fitted with a two-gap BTK model (green)" (Fig. 4(b) legend)

**Calculation (this review).** The legend gives Δs = 0.5, Γs = 0.88, Δb = 0.13, Γb = 0.9 meV, Z = 0.58, ws = 0.11. These give a peak of 1.005 near 0.8 mV, not the plotted 1.046 near 0.47 mV. Γs = 0.088 meV reproduces the curve, so the legend very probably has a typing error.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(b)
- **Would settle it:** Correct the legend and tabulate all fit parameters.
- **Summary:** The printed parameters do not produce the plotted fit.

### E-03: Gap values versus temperature in field

**Claim (verbatim).** "The extracted values of the two gaps as a function of temperature are plotted in Figure 4(c)." (p. 11, Fig. 4(c))

**Internal evidence.** At 0.4 kG the 'bulk' gap is 0.2 meV in Fig. 3(e), 0.13 meV in Fig. 4(b) and about 0.11 meV in Fig. 4(d), with Γb = 0.7 to 0.9 meV, four to eight times the gap. The 'bulk' term then changes the curve very little (E-06), so its gap is weakly determined; the error bars of ±0.02 meV have no stated method. The Fig. 3(e) and 4(b) spectra differ in peak height (1.061 and 1.046), so they may be separate runs; that does not fix Δb, which a one-gap model can do without (E-01). Fig. 4(b) and 4(c) agree with each other (Δs = 0.5 meV).

**Strongest reading.** Δs(T) at 0.4 kG is determined; Δb(T) is not shown to be.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(e), 4(b), 4(c), 4(d)
- **Would settle it:** Confidence intervals from a scan of χ² over (Δb, Γb), with a stated fitting range and noise.
- **Summary:** The small gap is hidden under broadening several times its size.

### E-04: Broadening rises with the weight transfer

**Check.** The inset shows Γb rising from about 0.4 to 2 meV between 0.3 and 0.6 kG. This is a statement about fit parameters only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(e) inset
- **Summary:** Shown in the inset.

### E-05: Large Γ reflects a nodal gap distribution

**Claim (verbatim).** "the multigap fit also generates a significantly higher Γ that is known to be large when the measured gap ⟨∆⟩⊥ is an average of a large distribution of gap amplitude" (p. 11)

**Literature.** [34] shows that gap anisotropy raises the fitted Γ/Δ [C-010].

**Check.** In its simulations the width comes from a spread of gaps. Here Γb reaches 2 meV, about four times the largest gap in the paper, which no distribution of gaps bounded by 0.48 meV can produce. A large Γ is not evidence of nodes by itself.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-010; paper: Fig. 4(e) inset
- **Would settle it:** Fit the angle-averaged nodal model with a lifetime Γ fixed at its zero-field value.
- **Summary:** Anisotropy can raise Γ, but not to 2 meV with these gaps.

### E-06: Residual signal comes from the nodal bulk gap

**Claim (verbatim).** "Beyond this field, the AEC primarily originates from the projection of the bulk nodal gap[34] ⟨∆b ⟩⊥ , along with a small contribution of ∆s ." (pp. 10-11; Abstract; Fig. 3 caption)

**Calculation (this review), using the paper's own fit parameters** (share of the conductance in excess of 1 that comes from the Δs term, at the peak / integrated over ±4 mV):

| Fit | surface-term share |
|---|---|
| Fig. 3(e), 0.4 kG (captioned bulk-dominated) | 90% / 76% |
| Fig. 2(b) inset, H = 0 after sweep | 65% / 52% |
| Fig. 4(b), 0.4 kG, Γs = 0.088 | 97% / 89% |
| above 0.6 kG (ws 0.129, Γb = 2) | about 100% / 98% |

Estimates with Δs, Δb and ws read from Fig. 4(d,e) and Γb = 2 meV at fields up to 5 kG give the surface term about 99% of the peak excess (about 90% or more integrated).

The 'bulk' weight 1 - ws is near 0.9, but its term is nearly flat because Γb ≫ Δb. The visible signal is mostly the surface term.

**Literature.** Bulk Hc2(0) is 1.4 to 2.4 kG [C-002, C-004, C-006], on samples with Tc 4.3 to 4.6 K. The signal attributed to the bulk state here persists to 4.5 kG in a contact with Tc 2.7 K. A local Hc2 above the bulk value is possible, but then the channel is not the bulk condensate those works describe.

**Alternatives.** Part of the contact stays superconducting with the zero-field gap while the rest is normal (E-01). Nothing excludes it.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3(e), Fig. 4(b), Fig. 4(e) and inset; C-002; C-004; C-006
- **Would settle it:** The decomposition of each fitted spectrum into its two terms, and a comparison with a gap-fraction-only model.
- **Summary:** By the paper's own parameters the residual peaks come mainly from the surface-gap term.

### E-07: Nodeless surface and nodal bulk condensates coexist

**Claim (verbatim).** "To conclude, our point-contact spectroscopy paints a sharp, self-consistent picture of a nodeless surface condensate coexisting with a nodal bulk condensate in PdTe." (Conclusion, p. 12; title)

**Internal evidence.** Every fit shown uses an isotropic gap per channel. The angle-averaged nodal form of Eqs. (8) and (11) is never evaluated, no directional dependence is measured, and the nodes in Fig. 3 are a drawing. The second gap enters with Γb ≥ 1.7 Δb.

**Alternatives.** A nodeless multigap bulk [C-004, C-006], or one gap with a partial contact area (E-01).

**Strongest reading.** One isotropic gap is seen at zero field. Nodes are assumed from other work, not observed.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 7-9, Figs. 3-4; C-004; C-006
- **Would settle it:** Directional PCAR on oriented faces with an explicit nodal fit, compared with nodeless alternatives.
- **Summary:** No measurement or fit here tests for nodes.

### E-08: Δs and ws steady below Hen

**Check.** Δs stays near 0.48 meV from -0.5 to +0.5 kG. ws stays near 0.91 inside the high window of each branch and then drops to 0.13. The two insets use opposite colours for the sweep directions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(d,e)
- **Summary:** Visible in the insets.

### E-09: Both gaps decrease gradually above Hen

**Claim (verbatim).** "Above that, while ∆s and ⟨∆b ⟩⊥ decrease gradually, ws shows a drammatically sharp fall." (p. 12, Fig. 4(d))

**Check.** Δs does decrease gradually above about 0.5 kG, and the sharp fall of ws is as stated. ⟨Δb⟩ behaves differently: its large change is a step, in the inset from 0.28 meV at +0.1 kG to 0.08 meV at +0.3 kG, below Hen. Above Hen it is near 0.1 meV, falling to about 0.04 meV at 4-5 kG on the positive side and staying flat on the negative side.

**Strongest reading.** Δs decreases gradually above Hen; ⟨Δb⟩ is flat or falls only slightly there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d)
- **Would settle it:** Reword, and explain the step in Δb below Hen.
- **Summary:** True for Δs; Δb steps down below Hen and changes little above it.

### E-10: First vortex removes the surface channel

**Claim (verbatim).** "This explains an early OZFS→LFSS transition when the halo of the first vortex thread pierces the contact region at H = Hen ." (p. 10, Eqs. (13), (14))

**Calculation (this review).** ws falls from 0.91 to 0.13, so f1 = 1 - 0.13/0.91 = 0.86 and aeff = 0.93 a = 44 nm. Bulk ξ ≈ 47 nm [C-002]; the contact's own Hc2 = 4.5 kG gives ξ = (Φ0/2πHc2)^½ = 27 nm. A core of radius ξ would cover about 0.33 of a 47 nm contact with ξ = 27 nm but all of it with the bulk ξ, so sizes alone do not rule the picture out. The flux through the contact at 0.35 kG is 0.035 T × π(47 nm)² = 2.4×10⁻¹⁶ Wb, about 0.12 Φ0. The paper's 'halo' of effective radius aeff is therefore possible, but it is not estimated.

**Alternatives.** Field-driven switching of a weakly superconducting part of the contact; not excluded.

The observed step (Fig. 2) stands without this geometry; Eqs. (13)-(14) need to be presented as a possibility. The mechanism's link to nodes is judged in E-11.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (14), Fig. 3(d,e); C-002
- **Would settle it:** Several contact sizes: f1 should scale as (aeff/a)².
- **Summary:** The needed suppressed area is plausible in size but not estimated or tested.

### E-11: Nodal gap eases vortex entry

**Claim (verbatim).** "Our findings suggest that the nodal bulk gap facilitates early vortex entry, which in turn disrupts the fragile surface superconductivity." (Abstract)

**Internal evidence.** There is no nodeless comparison, no barrier estimate and no measurement of bulk flux entry.

**Literature.** The barrier argument is not in [33] (D-06). Hen = 0.35 kG is about twice the bulk Hc1 of 0.165 kG reported for similarly prepared material [C-002], so 'early' has no stated reference point.

**Alternatives.** Ordinary flux entry at a contact in any type-II superconductor would give the same step.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 10; C-002; C-009
- **Would settle it:** Hen compared with a calculated entry field for nodal and nodeless cases, or against a nodeless reference.
- **Summary:** Nothing links the entry field to the nodes.

### E-12: Surface gap is proximity induced

**Claim (verbatim).** "This also indicates that the surface s-wave gap likely originates from proximity-induced coupling[22] between the surface fermions and the bulk condensate." (p. 11)

**Check.** The premise, a shared Tc between zero field and 0.4 kG, concerns field dependence, not two condensates (C-11). Two gaps closing together at one field would be expected of any coupled bands. [22] makes the proximity argument for YRuB2, where two gaps were resolved [C-014].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c); C-014
- **Would settle it:** Gap-resolved Δ(T) at zero field for both components.
- **Summary:** The stated premise does not lead to the conclusion.

### E-13: Smaller coherence length makes the surface gap fragile

**Claim (verbatim).** "the surface condensate is quasi-2D and has a smaller effective coherence length, meaning orbital depairing from vortices and screening currents is much stronger than in the 3D bulk." (p. 11)

**Check.** Orbital depairing is set by the coherence length through Hc2 = Φ0/(2πξ²) [C-004]. A smaller ξ gives a higher orbital critical field, so weaker, not stronger, orbital depairing. A quasi-2D geometry in a perpendicular field does not reverse this.

This is the second of two reasons offered ("can be also due to"). The first, a smaller condensation energy of an induced state (p. 11), and the observed fragility do not depend on it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; paper: p. 11
- **Would settle it:** A different mechanism, with an estimate.
- **Summary:** A shorter coherence length resists orbital depairing better.

### E-14: Hysteresis from trapped vortices

**Claim (verbatim).** "They remain trapped near H = 0, so ws remains low and the spectrum remains LFSS-like. Reversing the field either detrap the vortex by overcoming the pinning potential or pulls antivortices that annihilate the trapped vortices." (p. 12)

**Check.** This is the usual account of trapped flux and it matches the sign of the shifted windows; v1 reports that warming above Tc was used to clear trapped vortices for intermediate contacts [C-011]. It is offered as a mechanism, not a measurement of vortices.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e); C-011
- **Summary:** A standard explanation consistent with the data.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 5 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-06, E-07, E-11
- Registry changes made in this phase: none
