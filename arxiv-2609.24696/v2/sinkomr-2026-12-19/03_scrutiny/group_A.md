# Group A: Samples, set-up and zero-field baseline

### A-01: Growth and orientation

**Check.** Floating-zone growth and X-ray alignment are stated with a citation [34] whose record matches (C-006, record only). No diffraction data, alignment accuracy, number of crystals or composition check is given (P-16, P-20). The accuracy matters for the β sites: in my single-ion calculation (Topic 2 of `05_methods.md`) the G1→E(1) energy of a β site at 14 T changes by about ±0.2 meV for a ±6° tilt of the field from [111], whereas the α site changes by about 0.01 meV. The statement as written is a procedure, it is not contradicted by anything in the paper, and the α line sits where the calculation puts it, so a gross misalignment is excluded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** a stated, standard procedure, uncontradicted; the alignment accuracy that matters for the β sites is not given.

### A-02: Temperature of 2 K

**Check.** The temperature is the cryostat set point; the laser power (about 400 µW) is stated "to minimize laser heating", but no measurement of the sample temperature under illumination, nor of the thermometer position, is described (P-25). Internal evidence that the sample temperature is close to the set point comes from the 5 K data: the simulation with the thermal population of G2 at 5 K reproduces both the G1→E(1) and G2→E(1) lines between about 2 and 7 T (Fig. 2c,d), which would not work if the sample were several kelvin warmer. For the B ∥ [111] result the exact value matters little at high field: the upper β level is split from the lower one by 1.48 meV at 14 T (my single-ion calculation), so its population is 2 × 10⁻⁴ at 2 K and 1.4 % at 4 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** set point, low power and the 5 K thermal-population match make 2 K plausible; no direct thermometry at the sample is shown.

### A-03: Zero-field assignment

**Check.** A single-ion diagonalization of Eqs. 1–2 with the Table I parameters (J = 4, gJ = 4/5, Stevens operators as in the standard Hutchings convention; Topic 2 of `05_methods.md`) gives zero-field levels at 9.23 meV (single level), 56.06 (doublet), 82.08, 94.39 (doublet) and 109.09 meV. The paper's Table II lists 10.5 (E(1), at 14 T), 55.2/57.4 (v1, v2), 82.9, 94.2 and 109.9 meV at 14 T; the first and the vibronic pair agree within the field shift and the stated vibronic splitting, and six transitions are counted. Reference [17] itself was not opened (C-005, record only), so the assignment is confirmed by the numbers, not by the source.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table I reproduces the six observed zero-field transitions to about 1 meV in my own diagonalization; [17] not opened.

### A-04: Magnetization characterization

**Check.** Fig. 4 shows M(B) at 2 K to 7 T for both directions. The statement is met. The sample mass or moment scale, the number of crystals, demagnetization and error bars are not given (P-5, P-20), which limits how far Fig. 4 can be used (see E-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** magnetization curves at 2 K to 7 T are shown; scale and uncertainty are not described.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (B-01, C-01), A-04 (E-01)
- Registry changes made in this phase: none
