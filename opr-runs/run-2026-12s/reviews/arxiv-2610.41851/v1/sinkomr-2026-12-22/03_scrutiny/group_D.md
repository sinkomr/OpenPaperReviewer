# Group D: Reflectionless interpretation

### D-01: Model zero trajectory

**Claim (verbatim).** "The low-loss reflection zero approaches and crosses the real-frequency axis twice" (Sec. 3.1, Fig. 3a)

**Check.** Im z at large detuning is kp - gamma/2 (slightly negative in Fig. 3a) and rises by about g^2/km at resonance, so it crosses zero once on each side. This is a property of the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** Follows from Eq. (2) when the bare zero sits slightly below the axis.

### D-02: Field drives zero across axis

**Claim (verbatim).** "The magnetic-field magnitude tunes the magnon–phonon detuning, driving a low-loss reflection zero across the real-frequency axis and producing two field-tunable RLs with near-vanishing reflection." (Abstract)

**Check.** Measured: near-zeros at ±195 and ±400 Oe, with Re and Im zero contours crossing at both (Fig. 2e) and Argand loci through the origin (Fig. 2f), and a phase-step reversal between 185 and 195 Oe. No reversal or winding is shown at 400 Oe. The model places the zeros at wm/wp = 0.985 and 1.015 (±62 MHz), which matches the drawn magnon line of about 0.45-0.6 MHz/Oe. But for a saturated film with g = 2, f = gamma' sqrt((H+H1)(H+H2)) has df/dH >= gamma' = 2.8 MHz/Oe (arithmetic-geometric mean inequality), about 4.7 to 6 times steeper, so 195 Oe would be hundreds of MHz from a resonance at 330 Oe. The paper itself takes these fields to be saturating (Sec. 3.1). No magnetization data or dispersion formula is given.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 2g, 3a, 4c
- **Would settle it:** A measured magnon dispersion f(H) for the same film, and the detuning at 195 and 400 Oe from it.
- **Summary:** Near-zeros and one sign reversal are measured; the drawn field-to-detuning relation is far shallower than a saturated film allows and is not supported by magnon data.

### D-03: No zero EP at resonance

**Claim (verbatim).** "This behavior indicates that the system does not reach a reflection-zero EP at this point." (Sec. 3.1, Fig. 3d)

**Check.** Fig. 4d has g = 14.3 MHz below g(-1) = 24.4 MHz, so the two zeros share a real part at resonance within the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; Fig. 4d
- **Summary:** The plotted g is below the plotted reflection-zero threshold.

### D-04: Model phase matches data

**Claim (verbatim).** "The calculated phase evolution is also consistent with the experimentally observed restructuring of the S11 phase in Fig. 2(g)." (Sec. 3.1)

**Check.** The step sharpens at the near-zeros and reverses between 185 and 195 Oe as in the model. No trace above 400 Oe shows the second reversal, and the comparison is by eye with model frequencies not tied to fields.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g; Fig. 3b-f
- **Would settle it:** Measured traces just above 400 Oe overlaid on the calculation.
- **Summary:** Qualitative agreement at the measured fields; no measurement beyond the second reflectionless field.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see registry Depends on lines
- Registry changes made in this phase: none
