# Phase 3: Group A: Device, set-up and detection

### A-01: Material and thickness

**Check.** Standard hydrothermal tellurene on SiO2/Si, consistent with the growth literature [C-003]. No thickness measurement is shown for this flake; no later claim depends on the exact value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II; C-003
- **Summary:** Routine preparation statement consistent with cited growth work.

### A-02: Charge neutrality point

**Check.** Fig. 1c, enlarged, has its resistance maximum at U ≈ -3 ± 1 V. Only one two-point curve is shown although the text says 'devices'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** The resistance maximum is where stated.

### A-03: Carrier density at ±20 V

**Check.** n = ε0·3.9·20 V/(90 nm·e) = 4.8×10¹² cm⁻² (calculation). The back-gate capacitor model reproduces the value; interface charge and hysteresis are not addressed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Summary:** Recomputed from the oxide capacitance: 4.8e12 cm^-2.

### A-04: Mobilities

**Claim (verbatim).** "and the mobility µ is about 520 and 200 cm2 /Vs for holes and electrons, respectively." (Sec. II, p. 3)

**Internal evidence.** No extraction method, geometry or uncertainty is given. From Fig. 1c the two-point resistance is about 13 kΩ at both U = ±23 V (± 3 kΩ), while a 520:200 mobility ratio at equal density would give a ratio of 2.6 between the two sides; contacts and the grating region could account for the difference (speculation).

**Literature.** Values of this order appear in tellurene work; none of the cited sources can establish them for this flake.

**Alternatives.** Contact resistance in a two-point measurement; non-uniform density under the metal stripes.

**Standard practice.** Field-effect mobility with its formula and contact correction (P-2). The claim matters because τ, r (Eq. 13) and the electron-hole balance use it.

**Strongest reading.** The authors quote mobilities of a few hundred cm²/Vs; their derivation is not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, Sec. II
- **Would settle it:** The transfer curve analysis used, ideally four-terminal, with uncertainties.
- **Summary:** No method or data for the mobility values is shown.

### A-05: Power on the device

**Claim (verbatim).** "we obtain that the power irradiating the sample Ps = P ×(Sdevice /Sspot ) ≈ 0.5(2.7) W" (Sec. II, p. 3)

**Internal evidence.** Recomputed: S = 46 µm × 23 µm = 1.06×10⁻⁵ cm²; spots 0.5 and 0.38 cm give Ps = 0.54 W and 2.80 W. The arithmetic agrees. The printed area unit 'cm⁻²' should be cm². 'Spot diameter' is not defined (1/e², FWHM or aperture) and no power or beam-profile calibration is described.

**Literature.** The authors' related work [C-001] states its beam profile and diameter convention.

**Alternatives.** For a Gaussian beam with the diameter read as FWHM, the central intensity is 0.69 of P/(πd²/4), a 30 % shift (calculation).

**Standard practice.** Measured beam profile and pulse energy with uncertainty (P-3).

**Strongest reading.** Ps is about 0.5 W and 3 W to within a factor set by the beam-profile convention and calibration.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II; C-001
- **Would settle it:** Beam profile, diameter definition and power-meter uncertainty.
- **Summary:** Arithmetic is right; the beam convention, calibration and uncertainty are not given.

### A-06: Detection chain

**Claim (verbatim).** "The induced photocurrents were detected as a voltage drop across load resistors RL = 50 Ohm. The signals were recorded using digital oscilloscopes." (Sec. II, p. 3)

**Internal evidence.** At 240 nA/W and Ps = 0.54 W, J = 130 nA and J·RL = 6.5 µV; the point scatter in Fig. 2 (about 30 nA/W) corresponds to about 1 µV (calculation). Resolving this with single 100 ns pulses at 1 Hz needs amplification and probably averaging; neither amplifier gain, bandwidth nor pulses per point is stated.

**Literature.** No reference is cited.

**Alternatives.** Pickup from the pulsed laser, if it did not depend on the λ/4 angle, would only add an offset to J0.

**Standard practice.** Amplifier, bandwidth, averaging and the gain calibration that turns volts into nA (P-6).

**Strongest reading.** A voltage across 50 Ω was digitized; the chain behind the quoted nA/W is not described.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, Fig. 2
- **Would settle it:** The detection chain with gain, bandwidth and averaging.
- **Summary:** Microvolt signals need an amplifier and averaging that are not described.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
