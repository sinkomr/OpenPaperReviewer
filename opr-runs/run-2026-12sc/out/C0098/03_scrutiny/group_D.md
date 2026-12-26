# Group D

### D-01: Anisotropic-drag force balance

**Check.** Re-derived: with F = jΦ0 perpendicular to j and vi = Fi/ηi along the principal axes, the component along j is (s jΦ0/2)(1/ηa − 1/ηb) sin 2θ, as printed (sign convention aside). Magnus force neglected. It vanishes for ηa = ηb and changes sign under θ → θ + 90°.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The algebra of the stated model is correct.

### D-02: Nematic fluxon–skyrmion interaction as origin

**Claim (verbatim).** "suggesting an on-track vortex flow driven by a nematic fluxon–skyrmion interaction analyzed via the extended vortex-viscosity tensor" (abstract)

**Internal evidence.** Support: co-aligned elliptical bubbles in bare LSMO (B-03), opposite signs in one pair of bars (C-07), K ≈ 1 (C-09). Against or missing: the main text gives no ηa, ηb values or ρxx for the two bars (fits are said to be in Section 10, not supplied). Digitized from Fig. 2d, |ρxy(H)| and |dρxx/dH| peak within about 0.01 T of each other; r = 0.98–0.99 at negative field and 0.93–0.96 at positive field for Gaussian smoothing of 0–15 mT. At positive field the derivative is broader on the high-field side (figures/fig2d_derivative.png). Two single-peaked curves correlate easily, so this shows compatibility, not cause. The scale factor differs between polarities (about 1.9), which neither the simplest inhomogeneity relation nor the drag equation produces; the simplest relation also gives no sweep-direction reversal (D-04). ρxy/ρxx is not constant (C-10). The p. 9 sweep-direction sign reversal has no counterpart in the equation.

**Literature.** Inhomogeneity produces even-in-field transverse voltage ∝ ∂Vxx/∂H [C-001]; electronic inhomogeneity does so in Nb too, there with line shapes and signs that do not follow the derivative relation [C-002].

**Alternatives.** Inhomogeneity (not excluded, D-03) predicts the derivative line shape directly; the drag model predicts it only if ηa/ηb happens to vary that way. With ρxy/ρxx ≤ 0.06 the needed anisotropy is modest and untested.

**Standard practice.** P-8, P-10, P-22, P-23. A tier-3 mechanism needs a discriminating test.

**Strongest reading.** An anisotropic vortex drag from nematic skyrmions is a hypothesis compatible with some observations.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, 3b; p. 9; C-001
- **Would settle it:** Several devices at many angles θ with ρxx(θ) and ρxy(θ) fitting one anisotropic tensor, lead exchange on one cross, and comparison with ∂ρxx/∂H. A sin 2θ fit that holds, with a signal not tracking the derivative, would support it.
- **Summary:** The data do not separate the proposed mechanism from inhomogeneity, whose derivative line shape Fig. 2d resembles.

### D-03: Trivial origins definitively ruled out

**Claim (verbatim).** "trivial origins for a field-even transverse voltage—such as contact misalignment, Tc inhomogeneity, or a parallel conduction channel through the metallic LSMO—can be definitively ruled out" (p. 9)

**Internal evidence.** The arguments are that artefacts would appear equally in identically fabricated Nb and Nb/non-SkX samples, cannot reverse sign on 90° rotation, and cannot respond to skyrmion density. Misalignment is indeed disfavoured: Fig. 2d has no even offset in the normal state (ρxy ≈ ±5 nΩ·cm, odd). The LSMO shunt is unlikely to act only inside the transition. Tc inhomogeneity is not excluded: the Nb/SkX transition is broader than bare Nb (B-01), and |ρxy| resembles |dρxx/dH| (D-02 numbers). In the four-resistor relation Vxy = (ΔH/4) ∂Vxx/∂H, ρxy = (ΔH/4)(L/w) ∂ρxx/∂H. With ρxy/|dρxx/dH| ≈ 1.0 and 0.5 mT, ΔH ≈ 4 and 2 mT for a square segment (L/w = 1; smaller for longer ones; bar dimensions are not given): a few percent of the 0.13 T width.

**Literature.** Identically prepared samples can give different even signals, and the sign follows the inhomogeneity [C-001].

**Alternatives.** Inhomogeneity specific to Nb on LSMO, or to each bar, survives all three arguments: controls are different films, two bars can differ in sign, and skyrmion stray fields can themselves modulate the local critical field (Fig. 4b).

**Standard practice.** P-7, P-8, P-22: the derivative test is not reported.

**Strongest reading.** Contact misalignment is not the main source.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d, p. 18; p. 9; C-001; C-002
- **Would settle it:** Plot ρxy against dρxx/dH and dρxx/dT for every bar; probe both edges for a shifted transition.
- **Summary:** Tc inhomogeneity is not excluded and the data are compatible with it.

### D-04: Bean critical state explains sweep-direction reversal

**Claim (verbatim).** "the reversal of polarity in the transverse response between the field-down and field-up sweeps (Fig. S10) is consistent with Bean critical-state hysteresis" (p. 9)

**Internal evidence.** Fig. S10 is not supplied. The equation on p. 9 depends on the sign of B, θ and ηa, ηb only, with no sweep history. The main text gives a qualitative argument and refers to Supplementary Note 10.4, not supplied. How a reversed flux gradient would reverse the voltage of an applied transport current is not evident from the main-text equation.

**Literature.** Not applicable.

**Alternatives.** Trapped flux, field-lag between readings, or remanent LSMO domain states could reverse or change the signal; none is examined.

**Standard practice.** P-8.

**Strongest reading.** Some history dependence is reported.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9 and equation
- **Would settle it:** Fig. S10 data at several sweep rates, and a quantitative critical-state calculation of Vxy.
- **Summary:** The main-text model has no sweep dependence; the data and the critical-state explanation are in the missing supplement.

### D-05: A 2 nm MgO barrier barely changes the stray field

**Check.** Stray field from texture of period λ decays as exp(−2πd/λ). For d = 2 nm and λ of 200–500 nm the factor is 0.94–0.98.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Order-of-magnitude magnetostatics.

### D-06: MgO barrier control identifies exchange coupling

**Claim (verbatim).** "…inserting a 2-nm insulating MgO barrier… thereby entirely eliminating the even transverse response (Fig. S11). This critical observation confirms that the nematic fluxon-skyrmion interaction is driven intrinsically by interlayer exchange coupling." (p. 10)

**Internal evidence.** Fig. S11 is not supplied. An MgO layer also changes the growth surface of Nb and may change its transition uniformity, which would remove an inhomogeneity signal too. Nb deposited directly on an oxide can form an interfacial oxide; no interface characterization is in the main text.

**Literature.** Skyrmion stray fields alone nucleate vortices in Nb in another system [C-007].

**Alternatives.** Changed Nb microstructure or transition width.

**Standard practice.** P-7, P-10: transition width with and without MgO needed.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 10
- **Would settle it:** Fig. S11 with transition widths, on several devices.
- **Summary:** The decisive control is only in the missing supplement and changes more than exchange.

## Group D summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
