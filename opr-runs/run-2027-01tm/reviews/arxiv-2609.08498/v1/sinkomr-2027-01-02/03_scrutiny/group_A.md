# Group A: Instrument and coil

### A-01: Coil field and FEA

**Check.** Fig. 1(d) shows Hall data on the FEA line. A loop-sum Biot-Savart calculation from Table I gives 10.6 mT at 0.2 A and 7.8 mT at z = 1.35 mm if the sample sits 3.0 mm above the coil centre, matching Fig. 1(d,e). The paper does not state that height, which the focal fields depend on (see B-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d,e), Table I
- **Summary:** Hall data and FEA agree, and a Biot-Savart calculation from Table I reproduces them.

### A-02: Quoted resolution

**Claim (verbatim).** "We achieve an energy and momentum resolution of 1 meV and 0.001 Å−1." (Sec. II)

**Internal evidence.** No resolution measurement, definition (FWHM or other) or conditions are shown.

**Literature.** No reference is given.

**Alternatives.** The shown zero-field widths of 0.8° to 1.1° (about 0.009 to 0.013 Å−1, taking E = 1.7 eV and θ = 11°) are linewidths of this sample and its preparation, so they neither confirm nor refute the figure.

**Standard practice.** A gold-edge fit and a sharp-feature angular test are usual (P-5).

**Strongest reading.** The instrument may well reach these values; the paper does not show it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Would settle it:** A gold Fermi-edge fit and an angular-resolution test under the conditions used.
- **Summary:** No calibration data or definition is given; the narrowest momentum widths shown are about 0.009 Å−1 and are not instrument-limited tests.

### A-03: Spot size

**Check.** No measurement or convention (FWHM, 1/e²) for the 20 µm is given. Fig. 4(a) shows Δk proportional to spot size, so the convention changes the simulated broadening by the same factor.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Would settle it:** A knife-edge scan of the spot at the sample position.
- **Summary:** The spot is not characterised (no knife-edge or image, no width convention), although the broadening model scales linearly with it.

### A-04: Residual field neglected

**Check.** Recomputed Bz(35 mm)/Bz(sample) = 0.33%, consistent with 99.6%. The remaining roughly 35 µT is not small by shielding standards, but its estimated extra image rotation (about 1° at 10 mT) is small against the 50° to 355° rotations corrected. Its effect inside the lens is not modelled.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(e)
- **Summary:** A Biot-Savart check gives 0.33% of the sample field remaining at 35 mm; the neglected rotation is of order a degree.

### A-05: Heating

**Check.** I²R = 0.2² × 2.5 = 0.10 W, using the 0.2 A of Fig. 1(e). The 4 K rise is reported without a data trace, which is enough for a routine instrument statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Summary:** The 0.1 W figure follows from 0.2 A and 2.5 Ω; the temperature rise is a plausible reported reading.

## Group A summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
