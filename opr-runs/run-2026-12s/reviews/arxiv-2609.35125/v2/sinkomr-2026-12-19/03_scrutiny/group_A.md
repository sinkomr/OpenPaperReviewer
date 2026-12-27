# Group A: Device, circuit and calibration quantities

### A-01: Gate-coupled LC readout of the BLG capacitance

**Check.** Fig. 2a and SM pp. 12-14 describe the topology: an inductor in parallel with the device and parasitics, coupled to the 50 Ω line through Cc. This is the topology of Ahmed et al. (C-007: "We wirebonded the inductor in parallel to the device gate capacitance to ground, Cd, and the circuit parasitic capacitance, Cp, and coupled to the Z0 line via a coupling capacitor Cc"). The resonance, the gate dependence and the DC cross-check are shown (Figs. 2-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The readout circuit and the resonance are shown and follow a standard gate-sensing layout.

### A-02: Inductance L = 61 nH

**Check.** The SM (p. 10) gives a fit of a parallel RLC resonance at 4 K with fixed R and C, and Tc = 14 K. No uncertainty is quoted, and L was measured at 4 K but is used at 30 mK. The absolute L matters little for the capacitance difference: with L changed by ±1 nH in my inversion of S12-S13 the extracted ΔC did not change (calculation, scratch script). The value is a routine kinetic-inductance fit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A plausible fit value for a NbTiN meander; no uncertainty given but ΔC is insensitive to it.

### A-03: Quality factors Qi ≈ 15, Qc ≈ 17, RΣ ≈ 4 kΩ

**Check.** With f0 = 686 MHz, Cc = 0.5 pF, CΣ ≈ 392 fF (Cc + CΣ ≈ 0.89 pF) and RΣ = 4 kΩ, Eqs. S5-S6 give Qi = 2π f0 (Cc + CΣ) RΣ = 2π × 6.86e8 × 8.9e-13 × 4e3 ≈ 15.3 and Qc = (Cc + CΣ)/(2π f0 Z0 Cc²) = 8.9e-13/(2π × 6.86e8 × 50 × 2.5e-25) ≈ 16.5, which agree with the quoted values. They are computed from the assumed Cc, CΣ, RΣ, not measured from the line shape (SM p. 12: "we use the results of Ref. [S2] to calculate the quality factors"), and the dip width in Fig. 2b (broad, of order 40-80 MHz) is compatible with a loaded Q of about 8 (calculation).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The numbers follow from the SM formulas and the circuit values; they are derived, not independently measured.

### A-04: Gate capacitances from the quantum Hall measurement

**Internal evidence.** The lever arms are fitted to a Landau fan (Fig. S1, 1.4 K) and the capacitances follow from CT0/B = e Aflake α: e × 14.7 µm² × 4.59e15 V^-1 m^-2 = 10.81 fF and × 3.79e15 = 8.93 fF (recomputed, agree). The α are per-area quantities and robust; the conversion to a capacitance needs Aflake = 14.7 µm². The thickness-based estimates with the quoted ε are 14.7 fF and 12.6 fF (recomputed: 14.69 and 12.60 fF) and are 36% and 41% above the quantum Hall values; the SM only says they "overestimate". If the gated area were smaller than 14.7 µm² the capacitances in Eq. 4 and the 434 fF interlayer term would scale together.

**Alternatives.** A smaller effective gated area (the Hall bar arms, contact regions), smaller ε of the dielectrics, or a quantum-capacitance correction in the fan would all produce a ratio of about 0.72 for both gates. Nothing in the paper separates them.

**Standard practice.** Aflake is not defined (flake or gated overlap); no uncertainty (P-3).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** The definition of Aflake and a stated uncertainty on α and A.
- **Summary:** The lever arms are well supported; the capacitances rest on an undefined area and differ by 36-41% from the dielectric estimate; the ΔC comparison in D-05 tests this.

### A-05: Citation for dry-transfer fabrication

**Check.** [S1] is J. Kim et al., Phys. Rev. Lett. 116, 097201 (2016). Its abstract (C-008) is about spin Hall magnetoresistance in metallic heavy-metal/ferromagnet bilayers, not about transfer of van der Waals layers. The record exists, but it does not support the statement. The dry-transfer technique is standard and the statement is probably true.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: SM p. 10; C-008
- **Would settle it:** Replacing [S1] by a transfer-technique reference.
- **Summary:** [S1] is a spin Hall magnetoresistance paper and does not support the sentence it is attached to.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03 (D-04), A-04 (D-05)
- Registry changes made in this phase: none
