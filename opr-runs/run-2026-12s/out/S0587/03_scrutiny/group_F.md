# Group F

### F-01: Current vector selects polarity and band

**Check.** Fig. 4b,c show about two dozen repeatable switching cycles at 650 and 850 µA between 90° and 180° at 2 K, zero field, consistent with Fig. 2c. The output is the projection computed from two voltmeters; the polarity at φ+π follows from the definition (C-04). One device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a-c
- **Summary:** Repeatable switching is shown in one device.

### F-02: One node could replace a switching network

**Claim (verbatim).** "our concept could allow a single anisotropic rectifying node to select different branches, potentially replacing much of the switching network with one device" (II.D)

**Internal evidence.** Fig. 4d is a drawing. The measured output is a voltage projected in software from two voltmeters on a disc; no signal is routed to separate branches, and no isolation, load, speed or fan-out is measured.

**Literature.** Ref. [48] demonstrates a 1-to-8 superconducting demultiplexer with a measured on/off ratio [C-012] (abstract); this paper has no comparable measurement.

**Alternatives.** Not applicable.

**Standard practice.** A demonstration of at least two physical output branches with crosstalk figures.

**Strongest reading.** The sign and presence of the rectified voltage depend on drive direction and amplitude. II.D calls this a "conceptual device design", Sec. III a proposal, and Sec. IV claims only a rectifier, so a caveat suffices.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d, II.D
- **Would settle it:** A two-branch circuit with measured on/off ratio.
- **Summary:** No demultiplexing is demonstrated; the idea is a proposal.

### F-03: Higher-temperature operation

**Check.** Fig. 1e shows rectification up to 20 K at φ = 0°. The wording is conditional.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e
- **Summary:** A conditional statement consistent with Fig. 1e.

## Group F summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
