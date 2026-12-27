# Group D: Proposed computing devices

### D-01: The truth table follows only if I0 exceeds the critical current; at I0 equal to it, mixed inputs sit on threshold.

**Claim (verbatim).** "the half adder outputs Carry of “1” and Sum of “0” for A = B = “1” and Carry of “0” and Sum of “0” for A = B = “0”. Otherwise, it outputs Carry of “0” and Sum of “1”." (p. 4; Fig. 5a)

**Internal evidence.** With A, B = I0 or -(1+η)I0 the mixed sum is -ηI0. With η defined as the ratio of the smaller to the larger critical current, and I0 equal to "a switching current", -ηI0 is exactly the downward threshold: no margin. I0 must be set above the upward threshold. The XOR also needs input A to set the magnet before B writes.

**Strongest reading.** The logic is right for an overdriven I0 and ideal components.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 5a
- **Would settle it:** A stated operating window for I0 and the magnet threshold.
- **Summary:** The truth table follows only if I0 exceeds the critical current; at I0 equal to it, mixed inputs sit on threshold.

### D-02: Only a gate netlist is given; no means turns one stage's magnetization into the next stage's bipolar current.

**Claim (verbatim).** "we first propose a three-input full adder design by cascading two half adders (Fig. 5a) and one OR gate following the conventional three-level five-gate architecture." (p. 4; Fig. 5b)

**Internal evidence.** Fig. 5b is a logic diagram of the textbook architecture. Each gate's output is a junction resistance, while each input must be a current of I0 or -(1+η)I0; no conversion circuit is described. [36] is cited for feasibility of cascading [C-012].

**Literature.** The abstract of [36] reports a crossbar array for analogue multiply-accumulate with CMOS readout; it describes no gate output driving a next gate [C-012].

**Strongest reading.** A logical decomposition that could be built given sense amplifiers and drivers. The sentence claims only a proposed design following the conventional architecture (p. 4), so the missing interface calls for a caveat; the compactness and scalability claims are judged at D-05.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Would settle it:** A circuit with the interface stage, or a simulation of it.
- **Summary:** Only a gate netlist is given; no means turns one stage's magnetization into the next stage's bipolar current.

### D-03: The selector and the Sum and Carry devices require different current values on the same A and B lines.

**Claim (verbatim).** "we further propose a simplified two-level three-device full adder architecture." (p. 4; Fig. 5c)

**Internal evidence.** Carry: all eight rows follow for I0 above threshold, but the rows with two ones give a sum of exactly I0. Sum: follows if the selector outputs C when A = B = 0 is false (and NOT C when A or B), up to a magnet polarity that is a free design choice. But Fig. 5c wires input A and input B to the selector and to the Sum and Carry devices, while Fig. 5c's table sets A, B to I0 / -(1+η)I0 and Fig. 5d's to (1+η)I0 / -I0. One line cannot carry both. Reversing the wiring turns OR into NAND, so it does not repair this. The design needs re-encoding drivers, which the "three-device" count omits.

**Strongest reading.** The Boolean decomposition is valid if each device has its own correctly encoded current source.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c, 5d, p. 5
- **Would settle it:** A schematic with drivers, or one encoding under which all three devices work.
- **Summary:** The selector and the Sum and Carry devices require different current values on the same A and B lines.

### D-04: Needs the magnet to switch below ηI0, a tighter condition than the stated one of below I0.

**Claim (verbatim).** "The selector functions as a NOT gate for A=B=“0” and as a Transfer gate otherwise." (p. 5; Fig. 5d)

**Internal evidence.** With A, B = (1+η)I0 or -I0, mixed inputs give a magnet-channel current of only +ηI0. The paper requires the magnet to switch below I0 (p. 4); it must switch below ηI0 (about 0.4 I0 for the measured 1.2/3.1). With that, the channel logic with C follows from Fig. 1c.

**Strongest reading.** Correct with a magnet threshold below ηI0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d, p. 4
- **Would settle it:** State the tighter condition.
- **Summary:** Needs the magnet to switch below ηI0, a tighter condition than the stated one of below I0.

### D-05: Compactness and scalability are not shown; the designs are unbuilt and lack interfaces.

**Claim (verbatim).** "These compact and scalable computing devices are enabled by the chirally asymmetric spin-orbit torque switching of a Ta/FeCoB bilayer" (abstract)

**Internal evidence.** Fig. 5 is schematic. No device with two or three coupled elements, no on-chip magnet, no junction and no simulation is presented. The area and count of drivers, sense stages and magnet lines are not given. See D-02, D-03.

**Strongest reading.** Schematic designs that use the field-reversible switching of the measured bilayer.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5, p. 4
- **Would settle it:** A circuit-level simulation with peripherals, giving area and energy.
- **Summary:** Compactness and scalability are not shown; the designs are unbuilt and lack interfaces.

### D-06: The sources show low in-plane junction currents, but not relative to this logic device's I0.

**Claim (verbatim).** "the in-plane magnet is supposed to have a switching current of less than I0, which is usually the case as indicated by previous in-plane SOT-MTJ experiments [32,35]" (p. 4)

**Internal evidence.** The comparison depends on channel width, material and pulse width of both elements.

**Literature.** [32] measured about 75 µA dc switching in an in-plane junction [C-005]; [35] reports 73 µA [C-008]. Neither compares with a perpendicular logic bit of matched geometry.

**Strongest reading.** In-plane junctions with low switching currents exist.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-008
- **Would settle it:** A matched-geometry estimate of both thresholds, including D-04's tighter bound.
- **Summary:** The sources show low in-plane junction currents, but not relative to this logic device's I0.

### D-07: The devices are proposed, but priority is not established: an earlier current-driven spin-torque full-adder proposal exists.

**Claim (verbatim).** "We also propose the first initialization-free, all-electrical spin-based cascading computing devices, including a half adder, a three-level full adder, a two-level full adder, and a Transfer/NOT selector." (abstract)

**Internal evidence.** The proposal of the listed schematics is shown (subject to D-02 to D-04). The word "first" rests on the nine-row table of Fig. 5e, which covers one paper group's selection and no literature search.

**Literature.** A spin torque majority gate full adder, driven by input voltage polarities and concatenated without spin-to-electrical conversion, was proposed and simulated in 2012 [C-006]. Its paper does not use the words initialization-free; that a majority of bipolar inputs sets the state without preset is my reading. [26] built a two-device full adder that uses an initializing current [C-003].

**Strongest reading.** These particular SOT-logic designs are proposed; "first" is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-006; C-003
- **Would settle it:** A stated comparison with earlier all-electrical spin adder proposals.
- **Summary:** The devices are proposed, but priority is not established: an earlier current-driven spin-torque full-adder proposal exists.

## Group D summary

- Verdicts: 0 Supported, 7 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05
- Registry changes made in this phase: none
