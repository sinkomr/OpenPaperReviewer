# Phase 3: Group A, Technique and samples

### A-01: The programmed current-vector angle can be set in

**Claim (verbatim).** "we developed a vector-current pulsed-transport method with an angular resolution of Δϕ ∼ 0.1°" (Results p. 3)

**Internal evidence.** v1 Methods 3 describes two current sources and states that the direction "can be rotated over 0–360° with an angular resolution of approximately 0.1°". No data at sub-degree steps are shown: α and Ic use 36 directions (10°), A1 uses 60 (v1 ED Fig. 8a).

**Literature.** The angle-resolved method is cited to earlier work [27], not opened.

**Alternatives.** The 0.1° is the ratio of two programmed source currents. It is not the accuracy of the local current direction, which depends on contact and device geometry (see C-03).

**Standard practice.** P-11 is not met: no current-distribution simulation or calibration device.

**Strongest reading.** The nominal vector of the two source currents can be set to about 0.1°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; v1 Methods 3
- **Would settle it:** A current-flow simulation of the patterned device, or a calibration on an isotropic superconducting film.
- **Summary:** The programmed current-vector angle can be set in 0.1° steps; spatial angular resolution of the current in the sample is not shown, and the data use 10° or 6° steps.

### A-02: The sum of the two source currents rotates, but a single uniform

**Claim (verbatim).** "By independently tuning the amplitudes of these two orthogonal pulses, the direction of J(ϕ) can be continuously rotated from 0 to 360°." (Results p. 3)

**Internal evidence.** v1 ED Fig. 1 shows one current entering through each of two orthogonal lead pairs into a disc (radius 10 µm, leads 10 µm wide). In a linear, uniform medium the field in the central region superposes. The lead currents remain I0 sinϕ and I0 cosϕ, each confined to its own leads.

**Literature.** No source opened establishes uniformity for nonlinear response.

**Alternatives.** In the nonlinear (V ∝ I^α) and switching regimes superposition fails, and the first element to reach a threshold can be a lead or a lead mouth, not the disc centre. Nothing in the paper excludes this.

**Standard practice.** P-11 asks for a current map at each ϕ; none is given.

**Strongest reading.** In the linear regime the two-source method rotates the average field direction in the central region. In the nonlinear regime the response is that of the whole device to two lead currents.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; v1 Methods 3; v1 ED Fig. 1
- **Would settle it:** Finite-element current maps with the measured nonlinear I–V as constitutive law; or repeat with the current injected through the diagonal contact pairs.
- **Summary:** The sum of the two source currents rotates, but a single uniform current density J(ϕ) is not established; lead currents are I0 sinϕ and I0 cosϕ, which matters for nonlinear and switching measurements.

### A-03: Pulsing at

**Check.** v1 gives 50 µs pulses at 1 s period. Kunchur [C-001] notes that phonons cross a film–substrate interface in nanoseconds and heat diffuses in the substrate in microseconds, so a 50 µs pulse limits accumulation but the within-pulse rise must be judged from the V(t) shape, which is not shown. The claim as worded ("helping") holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: v1 Methods 3; C-001
- **Summary:** Pulsing at 0.005 % duty cycle limits pulse-to-pulse accumulation; it does not by itself show the within-pulse temperature rise.

### A-04: No composition measurement is reported, and v1 Methods gives the

**Claim (verbatim).** "Fig. 2 | Twofold phase coherence and predominantly fourfold depairing in Sm0.75Ca0.05Eu0.20NiO2." (Fig. 2 title)

**Internal evidence.** The composition Sm0.75Ca0.05Eu0.20NiO2 appears in captions and text with no measurement of it. v1 Methods 1 states that the target and the precursor film are Sm0.61Ca0.05Eu0.34NiO₃. Either the film used has a different precursor, or one of the two values is wrong. v3 has no Methods at all.

**Literature.** Not applicable.

**Alternatives.** A second growth series with x = 0.20 that the Methods do not describe.

**Standard practice.** Composition is normally stated with how it was determined (P-8).

**Strongest reading.** The device is a Sm–Ca–Eu infinite-layer nickelate film.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; v1 Methods 1
- **Would settle it:** State the precursor composition for this device and a composition measurement.
- **Summary:** No composition measurement is reported, and v1 Methods gives the precursor as Eu 0.34, not 0.20.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
