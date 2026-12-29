# Group C: Voltage decomposition

### C-01: Origin of interlayer current

**Check.** Stated as a possibility. A 0.6 degree tilt is given for some films; rho_c/rho_ab = 400 amplifies it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. 1
- **Summary:** A leakage current across the layers from misalignment or inhomogeneity is an ordinary possibility.

### C-02: Symmetric share of the voltage

**Claim (verbatim).** "As calculations have shown, the contribution of 𝑈𝑈𝑅𝑅 (~𝑗𝑗𝑦𝑦 ) in our samples amounts to 60% of the total voltage value." (Sec. 4.2, p.13)

**Internal evidence.** Eq. (11) needs Uy(B) and Uy(-B). Figs. 3 and 4b are labelled negative field; Fig. 4a has unsigned fields. If Fig. 4a is +B (assumption), the symmetric share at 0.587 mA is near 60% at 3 T but near 87% for j+ at 4 T.

**Literature.** [32] not available.

**Alternatives.** The share can depend on field and current.

**Standard practice.** No uncertainty or field range is given (P-2).

**Strongest reading.** Uy clearly has a large part that does not reverse with B at some fields.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.2, App. 1
- **Would settle it:** Plot Uy at +B and -B on the same axes with UH and UR.
- **Summary:** The analysis is in an unavailable reference and the positive-field data needed for it are not identified.

### C-03: Uy(j) read as a Josephson I-V curve

**Claim (verbatim).** "Then the graph 𝑈𝑈𝑦𝑦 vs 𝑗𝑗 in Fig. 3 can be considered as a graph" (Sec. 4.2, p.13 (continues: Josephson current jy against voltage UH))

**Internal evidence.** Eq. (A1): Uy = UH + UR, with UR = Ryy jy. Uy is the potential difference between contacts that lie on opposite sides of the layer stack. The Josephson relation involves that total dc voltage, divided among the junctions, whatever its parity in B. The paper takes UH = Ryx j as the voltage "applied" across the junctions and Uy as a measure of jy. But jy also appears nowhere independently: it is inferred from Uy, which contains UH.

**Literature.** In Fiske theory the step condition is set by the dc voltage per junction, 2eV/h [C-001].

**Alternatives.** A smooth leakage proportional to j would give Uy linear in j with no resonance; structure can come from noise or fluctuating resistance.

**Standard practice.** No independent determination of jy or of the junction voltage (P-4).

**Strongest reading.** Part of Uy may arise from current crossing the layers.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. (A1), Figs. 3, 4
- **Would settle it:** A direct c-axis I-V measurement showing the same voltage positions.
- **Summary:** The dc voltage across the layers is the measured Uy itself, not only its Hall part, so relabelling j as a voltage axis is not justified.

### C-04: Conversion of current periods to voltage

**Claim (verbatim).** "the Hall resistance in the flux-flow regime, 𝑅𝑅𝑦𝑦𝑦𝑦 = (15.0 ± 2.5) Ω" (Sec. 4.1, p.12, Table 4)

**Internal evidence.** At 0.587 mA, R = 15 ohm gives UH = 8.8 mV. At -3 T the measured Uy is 0.91 mV (j+) and 0.43 mV (j-); if UH is the stated 40% of Uy it is below 0.4 mV. Uy/j itself runs from about 1.5 ohm at -3 T to about 70 ohm at -9 T (41 mV / 0.59 mA). Taking Fig. 4a as +B (assumption), UH/j = 0.6 ohm at 3 T, 1.1 ohm at 3.5 T and 2.8 ohm (j+) at 4 T.

**Literature.** [32] not available.

**Alternatives.** UH could reach 8.8 mV at 3 T only if |Uy(+3 T)| were about 17 to 19 mV. Fig. 4a shows 0.25 mV; its curves differ from the -B curves of Figs. 3 and 4b, so it is read as +B. Without Fig. 4a, the paper's own 60% symmetric share leaves UH at most 40% of Uy: about 0.4, 1.6 and 4.9 mV at -3, -3.5 and -4 T.

**Standard practice.** No field range for the 15 ohm is stated (P-7).

**Strongest reading.** The value may hold at higher field: at 4.5 T and above, 40% of Uy reaches 9 mV or more. It cannot hold at 3 to 4 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4a, 4b, Table 4
- **Would settle it:** Show UH(j) at each field from +B and -B data.
- **Summary:** One field-independent resistance is incompatible with the plotted voltages at 3 to 4 T.

## Group C summary

- Verdicts: 1 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04
- Registry changes made in this phase: none
