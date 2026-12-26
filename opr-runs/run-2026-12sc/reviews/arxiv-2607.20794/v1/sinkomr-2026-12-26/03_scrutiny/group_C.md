# Group C: Rectification

### C-01: Square-wave rectification

**Claim (verbatim).** "The device switches reproducibly between the superconducting and normal states [the middle panel of Fig. 3(a)], and the switching polarity reverses upon reversing the applied magnetic field" (Sec. 2, pp. 4–5; Fig. 3(a))

**Internal evidence.** A ±190 µA drive lies between 117 and 210 µA; V ≈ 0.29 V ≈ 190 µA × 1.5 kΩ appears in one polarity only and swaps with field sign. Five cycles are shown; margin to the larger Ic is about 20 µA.

**Literature.** Such demonstrations are standard [C-009].

**Alternatives.** None: the thresholds match the DC data.

**Standard practice.** Cycle count beyond five rests on Fig. S4 (C-04).

**Strongest reading.** As written for the cycles shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)
- **Summary:** Half-wave output in both field signs, consistent with Fig. 1(c).

### C-02: Sine-wave rectification

**Claim (verbatim).** "The resulting DC output voltage, mapped in Fig. 3(b), confirms efficient rectification over a broad range of magnetic fields." (Sec. 2, p. 5; Fig. 3(b))

**Internal evidence.** Vdc is odd in B and nonzero in a band that follows the two Ic(B) branches. "Efficient" is not quantified (no power or conversion figure). Vdc is near zero above ≈ 0.24 mA; a model with switching at Ic± and retrapping at 20 µA predicts |Vdc| = R I0 |√(1−(Ic+/I0)²) − √(1−(Ic−/I0)²)|/2π ≈ 0.013–0.03 V there for 0.5–1 kG (R = 1.5 kΩ). The paper does not discuss this.

**Literature.** None needed.

**Alternatives.** Heating at high drive, or an averaging or protocol effect of the nanovoltmeter, could suppress Vdc above the larger Ic; the paper gives no detail.

**Standard practice.** P-5: amplitude definition, averaging and temperature are not stated.

**Strongest reading.** The device produces a field-reversible DC voltage under AC drive over a wide field range.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Summary:** A field-odd DC voltage appears between the two switching currents.

### C-03: Rectification 2–7 K

**Claim (verbatim).** "the rectification effect was systematically verified at multiple temperatures from 2 K to 7 K below Tc, where robust rectification persists across the entire range (Fig. S2)." (Sec. 2, p. 5)

**Internal evidence.** Fig. 4 shows Ic nonreciprocity up to 7 K, but no rectification traces.

**Literature.** None.

**Alternatives.** None assessed.

**Standard practice.** P-1.

**Strongest reading.** Ic data make rectification possible up to about 7 K.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5 (Fig. S2 not supplied)
- **Would settle it:** Fig. S2.
- **Summary:** The evidence is in a supplement that was not supplied.

### C-04: Three devices, 100 cycles

**Claim (verbatim).** "Device-to-device reproducibility was confirmed on three independent nanoring devices, and the rectification remains stable over at least 100 cycles (Figures S3 and S4)." (Sec. 2, p. 5)

**Internal evidence.** Every main-text figure shows one ring device.

**Literature.** Device-to-device variation of the effect can be large in NbN bridges [C-008].

**Alternatives.** None assessed.

**Standard practice.** P-9.

**Strongest reading.** One device is shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5 (Figs. S3, S4 not supplied)
- **Would settle it:** Figs. S3 and S4, with η(B) for all three devices.
- **Summary:** Neither the other devices nor the cycling data were available.

## Group C summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
