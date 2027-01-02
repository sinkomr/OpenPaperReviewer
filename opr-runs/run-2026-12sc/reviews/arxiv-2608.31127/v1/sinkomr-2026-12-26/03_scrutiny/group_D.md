# Phase 3: Group D, Conversion efficiency

### D-01: Field enhancement factor β = 5.40

**Claim (verbatim).** "This corresponds to a local electric field enhancement factor of β = 5.40" (Observation, p. 4)

**Internal evidence.** √29.2 = 5.40. The factor 29.2 comes from matching baseline-subtracted data to an unsubtracted model. Referencing both and refitting over −4 to −2 dBm (V ∝ β²) gives β² = 86 ± 40 when the common baseline error is carried (121 if ignored); over −4 to −1.5 dBm, 59 ± 33. The paper's 29.2 is within about 1.4 standard errors, and no uncertainty is given.

**Literature.** No outside source is needed.

**Alternatives.** A free amplitude absorbs any error in carrier density, mass, screening or calibration.

**Standard practice.** Fit with identical processing and quote an uncertainty (P-2, P-4).

**Strongest reading.** β = 5.40 is compatible with the referenced data (p. 4, Fig. 2B) but poorly fixed by them: β² could be several times larger, moving the Fig. 2C crossing by several dB. The conversion D-03 divides Bc1 by the intensity at the suppression point (p. 6), so it is weakened, not overturned, by this alone.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2B, 2C and captions
- **Would settle it:** A refit with data and simulation on the same reference, with an uncertainty, or signed voltages needing no reference.
- **Summary:** The fit compares subtracted data with an unsubtracted model and has no uncertainty; consistent refits allow β² from near 29 to well above 100.

### D-02: Enhancement comes from geometry and contacts

**Claim (verbatim).** "This enhancement is primarily attributed to strong geometric field concentration effects inherent to high-aspect-ratio thin films (d = 300 nm, w = 18 mm) under a long-wavelength microwave drive (λ = 6 cm) [27]" (Observation, p. 4)

**Internal evidence.** No field map is shown. A full-wave simulation (HFSS is named) would already contain the film and pads, leaving no reason for an extra empirical factor, which the caption calls empirical.

**Literature.** [27] treats the static magnetization of a film in a perpendicular field; its abstract says nothing about microwave electric-field concentration (abstract only read) [C-005].

**Alternatives.** The factor may stand for errors elsewhere in the model, including omitted screening, which acts in the opposite direction.

**Standard practice.** Show the simulated in-film field.

**Strongest reading.** It is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 2 caption; C-005
- **Would settle it:** The simulation setup and in-film field map.
- **Summary:** No field calculation is shown and the cited work is about static magnetization.

### D-03: Effective conversion 1.75 T/(W cm⁻²)

**Claim (verbatim).** "The effective optomagnetic conversion reaches 1.75 T/(W cm−2 )" (Abstract; p. 6)

**Internal evidence.** The arithmetic holds: 10^(−0.125) mW = 0.750 mW, less 4.84 dB = 0.246 mW, times gain 67 over 4π(0.53 m)² = 0.468 µW/cm²; 0.82 µT / 0.468 µW/cm² = 1.75. Neither number is a measured magnetic field: 0.82 µT is an assumed theoretical Bc1 (no formula given), placed at the power where the signal is said to vanish. Screening is not addressed: for an infinite sheet with the stated λ, the film's kinetic impedance ωµ0λ²/d = 0.063 Ω reduces the tangential E to 3.4e-4 of the incident value and |E|² to 1.1e-7.

**Literature.** [16] notes Meissner screening of the induced moment [C-002]. [15] uses the field inside the superconductor [C-001].

**Alternatives.** Ambient field (E-02), a different cause of the change at −1 dBm, or no change at all.

**Standard practice.** A conversion coefficient needs a measured field or Hall calibration and an uncertainty budget.

**Strongest reading.** The ratio of an assumed Bc1 to the computed free-space intensity at −1.25 dBm is 1.75 T/(W cm⁻²).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 6; paper: Fig. 2C
- **Would settle it:** A direct measurement of the induced field (NV or SQUID magnetometry) versus incident intensity.
- **Summary:** No field was measured; the value divides an assumed threshold field by a free-space intensity.

### D-04: Intrinsic gyration coefficient 59.9 mT/(W/cm²)

**Claim (verbatim).** "Factoring out the local geometric intensity enhancement (β 2 = 29.2) isolates an intrinsic material gyration coefficient of γ(ω) = 59.9 mT/(W/cm2 )" (Vortex Breakdown, p. 6)

**Internal evidence.** 1.75/29.2 = 0.0599, correct. Both inputs fail (D-01, D-03). The same symbol γ is used in Eq. (2) for a coefficient with different units.

**Literature.** No outside source is needed.

**Alternatives.** Not applicable.

**Standard practice.** Compare with γ computed from Eq. (2) with stated ns and m*.

**Strongest reading.** It is a restatement of D-03 divided by a fitted factor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01, D-03
- **Basis:** paper: p. 6
- **Would settle it:** As for D-03.
- **Summary:** Quotient of two unestablished numbers.

### D-05: Exceeds optical benchmarks by orders of magnitude

**Claim (verbatim).** "surpassing optical benchmarks by several orders of magnitude." (Abstract; p. 6)

**Internal evidence.** No benchmark value or calculation is given.

**Literature.** [28] reports theory and numerical simulation of a gold nanoantenna; the abstract describes no measurement [C-006]. The paper calls such benchmarks 'observable under ultrafast, high-energy excitation'.

**Alternatives.** Other optical IFE measurements might give a ratio; none is quoted.

**Standard practice.** State the compared values, their frequency and how each was obtained.

**Strongest reading.** No comparison is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: p. 6; C-006
- **Would settle it:** A table of measured optical conversion values beside a measured microwave one.
- **Summary:** No numbers, a simulation as benchmark, and an unmeasured value being compared.

## Group D summary

- Verdicts: 0 Supported, 0 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
