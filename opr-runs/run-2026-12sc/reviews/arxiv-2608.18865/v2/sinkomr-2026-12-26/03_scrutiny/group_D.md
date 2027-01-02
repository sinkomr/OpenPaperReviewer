# Phase 3: Group D: Magnetic field

### D-01: suppression in field

**Claim (verbatim).** "The characteristic suppression of superconductivity is observed in magnetic fields." (Abstract, p. 1)

**Internal evidence.** Temperature sweeps at 0, 5, 10, 14 T and isothermal field sweeps in both cells shift consistently; Fig. 4 combines them on one line.

**Literature.** As reported for bulk LaH10 [C-001][C-004].

**Alternatives.** Magnetoresistance of a normal metal would not move a sharp step by 15 K.

**Standard practice.** Two sweep types in two cells.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4, S10
- **Summary:** Both sweep types in both cells show it.

### D-02: 15 K at 14 T

**Check.** Onset moves from about 246.6 to 231.6 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3(a), 4
- **Summary:** Reads directly from the figure.

### D-03: zero-field step

**Check.** Drozdov et al. show a step near 245 K that vanishes in a small field and attribute it to inhomogeneity [C-003]. The same reading here is ordinary.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** The cited work reports the same behaviour.

### D-04: slopes near Tc

**Claim (verbatim).** "Linear behaviour of Hc2 (T ) is observed close to Tc , with the slope dHc2 /dT equal to −0.95 T K−1 and −0.92 T K−1 in DACs 1 and 2 respectively, close to values reported in Refs. [2, 9]." (§II.C, p. 8)

**Internal evidence.** Fig. 4 is linear with temperature- and field-sweep points together; the slope follows from 14 T over about 15 K. No uncertainty or fit range is given.

**Literature.** Table I quotes −0.90 [2] and −0.83 T/K [9]; Sun et al. give −0.83 [C-004]. The value for [2] was not located in the preprint.

**Alternatives.** The criterion (onset intersection) affects the slope; it differs from the 90% and 50% criteria of [2].

**Standard practice.** Uncertainty would be expected.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-004
- **Summary:** Linear data support the slopes; 'close' is fair.

### D-05: Hc2(0) extrapolation

**Claim (verbatim).** "Fits to the Ginzburg-Landau (GL) and simplified Werthamer–Helfand–Hohenberg (WHH) models [29] yield estimates of the zero-temperature limit of the upper critical field Hc2 (0) in the range 120 − 167 T for DAC 1 and 116 − 159 T for DAC 2" (§II.C, p. 8)

**Internal evidence.** Recomputed: WHH 0.693·Tc·|slope| = 162 and 157 T. The 'GL' values (120, 116 T) are within 3% of Tc·|slope|/2 = 117 and 113 T, so the form is evidently Hc2(0)(1 − t²). The paper writes neither formula. The other common form, (1 − t²)/(1 + t²), would give about 234 and 227 T from the same slopes.

**Literature.** Drozdov et al. used (1 − t²) [C-002]; Sun et al. obtained 143.5 T from WHH with data to 60 T [C-004].

**Alternatives.** The range is the spread of two chosen models, not an uncertainty.

**Standard practice.** State the formula and criterion (P-22).

**Strongest reading.** With WHH and the parabolic form, Hc2(0) is 116–167 T; other accepted forms fall outside, so this is not a bound.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-002; C-004
- **Would settle it:** Write out both formulas and show the (1 − t²)/(1 + t²) result.
- **Summary:** The range holds only for an unstated parabolic 'GL' form; another common form gives about 230 T.

### D-06: orbital limiting

**Check.** 455/162 = 2.8. Even the 230 T form lies well below the Pauli field, and strong coupling raises the Pauli limit, so the suggestion survives the model choice.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §II.C
- **Summary:** Holds under every extrapolation form considered.

### D-07: coherence length

**Claim (verbatim).** "Substituting Hc2 (0) as estimated from GL and WHH models, we find ξ(0) = 1.40 − 1.66 nm" (§II.C, p. 8)

**Internal evidence.** ξ = (Φ0/2πHc2)^½ gives 1.66 nm at 120 T and 1.40 nm at 167 T; DAC 2 values also recompute. The Fermi velocities that follow recompute too (2.50–2.96×10⁵ m/s), using weak-coupling BCS, as labelled.

**Literature.** Errea et al. find strong coupling in this phase [C-012], so vF from the BCS relation is nominal.

**Alternatives.** With Hc2(0) ≈ 230 T, ξ would be about 1.2 nm.

**Standard practice.** Model dependence should be carried into the range.

**Strongest reading.** ξ(0) of about 1.2–1.7 nm; the quoted range assumes the two chosen forms.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Table I; C-012
- **Would settle it:** As for D-05.
- **Summary:** Arithmetic is right; the range inherits the unstated model choice.

### D-08: cause of differences between studies

**Claim (verbatim).** "Differences observed in the coherence length and the slope near Tc likely arise due to differences in sample purity and mean free path between the different studies." (§II.C, p. 9)

**Internal evidence.** No mean free path or purity measure is compared. The studies also differ in pressure (136, 150, 168, 176 GPa) and in the Tc criterion used for Hc2.

**Literature.** Table I slopes of this work differ from the earlier ones by 0.02–0.12 T/K.

**Alternatives.** Pressure, criterion (onset against 90%/50%) and fit range would each produce differences of this size.

**Standard practice.** Apply one criterion to all data sets before attributing a difference.

**Strongest reading.** The values differ between studies; the cause is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §II.C, Table I
- **Would settle it:** Re-extract all slopes with one criterion and compare normal-state resistivities.
- **Summary:** No evidence for purity or mean free path, and criteria and pressures differ.

### D-09: broadening above 14 T

**Claim (verbatim).** "the transition widths of our LaH10±δ films initially decrease with magnetic field before gradually increasing above 14 T (see Fig. S11(a))" (§II.C, p. 9)

**Internal evidence.** 14 T is the highest field measured, so nothing is shown above it. In Fig. S11(a) the 90–10% width of DAC 1 rises only at the last point (0.0244 to 0.0294); DAC 2 goes 0.0185 to 0.0188, which is flat within reading error. The S11 caption says 'begin to broaden at 14 T'.

**Literature.** Not needed.

**Alternatives.** Wording slip for 'at 14 T', as the caption has it; the text also says 14 T is the maximum field. The paper's data do not reach the range the sentence names, so they neither show nor contradict a rise there.

**Standard practice.** State only the measured range.

**Strongest reading.** Widths fall up to about 10 T; at 14 T DAC 1 rises and DAC 2 is flat.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S11(a) and caption; §V (14 T magnet)
- **Would settle it:** Correct the sentence.
- **Summary:** No data exist above 14 T, and DAC 2 shows no rise at 14 T.

### D-10: monotonic broadening, DAC 1

**Check.** DAC 1 squares read 0.0075, 0.0108, 0.0097, 0.0139 (±0.0003): the third is below the second. The main text repeats 'increases monotonically'. The net rise from zero field to 14 T holds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S11(a)
- **Would settle it:** Say the width rises overall, or give error bars that cover the dip.
- **Summary:** DAC 1 widths dip between the second and third field.

### D-11: monotonic broadening, DAC 2

**Check.** DAC 2 squares read 0.0037, 0.0045, 0.0058, 0.0072.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S11(a)
- **Summary:** Shown directly.

## Group D summary

- Verdicts: 6 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: the S11 monotonicity statement split into D-10 and D-11
