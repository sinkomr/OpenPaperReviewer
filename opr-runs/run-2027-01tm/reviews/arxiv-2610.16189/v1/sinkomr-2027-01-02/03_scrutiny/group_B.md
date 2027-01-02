# Phase 3: Group B, Transport

### B-01: Mn3Sn resistivity and SRT

**Claim (verbatim).** "Pristine Mn3 Sn shows metallic behaviour with a spin-reorientation transition at 278 K" (Abstract)

**Internal evidence.** Fig. 2e: ρ rises from 21 to about 234 µΩ cm; RRR 234/21 = 11 as labelled; inset hysteresis between about 273 and 280 K. Fig. 3a shows the in-plane susceptibility collapsing near 278 K.

**Literature.** Sung et al. report the same transition at 275 K in Sn-flux crystals [C-003].

**Alternatives.** Thermal lag could mimic hysteresis, but the susceptibility independently marks the transition.

**Standard practice.** Two probes agree (P-9). Sweep rate for the resistivity is not stated. (P-9)

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e, Fig. 3a; C-003
- **Summary:** Metallic ρ(T), a hysteretic resistivity anomaly and a susceptibility drop near 278 K are shown.

### B-02: 278 K as evidence of stoichiometry

**Check.** The EDS value Mn3.03Sn0.97 is slightly Mn-rich. Sung et al. [C-003] found T1 = 275 K in crystals of composition Mn2.97Sn1.03, and note that the transition was absent in Czochralski crystals of composition Mn3.02Sn0.98 reported by others, so T_S is a sensitive but not unique marker. It is consistent with, not proof of, stoichiometry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-003
- **Would settle it:** Quantitative composition (WDS) with uncertainty.
- **Summary:** T_S depends on growth as well as composition, so it supports but does not fix stoichiometry.

### B-03: Fit of low-temperature resistivity

**Check.** No fit curve, temperature range, A or B is given (P-7). Electron-phonon scattering gives a T-linear resistivity well above a fraction of the Debye temperature, and a steeper power (Bloch-Grüneisen) well below it, so the assignment needs support.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** Show the fit with its range and coefficients.
- **Summary:** No fit, range or coefficients are shown, and a linear phonon term is not expected at low temperature.

### B-04: Residual resistivity jump

**Claim (verbatim).** "Upon Co doping, the residual resistivity increases from 21 µΩ cm (Mn3 Sn) to 16 mΩ cm with RRR ∼ 1.8" (Resistivity, p. 3)

**Internal evidence.** Fig. 2f reads 16.5 to 30 mΩ cm. The ratio 16 mΩ cm / 21 µΩ cm is 760. The temperature-dependent part, ρ(300 K) - ρ(2 K), is 234 - 21 = 213 µΩ cm for Mn3Sn but about 13.5 mΩ cm for the Co crystal, 63 times larger. Matthiessen's rule puts substitutional disorder mainly into the residual term; a factor of this size in the thermal part suggests the current path or geometry factor differs.

**Literature.** Estimate: ρ_MIR ≈ 3π²ħ/(e² k_F² l). With ħ/e² = 4108 Ω, k_F = 1 Å⁻¹ and l = 3 Å (assumed) this is 0.4 mΩ cm; with k_F = 0.5 Å⁻¹ it is 1.6 mΩ cm. Hussey et al. [C-011] discuss this scale; metals can exceed it (bad metals), so it is a flag, not a bound. 16 mΩ cm is 10 to 40 times the estimate while dρ/dT stays positive.

**Alternatives.** Microcracks or flux inclusions, current redistribution along c, contact geometry error, a µΩ/mΩ mistake, or a real change of carrier density. Nothing in the paper excludes any.

**Standard practice.** Contact geometry, crystal dimensions and several crystals (P-15) should be reported. (P-11, P-20)

**Strongest reading.** The measured Co crystal is far more resistive than the Mn3Sn crystal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e,f; C-011
- **Would settle it:** Repeat on several bar-shaped crystals with stated dimensions; Hall carrier density.
- **Summary:** An increase is shown, but 16 mΩ cm and the 63-fold larger temperature-dependent part point to geometry, unit or crack problems.

### B-05: Cause of the resistivity rise

**Claim (verbatim).** "attributed to the reduction of the DOS at EF [55] owing to lattice contraction and enhanced disorder-induced scattering." (Resistivity, p. 3)

**Internal evidence.** No Hall, specific-heat or band-structure data are presented. The contraction (0.75% in volume from Table I, or 0.2% as stated) is small.

**Literature.** [55] was read at abstract level only [C-006]: a DFT study of hexagonal Mn3Sn under pressure, despite 'half Heusler' in its title. The abstract reports a metallic DOS but no peak at E_F and no resistivity. Its full text was not accessible, so no verdict on the citation itself is drawn from silence.

**Alternatives.** Crystal damage, geometry error (B-04) or disorder scattering alone.

**Standard practice.** Hall coefficient or low-temperature heat capacity to test a DOS change. (P-6)

**Strongest reading.** Disorder from substitution should raise the residual resistivity by some amount.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; paper: p. 3
- **Would settle it:** Hall carrier density and electronic specific heat for both compositions.
- **Summary:** No DOS or carrier measurement; the cited abstract concerns Mn3Sn under pressure and does not mention resistivity.

### B-06: Kondo behaviour in Fe-doped Mn3Sn

**Check.** [42], read as arXiv:2210.14150v1 [C-004], lists weak localization, Kondo effect and electron-electron scattering and reports the best fit for the last, at x = 0.35 only. [43] was read at abstract level only [C-005], which mentions no Kondo behaviour. The cluster explanation is the paper's own suggestion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-005
- **Would settle it:** Quote the specific result in [42] or [43] that shows Kondo behaviour.
- **Summary:** The opened source reports an upturn only at x = 0.35 and assigns it to electron-electron scattering, not Kondo clusters.

### B-07: Hysteresis in Co crystal

**Claim (verbatim).** "A clear hysteretic behaviour between 170 and 205 K as shown in the inset of Fig. 2f, indicate signature of FOPT." (Resistivity, p. 3)

**Internal evidence.** The inset of Fig. 2f shows separated heating and cooling branches from about 170 to 210 K. In the main panel the branches also differ at temperatures well below 170 K.

**Literature.** Not needed.

**Alternatives.** Thermal lag between thermometer and crystal; not excluded since the resistivity sweep rate and a rate test are not given (the 1 K/min in the methods is for magnetization).

**Standard practice.** Show that the loop width is independent of sweep rate. (P-6)

**Strongest reading.** A hysteretic anomaly exists near 170-210 K, suggestive of a first-order component at zero field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f
- **Would settle it:** Rate-dependence or minor-loop measurements.
- **Summary:** Hysteresis is visible, but heating and cooling also differ well outside that window and the sweep rate is not stated.

## Group B summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
