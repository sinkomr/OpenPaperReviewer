# Scrutiny, group E: Harmonic Hall analysis

### E-01: Linear second harmonic

**Check.** The data are linear over ±2 kOe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(d)
- **Summary:** The data are linear over ±2 kOe.

### E-02: Damping-like efficiency

**Claim (verbatim).** "29.65×10-6 Oe·cm2/A" (p. 8; Eq. (1); S7)

**Internal evidence.** The line in Fig. 3(e) passes through 408 Oe at 13.3 and 585 Oe at 20×10⁶ A/cm², giving about 29×10⁻⁶ Oe cm²/A. The extraction divides the V2ω slope by the V1ω curvature, but V1ω in Fig. S7(a) is flat at the plotted scale and no curvature fit or uncertainty is given. From the slope (about 2.0 µV/kOe) and HDL ≈ 0.59 kOe the implied curvature is about 7 µV/kOe², a 0.4 % change of 3.2 mV at 2 kOe (at J near 20×10⁶ A/cm², assumed for these traces).

**Literature.** A vertical temperature gradient with field-tilted magnetization gives an anomalous Nernst voltage in the Hall direction that is linear in Hx and does not reverse with Mz, the same symmetry as the damping-like term, and can lead to a large overestimate [C-002]. S7 argues it is a constant because Mz hardly changes; the relevant component is mx ∝ Hx, not Mz. The planar Hall correction with ξ = 0.045/0.50 ≈ 0.09 changes the damping-like value by only a few per cent [C-003].

**Alternatives.** Anomalous Nernst and other thermoelectric signals. Zero-field V2ω offsets of about 6.5 µV, larger than the field-induced change of about 4 µV at 2 kOe, show the second harmonic has sizeable non-torque parts.

**Standard practice.** Separation of thermal terms, for example by high-field or angle-dependent measurements (P-19), and shown first-harmonic fits (P-9).

**Strongest reading.** A damping-like-type response linear in J is measured; its size may include a thermal part.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S7, Figs. 3(d), S7(a); C-002; C-003
- **Would settle it:** Angle- or field-dependent harmonic measurements that separate the Nernst term; show the V1ω fits.
- **Summary:** The slope of Fig. 3(e) reproduces it, but a thermal signal linear in Hx is not excluded and the curvature fit is not shown.

### E-03: Field-like efficiency

**Claim (verbatim).** "2.86×10-6 Oe·cm2/A" (p. 9; S7)

**Internal evidence.** R(PHE) ≈ 0.045 Ω and R(AHE) ≈ 0.50 Ω give ξ ≈ 0.09 and 2ξ ≈ 0.18. The uncorrected FL/DL ratio is 2.86/29.65 = 0.096.

**Literature.** With planar Hall mixing, BY_true = (BY + 2ξBX)/(1 − 4ξ²) with signs set by the branch [C-003]. The mixing term ±0.18 BX is about twice the measured BY.

**Alternatives.** Oersted field, not subtracted.

**Standard practice.** Apply the correction (P-18).

**Strongest reading.** The field-like term is small compared with the damping-like term (about 0.3 of it at most under either sign of the correction).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7(c); paper: S7; C-003
- **Would settle it:** Reanalyse with the planar Hall correction and subtract the Oersted field.
- **Summary:** The neglected planar Hall term is larger than the field-like to damping-like ratio, so this value is not established.

### E-04: Spin Hall angle

**Claim (verbatim).** "yielding a value of 0.24." (p. 9; Eq. (2))

**Internal evidence.** θSH = (2e/ħ)·Ms·t·(HDL/J). With χ = 29.65×10⁻⁶ Oe cm²/A: MnGa (450 emu/cm³, 3 nm) gives 1.22; CMG (750, 1.5 nm) gives 1.01; net bilayer (55, 4.5 nm) gives 0.22. Only the last is near 0.24, and the paper does not say which was used. No uncertainty is given.

**Literature.** Effective-field measurements on antiparallel systems do not by themselves say whether spins go to one sublattice or to the net magnetization [C-011].

**Alternatives.** A thermal contribution to HDL (E-02).

**Standard practice.** State Ms, t, the transparency assumption and an uncertainty (P-20).

**Strongest reading.** If HDL refers to the net moment and has no thermal part, the effective efficiency is about 0.2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (2), Table 1, Fig. 3(a); C-011
- **Would settle it:** State Ms and t used, and justify them for an antiparallel bilayer.
- **Summary:** Ms and t are not given; MnGa values give 1.22 and the net bilayer moment gives 0.22.

### E-05: Comparable to other Weyl magnets

**Claim (verbatim).** "This value is comparable to those reported for other magnetic Weyl semimetals [13]." (p. 9)

**Internal evidence.** The paper gives no sign for 0.24.

**Literature.** Leiva et al. report θSH = −0.19 ± 0.04 for Co2MnGa from lateral spin valves [C-004].

**Alternatives.** Sign conventions and methods differ.

**Standard practice.** Compare sign and method.

**Strongest reading.** The magnitude is similar to one reported value for Co2MnGa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** State the sign and compare like with like.
- **Summary:** [13] reports −0.19 ± 0.04 for Co2MnGa itself, not another material, by a different method and with a negative sign.

### E-06: Damping-like dominance

**Claim (verbatim).** "These results indicate that the SOT in our system is dominated by the DL component, consistent with the intrinsic SHE of CMG." (p. 9)

**Internal evidence.** Hx slopes are about ten times the Hy slopes.

**Literature.** Thermal signals can mimic the damping-like term [C-002].

**Alternatives.** A damping-like torque can also arise from interfaces or extrinsic scattering.

**Standard practice.** Thermal separation (P-19).

**Strongest reading.** The field-like response is small compared with the Hx-linear response.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(d,e), S7(c); C-002
- **Would settle it:** As for E-02.
- **Summary:** The measured damping-like-type signal dominates, but it may include a thermal part and does not identify the intrinsic spin Hall effect.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-04
- Registry changes made in this phase: none
