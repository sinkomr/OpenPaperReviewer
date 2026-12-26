# Group A: Devices, stacking and band structure

### A-01: Stacking assignment 2+ABA versus 2+ABC

**Claim (verbatim).** "The devices consist of a Bernal-stacked bilayer graphene twisted relative to a Bernal (ABA) or rhombohedral (ABC) stacked trilayer, denoted 2+ABA and 2+ABC configurations, respectively" (p. 2)

**Internal evidence.** The direct stacking characterization (Fig. S1, Methods; refs [48]–[51], [53] are presumably the infrared, Raman and SHG methods) is not supplied. Indirect evidence in the main text is consistent with the assignment: D1 and D2 at nearly equal angles behave very differently (Fig. 1(b)–(d)), the ν = +4 gap versus D follows the calculated contrast (Fig. 1(e)), and D1 shows C = ±3 states (Fig. 4) as expected for a 2+ABC moiré band [C-001].

**Literature.** [C-001] reports C = 3 at ν = 1 in twisted rhombohedral trilayer–bilayer and reads this as confirming rhombohedral stacking.

**Alternatives.** Partial ABC→ABA relaxation or mixed-stacking domains in the channel (P-48, P-49) are not addressed in the main text; the clean C = 3 quantization in D1 makes a dominant ABA channel unlikely.

**Standard practice.** Raman or infrared imaging of the trilayer before and after stacking, ideally on the finished device (P-46, P-47). Done according to the text, not visible here.

**Strongest reading.** D1 behaves as a 2+ABC device and D2 differently; the direct characterization cannot be inspected.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b)–(e), Fig. 4; C-001

### A-02: Twist angles 1.20° (D1) and 1.19° (D2)

**Check.** The angle determination is in the missing Methods, but it can be cross-checked. For θ = 1.20°, λM = 0.246 nm/(2 sin 0.60°) = 11.75 nm, unit-cell area 119.5 nm², ns = 8.37 × 10¹¹ cm⁻², so ν = 4 at 3.35 × 10¹² cm⁻², consistent with the ν = ±4 features in Fig. 1(b). The Streda slopes in Fig. 4(c),(d), converted with this ns, give integer Chern numbers (C ≈ 1.0, 2.9, −3.0; see E-01), which would not happen if ns were badly off. D2's angle can only be checked against the ν = ±4 features in Fig. 1(c), which also agree. Twist-angle homogeneity (P-48) is not shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: D1 shows strong correlated insulators on the electron side, D2 much weaker

**Check.** Fig. 1(b),(c) and the linecut in Fig. 1(d) show resistance peaks at integer ν > 0 for D1 of several kΩ, while D2's are about ten times smaller (the D2 trace is multiplied by 10). "Correlated insulating" is inferred from peaks at 1.5 K, without temperature dependence; as a description of resistive states it stands.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: Similar behaviour in D3–D5

**Claim (verbatim).** "Similar correlated insulating behaviors are also observed at T = 1.5 K in three additional 2+ABC devices, D3-D5, with different twist angles from 1.21° to 1.35° [Fig. S2]." (p. 2)

**Internal evidence.** The only evidence is Fig. S2, which was not supplied.

**Literature.** Not applicable.

**Alternatives.** Not assessable.

**Standard practice.** Reporting the phase diagrams of each device (P-16, P-61).

**Strongest reading.** Cannot be judged from the material available.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2 cites Fig. S2 only
- **Would settle it:** Fig. S2 (Rxx(ν, D) of D3–D5 at 1.5 K).

### A-05: Calculated gaps qualitatively reproduce the ν = +4 contrast

**Check.** Fig. 1(e) top: 2+ABC calculated gap peaks (~5 meV) near D ≈ 0 and falls with |D|; 2+ABA shows a small gap at negative D, none at small positive D and a gap again near D ≈ +0.4 V/nm. Fig. 1(e) bottom shows the same qualitative shapes in Rxx at ν = +4 for D1 and D2. The claim is explicitly qualitative and the panel shows it. Model parameters are not given in the main text (P-2, P-45), so the calculation cannot be repeated from the paper.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-06: Calculated DOS enhancement at positive D coincides with the correlated states

**Check.** Fig. 1(f) shows a strong DOS maximum for 2+ABC at ν ≈ 1–3, D ≈ 0.3–0.6 V/nm and a weaker one on the hole side; Fig. 1(g) for 2+ABA shows only weak structure. The positions match the resistive states in Fig. 1(b). The comparison is qualitative, as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-07: Agreement with earlier reports demonstrates the crucial role of rhombohedral stacking

**Claim (verbatim).** "These observations agree well with the previous reports with larger twist angles [34,39], demonstrating the crucial role played by rhombohedral stacking." (p. 2)

**Internal evidence.** The contrast rests on one 2+ABC device (D1) and one 2+ABA device (D2) at 1.20° and 1.19° (Fig. 1). D3–D5 (all 2+ABC) are said to behave like D1 (A-04, not visible). There is one 2+ABA control device.

**Literature.** [C-001] reports strong correlated and Chern states in 2+ABC at 1.3°–1.5°, consistent with D1. [39] (C-007) was not opened, so its 2+ABA comparison is unverified.

**Alternatives.** Device-to-device differences in disorder, twist-angle homogeneity or hBN alignment could also weaken correlated states in a single device; with one 2+ABA device this is not excluded by a measurement, though the agreement of Fig. 1(e) with the calculated stacking-dependent gaps argues against it.

**Standard practice.** More than one device per stacking (P-16, P-61); a disorder metric per device (P-38). Optional for a qualitative statement, but "demonstrating" asks for it.

**Strongest reading.** One 2+ABA device at the same angle shows much weaker correlated states than the 2+ABC device, in line with the calculated band structure and with [C-001]; this is consistent with, but from one device pair does not demonstrate, a crucial role of stacking.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b)–(g); C-001
- **Would settle it:** a second 2+ABA device near 1.2° (or a single device with both stacking domains) showing the same contrast.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02 (all later groups use D1's stacking and angle)
- Registry changes made in this phase: none
