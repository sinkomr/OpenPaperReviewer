# Group G: Framing and significance

### G-01: Altermagnet background

**Check.** Momentum-dependent splitting from rotation-connected sublattices is established theory [C-003]. Refs. 26-28 were not opened. Ref. 28 concerns RuO2, whose magnetic order is disputed by muon data [C-006]; the general statement does not depend on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** Spin-group theory supports the statement; the RuO2 example behind one cited work is disputed.

### G-02: Memristor reservoir background

**Check.** Du et al. show reservoir computing from the internal ionic dynamics of memristors [C-004]; refs. 42-45 were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** Ref. 41 demonstrates memristor reservoir computing using short-term memory.

### G-03: Ordering linked to transport

**Claim (verbatim).** "These stages establish a modular architecture that links collective pseudospin ordering to symmetry-programmable transport." (Sec. I)

**Internal evidence.** Sec. VII D: the maps 'were obtained from the memristive-state measurements described above' and 'transferred offline'. 2D ordering is simulated only (Fig. 3); experimental ordering is not shown in the main text (B-01). The maps in Fig. 5 are an ideal uniform pattern and an ideal checkerboard.

**Literature.** Not a literature question.

**Alternatives.** The paper states the offline transfer (Sec. VII D), which by itself would be a stated limitation; what is missing is any displayed measurement of the collective ordering that the link starts from (B-01). The same maps could be typed into the microcontroller without any memristive unit.

**Standard practice.** P-10.

**Strongest reading.** An encoder can turn a stored binary map and a rule into switch settings of a resistor lattice.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-01, D-05
- **Basis:** paper: Sec. VII D; Fig. 3; Fig. 5
- **Would settle it:** Run the coupled 6×6 network in hardware, read it, and feed that readout to the encoder.
- **Summary:** Binary maps were transferred offline to the microcontroller; no measured map is shown to come from collective dynamics.

### G-04: Modular route

**Claim (verbatim).** "this architecture provides a modular route from device dynamics to collective order, symmetry-dependent transport, and learning." (Abstract)

**Internal evidence.** Measured: one unit's loop (Fig. 2c), a separate resistor lattice (Figs. 4, 5). Simulated: domain walls, 2D selection and recovery, reservoir. Transfer between stages is offline (Sec. VII D). The abstract does label simulations as such.

**Literature.** Not a literature question.

**Alternatives.** The transport layer works independently of the memristive units.

**Standard practice.** P-9, P-10.

**Strongest reading.** A design concept in which separate modules, some built and some simulated, could be connected. "Modular route" does not by itself claim an end-to-end run, and the offline transfer and the simulations are stated; the claim is narrowed because links of the route are themselves not established (B-01, D-05, F-01).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-01, D-05, F-01
- **Basis:** paper: Sec. VI; Sec. VII D; Fig. 2; Fig. 6
- **Would settle it:** Measured coupled-unit ordering, a transport analogy worded to the built circuit and a calibrated reservoir model; an end-to-end hardware run would show the links together.
- **Summary:** A design with parts shown separately; experimental ordering, the magnetic transport analogy and the reservoir calibration that the route relies on are not established.

## Group G summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
