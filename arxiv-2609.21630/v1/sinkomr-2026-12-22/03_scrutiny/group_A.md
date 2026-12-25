# Group A: Sensor, sample and acquisition

### A-01: VB- creation

**Claim (verbatim).** "VB⁻ centers were generated in a mechanically exfoliated hBN flake by 2.5 keV He+ irradiation with a fluence of 3×1014 cm-2." (Results, p. 3; Methods, p. 15)

**Check.** Routine. The PL band near 800 nm (Fig. 1c) and resonance near 3.48 GHz (Fig. 1d) match the defect identified in [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c, Methods
- **Summary:** Routine preparation; the PL band and ODMR resonance are consistent with VB-.

### A-02: Spin sensing retained

**Claim (verbatim).** "These measurements confirm that the transferred hBN flake retains its spin-sensing functionality after device integration" (Results, p. 4; Fig. 1d)

**Check.** Fig. 1d read at 3230 and 3755 MHz (±10) gives a half-splitting of 262 MHz; removing 63 MHz of zero-field splitting in quadrature gives 255 MHz, or 9.1 mT at 28 GHz/T, close to the stated 10 mT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d; C-004
- **Summary:** Zero-field and 10 mT spectra show the expected splitting.

### A-03: Sensor proximity

**Claim (verbatim).** "placing the sensing layer in close proximity to the magnetic structure." (Results, p. 4)

**Internal evidence.** No distance is stated in the main text. The paper reports "non-uniform contact between the transferred hBN flake and the underlying Py surface" (p. 6), and Fig. 3a shows a raised rim on a height scale of 383 nm.

**Alternatives.** A forward calculation (methods topic 4) with the paper's disk size and 0.51 T reaches the observed 11 mT only for a sensor about 300 nm above the Py; at 50 nm the same model gives about 26 mT after 300 nm blurring.

**Strongest reading.** The flake lies on the disk; how far the defects are from the Py is not established. "Close" is not testable without a number.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, p. 6, Fig. 3a
- **Would settle it:** Measured hBN thickness, orientation of the implanted face and AFM of the transferred stack.
- **Summary:** No standoff is given; the paper itself reports uneven contact over the disk.

### A-04: PL reduction

**Claim (verbatim).** "The reduced PL intensity observed over part of the disk is attributed to non-uniform contact between the transferred hBN flake and the underlying Py surface, most likely caused by trapped interfacial gas pockets." (Results, p. 6; Fig. 2b)

**Internal evidence.** Fig. 2b shows the PL pattern; nothing measures the contact.

**Alternatives.** Interference over the metal stack and distance-dependent quenching also change PL; no measurement separates them.

**Strongest reading.** PL varies over the disk and remains usable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** AFM of the transferred stack, or a PL lifetime comparison.
- **Summary:** Hedged explanation with no test against metal-induced quenching or interference.

### A-05: Fit procedure

**Claim (verbatim).** "each ODMR spectrum was fitted using a double-Lorentzian function with a linear background" (Results, p. 6, Eq. 1; Fig. 2c)

**Check.** Fig. 2c shows the fit following the data; the form is common for this defect [C-008]. Only one pixel is shown and no fit uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c; C-008
- **Summary:** Standard fit, shown on one pixel.

### A-06: Field sensitivity

**Claim (verbatim).** "The corresponding magnetic-field sensitivity, estimated from the ODMR linewidth, contrast, and photon count rate, is approximately 100 μT/√Hz" (Results, p. 6)

**Internal evidence.** From Fig. 2 one can estimate 0.77 × 140 MHz / (28 GHz/T × 0.045 × √(2×10⁵ s⁻¹)) ≈ 190 µT/√Hz; the inputs are read by eye, so agreement within a factor of two is all that can be said.

**Strongest reading.** Sensitivity of order 100-200 µT/√Hz, ample for mT fields.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** Section S5 with linewidth, contrast and count rate.
- **Summary:** Inputs are in missing material; the order of magnitude is plausible.

### A-07: Disk diameter

**Claim (verbatim).** "The AFM image shows that the fabricated disk has a diameter of approximately 4.2 μm, in good agreement with the designed value of 4.0 μm" (Results, p. 7; Fig. 3a)

**Internal evidence.** On the 2.0 µm scale bar, the outer outline of Fig. 3a spans about 5.0 µm (±0.1) and the inner plateau about 4.4 µm (±0.2). The raised crescent is part of the outline.

**Alternatives.** The quoted 4.2 µm may refer to the plateau or to the Py footprint with the crescent being a lift-off residue; the paper does not say.

**Strongest reading.** A disk of nominal 4 µm with a core footprint near 4.2-4.4 µm and a wide rim.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, b
- **Would settle it:** An AFM line profile showing where the 4.2 µm is taken.
- **Summary:** The outline including the rim measures about 5 µm on the scale bar.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-07
- Registry changes made in this phase: none
