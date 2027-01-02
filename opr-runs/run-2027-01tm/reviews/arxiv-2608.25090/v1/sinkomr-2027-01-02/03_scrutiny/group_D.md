# Group D: Transport and photoresponse

### D-01: Ohmic I-V and conductivity value

**Claim (verbatim).** "revealing ohmic behavior over the entire temperature range with a maximal conductivity of ρ = 24.3 mS/m at 300 K." (p7, Fig. 11)

**Internal evidence.** Fig. 11 uses a symmetric-log current axis; the 300 K curve (≈15 nA at 0.1 V, ≈146 nA at 1 V) is consistent with a linear I-V, so ohmic behaviour holds at the higher temperatures (below 150 K the currents are unresolved). Fig. 12 gives log σ = -7.61 at 300 K in 'S·m-1', i.e. 2.5×10^-8 S/m, while the text gives 2.43×10^-2 S/m (log = -1.61). The offset of exactly 6 decades indicates S/µm plotted and labelled as S/m, but which is right cannot be told without dimensions. The symbol ρ (resistivity) is used for conductivity.

**Literature.** No source needed.

**Alternatives.** Contact resistance in a two-probe measurement lowers the apparent conductivity.

**Standard practice.** Crystal length, cross-section and a four-probe or transfer-length check would be normal.

**Strongest reading.** The 300 K two-terminal conductance is about 1.5×10^-7 S and linear in voltage.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs 11, 12
- **Would settle it:** Crystal dimensions and a corrected Fig. 12 axis.
- **Summary:** Linearity holds on the symmetric-log plot, but the conductivity disagrees with Fig. 12 by 10^6 and has no geometry.

### D-02: I-V shape indicates semiconductor

**Claim (verbatim).** "Decreasing currents for decreasing voltages indicates semiconducting behavior of the Rb0.5WTe2 crystals." (p7)

**Internal evidence.** Current falling with voltage is Ohm's law and holds for metals too; the semiconducting evidence is the temperature dependence.

**Literature.** None.

**Alternatives.** A metal gives the same voltage dependence.

**Standard practice.** Cite the temperature dependence instead.

**Strongest reading.** Nothing about the conduction class follows from the voltage dependence alone.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 11
- **Would settle it:** Rely on R(T), as in D-03.
- **Summary:** Every conductor passes less current at lower voltage.

### D-03: Rb0.5WTe2 crystals are semiconducting

**Claim (verbatim).** "By fitting the conductivities from room temperature down to 150 K an activation barrier to transport" (p7, Fig. 12)

**Internal evidence.** The registry claim is that the transport is thermally activated: log σ falls about 4 decades from 300 to 150 K (Fig. 12; Fig. 11 shows 146 nA to near zero at 1 V) and fits a line. The number of crystals is not stated.

**Literature.** A semiconductor-like R(T) is reported on Li intercalation, with a 0.14 eV computed gap [C-002]; Zhu et al. report metallic K_xWTe2 in a different structural product [C-006].

**Alternatives.** Activated conduction could come from contacts, barriers between cracked segments or a degraded surface; linear I-V argues against strong Schottky contacts but does not exclude activated inter-domain barriers. Partial hydrolysis during silver-paste contacting is not excluded.

**Standard practice.** A four-probe measurement on several crystals, with a check that the crystal is still the P21/m phase, would be expected for a strong statement. The transport crystals were grown by a different protocol (-80 °C, five weeks) from the refined powder.

**Strongest reading.** The contacted crystal(s) conduct by a thermally activated process.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs 11-12; C-002
- **Summary:** Fig. 12 conductivity falls about four decades from 300 to 150 K and follows an activated law; I-V is linear.

### D-04: Activation barrier 0.476 eV

**Claim (verbatim).** "an activation barrier to transport of 0.476 eV can be determined under the assumption of a fixed value of the Fermi energy." (p7, p9)

**Internal evidence.** A least-squares fit to the seven 150-300 K points read from Fig. 12 (base-10 log) gives Ea = 0.238 ± 0.010 eV from σ ∝ exp(-Ea/kT), and 2Ea = 0.476 eV. So 0.476 eV is the gap Eg = 2Ea for an intrinsic semiconductor with a mid-gap Fermi level, not the activation barrier. The value also depends on the fit window (upper four points 0.58 eV, lower four 0.44 eV as 2Ea), reflecting curvature, and no uncertainty is given.

**Literature.** Refs 99-102 for the method were not opened.

**Alternatives.** Extrinsic or hopping conduction would give Ea unrelated to Eg.

**Standard practice.** State the model, the uncertainty and the window sensitivity.

**Strongest reading.** Ea ≈ 0.24 eV; Eg ≈ 0.48 eV only if conduction is intrinsic.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 12 (refit)
- **Would settle it:** State Ea and Eg = 2Ea separately, with uncertainty and fit window.
- **Summary:** The Arrhenius slope gives 0.238 eV; 0.476 eV is twice that.

### D-05: Photoresponse proves semiconducting behaviour

**Claim (verbatim).** "Further proof of the semiconducting behavior can be found by measuring the crystal under illumination with a 779 nm CW-laser" (p7, Fig. 13)

**Internal evidence.** At 250 K the current rises from about 3.0 to 10.3 nA. With Ea = 0.238 eV, heating to about 281 K (31 K) would give this. A rise of current on illumination, whether from photocarriers or from heating an activated conductor, is what a semiconductor does; a metal would not gain a factor 3.4. The methods give 1 V bias, the text and caption 0.2 V (Fig. 11 supports 0.2 V: about 2.7 nA expected at 250 K).

**Literature.** No source needed for the estimate.

**Alternatives.** Bolometric heating explains the response without photocarriers; nothing in the paper separates them.

**Standard practice.** Power dependence, modulation-frequency dependence and a calculated temperature rise would be normal.

**Strongest reading.** The response is consistent with semiconducting transport; if thermal, it repeats the temperature dependence and is not independent proof.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs 12-13 (estimate)
- **Would settle it:** Frequency- and power-dependent response, or sub-gap excitation.
- **Summary:** The current rise fits semiconducting conduction, but heating alone could give it, so it is not clearly independent evidence.

### D-06: Two components: carriers then heating

**Claim (verbatim).** "The first rise can be attributed to photoexcited charge carriers; the second, to the effect of the crystal’s concurrent heating." (p7)

**Internal evidence.** The rise takes about 0.5 s at the sampling shown and the decay has a similar fast step and ~1 s tail; carrier lifetimes are normally far shorter than this, while thermal time constants of a crystal on an oxidised substrate can be this long.

**Literature.** None.

**Alternatives.** Both components thermal, with two thermal paths.

**Standard practice.** Time-resolved measurement with fast electronics (a pulsed laser driver is listed).

**Strongest reading.** The two time components are not assigned.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 13
- **Would settle it:** Pulsed or modulated excitation with resolution well below 1 s.
- **Summary:** The fast part rises over about 0.5 s, which does not identify photocarriers.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, E-03, F-01
- Registry changes made in this phase: none
