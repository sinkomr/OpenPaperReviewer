# Group D: Phonon

### D-01: One prominent sharp mode near 400 cm⁻¹ is clear; a very weak second narrow feature near 335 cm⁻¹ is not discussed.

**Claim (verbatim).** "a single sharp infrared-active phonon mode at 396 cm−1(49 meV)" (Abstract; Sec. III, p. 3)

**Internal evidence.** The deposited 10 K a-axis σ1 peaks at 399-401 cm⁻¹ (2 cm⁻¹ point spacing), the c-axis feature at about 399 cm⁻¹ [C-016]; the text gives ≈396. A shoulder at 335 cm⁻¹ (about 2-3% above its surroundings, 10 K only) is given its own narrow Lorentzian in Fig. 3(a) but is not mentioned.

**Literature.** None needed.

**Alternatives.** The 335 cm⁻¹ feature could be a second weak B3u phonon or noise; it is gone by 50-100 K in the deposited data, so it is not established as a mode.

**Standard practice.** List all narrow oscillators with ω, γ and strength (P-8).

**Strongest reading.** One prominent phonon near 396-400 cm⁻¹.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,c; C-016
- **Summary:** One prominent sharp mode near 400 cm⁻¹ is clear; a very weak second narrow feature near 335 cm⁻¹ is not discussed.

### D-02: The a-axis mode is much stronger; a much smaller width is not shown.

**Claim (verbatim).** "in both directions, although much sharper when light was polarized parallel to the a-axis." (Sec. III, p. 3)

**Internal evidence.** In the 10 K files the a-axis peak stands about 4000 Ω⁻¹cm⁻¹ above a sloping background, the c-axis feature about 700 and asymmetric, with a high-frequency edge about 12 cm⁻¹ wide [C-016]. A rough half-height estimate gives widths of order 20 cm⁻¹ for both. No fitted γ is reported.

**Literature.** None needed.

**Alternatives.** A Fano line shape and background choice make the c-axis width uncertain.

**Standard practice.** Quote fitted widths (P-8).

**Strongest reading.** The feature appears in both polarizations and is far more prominent for E∥a.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,c; C-016
- **Would settle it:** Fitted γ with uncertainty for both polarizations.
- **Summary:** The a-axis mode is much stronger; a much smaller width is not shown.

### D-03: The listed modes total 66, which is not a multiple of the 21 degrees of freedom per TaNiTe5 formula unit.

**Claim (verbatim).** "Γirr = 10Ag +10B1g +8B2g +8B3g +9B1u +10B2u +11B3u" (Sec. III, p. 3)

**Internal evidence.** 10+10+8+8+9+10+11 = 66. A cell with Z formula units of seven atoms has 21Z modes, so 66 is impossible. Cmcm is C-centred, and the paper's lattice parameters (V = 725 Å³) with a physical density (8.0 g/cm³ for Z = 4) give 2 formula units in the primitive cell: 42 modes.

**Literature.** Standard factor-group counting.

**Alternatives.** A typographical or input error to the counting program.

**Standard practice.** Derive from the Wyckoff positions of ref. [15] (P-8).

**Strongest reading.** Bu modes are the infrared-active ones; B3u is polarized along a. The stated counts are wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III (formula unit, lattice parameters, space group)
- **Would settle it:** Redo the factor-group analysis from the Wyckoff positions (for 4c, 4c, 4c, 8f, 8f it gives 7Ag+5B1g+2B2g+7B3g+2Au+7B1u+7B2u+5B3u; positions to be confirmed against ref. [15]).
- **Summary:** The listed modes total 66, which is not a multiple of the 21 degrees of freedom per TaNiTe5 formula unit.

### D-04: No calculated frequency, strength or force constants are given, and a B3u mode cannot explain the feature seen for E∥c.

**Claim (verbatim).** "A calculation using an empirical model normal coordinate analysis (force field model) [17] gives one strong mode along the a axis, which we identify as a B3u mode, at a frequency consistent with our measurements." (Sec. III, pp. 3-4)

**Internal evidence.** Neither the calculated frequency nor parameters are given or deposited. B3u is dipole active only along a, yet the text reports the mode in both polarizations; no B1u partner or leakage estimate is discussed.

**Literature.** Ref. [17] is a program; nothing to check.

**Alternatives.** Polarizer leakage or crystal misalignment (c-axis strength is about one sixth of a-axis) or an accidentally degenerate B1u mode.

**Standard practice.** Give calculated frequencies and polarizer extinction (P-8).

**Strongest reading.** The a-axis mode plausibly has B3u symmetry; the model support and the c-axis feature are not documented.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 3-4
- **Would settle it:** Calculated frequencies for B1u and B3u (DFPT or the force-field inputs) and a polarization-angle scan.
- **Summary:** No calculated frequency, strength or force constants are given, and a B3u mode cannot explain the feature seen for E∥c.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
