# Phase 3: group C, Device and fabrication

### C-01: 500 um delay line

**Check.** Centre separation read from the Fig. 4a image is about 0.57 mm (+/-15 %, set by the scale bar).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Fig. 4a shows two transducers about 0.57 mm apart, consistent within reading error.

### C-02: Aperture of 640 um

**Claim (verbatim).** "The nanowire aperture is fabricated with a length of 640 µm based on an effective permittivity" (Sec. IV)

**Internal evidence.** In the SEM of Fig. 4a each transducer (the red-boxed rectangle and its partner) is about 78 x 18 pixels of the embedded image, with 1 mm near 250 pixels: 0.31 mm x 0.07 mm (+/-15 %). Neither side is 0.64 mm. The same scale puts the centre separation at 0.57 mm against a stated 0.50 mm.

**Literature.** Not applicable.

**Alternatives.** The visible rectangle may not be the whole meander (for example two sections, or parts not resolved at this magnification); nothing in the paper says so. Orientation is a further open point: Fig. 4b shows legs about 40 degrees above horizontal, and the long sides in Fig. 4a lie about 37 degrees below it. If the panels share scan orientation, the legs run along the short side (about 0.07 mm), roughly along the line joining the transducers, which would launch waves across the delay line. The paper does not state the relative orientation, so no verdict rests on this.

**Standard practice.** A dimensioned layout.

**Strongest reading.** The delay line has transducers a few hundred micrometres across.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** A dimensioned mask drawing with leg length, width, pitch and count.
- **Summary:** The transducers in Fig. 4a measure about 0.31 mm in their long dimension.

### C-03: Superconducting at DC

**Check.** Both traces are at zero voltage to beyond 10 µA and switch near 18 µA.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** Fig. 4c shows zero voltage and hysteretic switching for both wires.

### C-04: Tapers match and raise SNR

**Claim (verbatim).** "These tapers match the high characteristic impedance of the nanowire meander to 50 Ω, significantly increasing the signal-to-noise ratio (SNR) of the devices [28], and are numerically verified in Sonnet RF simulations." (Sec. IV)

**Internal evidence.** No taper simulation, impedance value or comparison is given.

**Literature.** [28] reports higher output voltage from a tapered SNSPD than from an untapered one [C-003]; [27] uses Klopfenstein tapers on a nanowire line [C-002]. Neither concerns this device.

**Alternatives.** Reflections at an imperfect taper would add ripple and echoes (see E-03).

**Standard practice.** Simulated S-parameters of the taper.

**Strongest reading.** Tapers of a standard type are included.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-002; paper: Sec. IV
- **Would settle it:** Show the simulated taper response.
- **Summary:** Neither the Sonnet results nor an untapered comparison is shown.

### C-05: Kinetic inductance value

**Check.** L = hbar Rs/(pi Delta) with Delta = 1.76 k Tc gives 56 pH/sq; the larger gap ratio of NbN lowers it to about 50, an unstated temperature or gap choice could give 63. The order and size agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II.B
- **Summary:** Agrees with a Mattis-Bardeen estimate.

### C-06: Single-mask fabrication

**Check.** Sec. IV describes one lithography and one etch.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV
- **Summary:** The described process has one patterning step.

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
