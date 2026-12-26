# Group A: Devices and methods

### A-01: Design values

**Check.** Device 1 measures 0.522 mA at zero flux (Fig. 1d). Device 2 reads 0.525 mA in Fig. 4a, a 0.6% difference within ordinary spread.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Summary:** Design values; Device 1 measures 522 µA.

### A-02: Modulation depth

**Check.** A symmetric two-junction model with beta_L = 2 L I0/Φ0 = 2.30 (I0 = 261 µA), solved in this review, gives 522 µA at Φ = 0 and 379.0 µA at Φ = 0.5 Φ0: a depth of 27.4%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Recomputed two-junction model gives 379.0 µA.

### A-03: Background field

**Check.** Φ0/(45 µm)² = 2.07e-15 Wb / 2.03e-9 m² = 1.02 µT, so the two forms agree. Fig. 2c shows no vortex. The field measurement itself is not described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Summary:** Unit conversion checks; zero-field image is flux-free.

### A-04: Registration

**Claim (verbatim).** "the susceptometry scan resolves the multilayer superconducting geometry of the device and is in good agreement with the optical image, allowing us to precisely correlate coordinates from the magnetometry data with the actual on-chip location." (Sec. III, pp. 2-3)

**Internal evidence.** Fig. 1c reproduces the bias line, resistors and fill squares of Fig. 1a.

**Alternatives.** The point spread function stretches features along one axis (stated in Sec. III) and no overlay residual or scan-height offset is given.

**Strongest reading.** Positions can be matched to the layout at roughly the micrometre-to-several-micrometre level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Would settle it:** An overlay with fiducials and a stated registration uncertainty.
- **Summary:** Agreement is visible; registration accuracy is not given.

### A-05: Same cooldown

**Claim (verbatim).** "During the same cooldown, and without disturbing the circuit, we measure the circuit performance to directly correlate this with the vortex location." (Abstract)

**Check.** Sec. III states that the IV curve is taken at base temperature and the images immediately after; each image in Figs. 2 and 4 carries its own Ic. "Without disturbing" is read as no thermal cycle between the two.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III; Fig. 2
- **Summary:** IV then imaging in one cooldown; values are paired per image.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
