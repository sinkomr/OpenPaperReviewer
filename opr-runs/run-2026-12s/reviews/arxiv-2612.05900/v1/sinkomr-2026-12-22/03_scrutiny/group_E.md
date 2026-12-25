# Group E: Parallel conduction and UCF absence

### E-01: Buffer conduction rises with Sn

**Check.** Fig. SI-2a at 2-25 K shows the order 8.5 < 12 < 14 at.% at every plotted temperature. The vacancy explanation is judged separately (A-04). The comparison band for nanowires uses total two-point resistance (D-02) and conductivity rather than sheet conductance of films of different thickness, which limits what the comparison says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Etched-buffer Hall bars show conductivity rising from 8.5 to 12 to 14 at.%.

### E-02: Mass rise is not lateral confinement

**Claim (verbatim).** "Because the nanowire width (~300 nm) greatly exceeds both the characteristic dimensions required for quantum-confinement-induced effective-mass enhancement33 and the Γ-electron Larmor radius (~15 nm)34" (Sec. 3.4, p. 13)

**Internal evidence.** SI-S4 evaluates r_L = hbar k_F/eB at 1 T with the 2D-derived density: n = 8e16 cm^-3 gives 88 nm, not 15 nm. About 15 nm results from the corrected density (3.7e17) at 10 T. With k_F = 2.2e8 m^-1 the Fermi wavelength is 28 nm, far below 300 nm, so the conclusion about confinement holds.

**Literature.** Ref 33 computes mass enhancement in narrow GaAs nanowires [C-033]; ref 34 relates the cyclotron radius to the wire radius in Sb nanowires [C-034].

**Alternatives.** None that changes the verdict.

**Standard practice.** Ordinary practice for this kind of statement.

**Strongest reading.** Lateral quantum confinement does not explain a factor of 2.6 in mass.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Eq. 5; SI-S4
- **Would settle it:** State the field and density used.
- **Summary:** Confinement is unlikely at this width, but the stated 15 nm radius does not follow from the SI's own inputs.

### E-03: Buffer damping explains the apparent mass

**Claim (verbatim).** "the larger fitted effective mass is consistent with additional temperature-dependent damping arising from the residual buffer contribution, whose relative influence increases with temperature (Fig. SI-2a)" (Sec. 3.4, p. 13, Fig. 3e; SI-2f)

**Internal evidence.** A shunt scales dR by about the square of the resistance. Between 1.6 and 4 K, zero-field R falls from about 3.4 to 2.8 kohm (Fig. 3a), 0.4 in ln R^2, while ln dR in Fig. 3e falls by about 0.9 (ln(dR/T) by 1.8), with almost no intrinsic thermal damping expected there for 0.061 m0. No shunt model is computed. The fitted lines also miss the end points by about 0.3-0.5 in ln, so ±0.015 m0 understates the uncertainty. The thinned 14 at.% device, on the most conductive buffer, gives 0.061 m0.

**Literature.** No outside source is needed beyond the paper.

The paper states that the contributions cannot be separated, yet uses the effect as support for E-05.

**Alternatives.** Residual background subtraction (D-01), a non-SdH origin of the features, contact-region carriers, or mobility that changes with temperature.

**Standard practice.** A buffer-only or buffer-removed nanowire, or a quantitative parallel-channel model (P-5).

**Strongest reading.** The apparent mass is not the intrinsic Γ mass; its cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,e; Fig. SI-2a; Sec. 3.4
- **Would settle it:** Same wires with the buffer removed or isolated, or a shunt model fitted to Rxx(T).
- **Summary:** No estimate or control shows that the buffer produces the extra damping, and the paper says the contributions cannot be separated.

### E-04: Why the buffer would hide UCF

**Claim (verbatim).** "Universal conductance fluctuations, in contrast, arise from phase-coherent interference of all electrons and scale with the fractional contribution of the coherent electronic channel to the total conductance28,29." (Sec. 3.4, p. 13)

**Internal evidence.** For parallel channels G = Gn + Gb, so dG = dGn whatever Gb is. In resistance dR = -R^2 dG, so a shunt carrying a fraction f of the conductance reduces dR by (1-f)^2 relative to the isolated channel: 0.25-0.64 for f = 0.2-0.5. The relative fluctuation dR/R = dGn/G is reduced in proportion to the coherent fraction (1-f), as the sentence says. This lowers visibility; it does not by itself remove fluctuations.

**Literature.** Refs 28 and 29 state that the fluctuation of a coherent conductor is of order e^2/h, with temperature and inelastic scattering reducing it [C-028] [C-029]; their abstracts say nothing about parallel channels.

**Alternatives.** The same R^2 factor applies to the Γ-channel SdH features (tensor mixing in field aside), so it does not by itself separate the two effects; that bears on E-05.

**Standard practice.** A quantitative estimate of expected dR against the noise floor (P-9).

**Strongest reading.** A shunt reduces the relative and resistance fluctuation amplitude, not the coherent channel's conductance fluctuation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.4; C-029
- **Would settle it:** Estimate dR from dG, the measured resistances and the noise floor.
- **Summary:** True for relative and resistance fluctuations; the absolute conductance fluctuation of the coherent channel is unchanged by a shunt.

### E-05: Buffer conduction, not dephasing, hides UCF

**Claim (verbatim).** "residual parallel conduction through the p-type GeSn buffer limits the visibility of universal conductance fluctuations, rather than the disappearance of phase coherence" (Abstract; Sec. 3.4; Conclusion)

**Internal evidence.** No fluctuation analysis of the nanowire data is shown, no noise floor is given and no expected amplitude is computed. An order estimate: a 1D segment with L = 500 nm and l_phi = 90-300 nm has dG of roughly 0.07-0.5 e^2/h; with dR = R^2 dG and the measured 3.4 kohm, which already includes any parallel buffer, that is about 30-200 ohm before thermal averaging (which could lower it several-fold), against visible noise of a few ohm. If instead only the ~0.2 kohm that scales with length is the wire (D-02), dR falls below 1 ohm and fluctuations would be invisible with or without a buffer. The paper's own SI says the 12 at.% buffer conducts less than the wires below about 2 K, where fluctuations should be largest. SdH features scale with the same R^2, so their survival does not show that UCF should be hidden. The paper says Hall data are absent and the channels cannot be separated.

**Literature.** Parallel conduction is not discussed as a UCF suppression mechanism in the abstracts of refs 28 and 29 [C-028] [C-029].

**Alternatives.** (1) Contact or lead resistance in series, indicated by the lack of length scaling. (2) Ensemble self-averaging for segments much longer than l_phi (up to 2500 nm). (3) Thermal smearing: L_T is about 80 nm at 1.6 K for D = 13 cm^2/s (value for the 8.5 at.% device). (4) Shorter coherence in the wire than the 2D fit suggests (D-05).

**Standard practice.** A wire without the conducting buffer, or a quantitative model (P-5, P-9).

**Strongest reading.** The high-Sn wires have a conducting buffer in parallel and no identified UCF; the causal link is a hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Fig. SI-2a,b,d; Sec. 3.4
- **Would settle it:** Four-probe nanowires of the same geometry with the buffer etched or isolated (or on an insulating substrate): UCF should appear if the buffer was the cause.
- **Summary:** No measurement or estimate shows the buffer is what hides fluctuations; series or contact resistance is an untested alternative.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03, E-05
- Registry changes made in this phase: none
