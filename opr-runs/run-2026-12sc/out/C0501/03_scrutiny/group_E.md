# Phase 3: Group E, Universality and outlook

### E-01: A universal logic circuit is introduced as a building block

**Claim (verbatim).** "Here we introduce a universal logic circuit that can be a promising superconducting building block of classical hybrid supercomputers." (Abstract)

**Internal evidence.** A three-wire layout is built and two wires are used for four gates. Gates differ in wiring, bias, DC gate offsets (8-58 V) and, for NOT, an external resistor. Outputs (0.16-1.72 V) cannot supply the next gate's 5 V step plus offset.

**Literature.** Without level compatibility GCS logic cannot fan out [C-002].

**Alternatives.** -

**Standard practice.** Cascade two gates (P-12).

**Strongest reading.** A reconfigurable test circuit that performs single logic operations at 4 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, SI Tables 5-9; C-002
- **Would settle it:** Two cascaded gates at one common bias and level set.
- **Summary:** Single gates shown; no cascadability, so 'building block' is not yet demonstrated.

### E-02: Functionally complete set demonstrated

**Claim (verbatim).** "We demonstrate a functionally complete set of logic gates by realising the AND, OR, NOT and COPY gates." (Abstract)

**Internal evidence.** Four truth tables appear in the traces. Each needs its own working point, NOT needs a 1 kOhm resistor, and operation is latching, with a bias reset that the text states and the figures do not show (D-02 to D-05). Functional completeness as a circuit property needs composing gates, which is not done.

**Literature.** nTron logic built these four gates and then composed a half adder [C-001].

**Alternatives.** Reset-driven falling edges.

**Standard practice.** Composition of gates.

**Defence pass.** AND, OR and NOT are a complete set on paper, each was realised, and the reset is stated (Sec. 3B). The reset alone would be Minor. The set cannot be composed from these outputs, so the headline claim holds only for separate gates: Major.

**Strongest reading.** AND, OR, NOT and COPY truth tables, one at a time, in clocked latching operation; the set is logically complete on paper.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3, Sec. 3B; C-005
- **Would settle it:** Show a composed function such as NAND from AND and NOT.
- **Summary:** Four truth tables shown individually with unreported reset timing and incompatible levels.

### E-03: All gates and half adder with at most three wires

**Claim (verbatim).** "Our device enables the realization of all classical logic gates and the half-adder combinational logic circuit using at most three nanowires, each uniquely configured with two side-gate electrodes." (Abstract)

**Internal evidence.** NOR, NAND, XOR and the half adder are not measured; only two of three wires were ever used. SFig. 6 is calculated, with resistances, critical current and resistor unlike the device (E-04). The schemes also need external resistors.

**Literature.** -

**Alternatives.** The real device's unequal wires and gate thresholds (9, 30, 59 V) may not allow the shared-input wiring drawn in SFig. 5c,d.

**Standard practice.** Measure the circuits, or calculate with measured parameters and margins.

**Strongest reading.** AND, OR, NOT, COPY measured; other functions proposed as circuit schemes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3C, SI pp. 7-9
- **Would settle it:** Measure the half adder on the three-wire device.
- **Summary:** Only four single gates measured; the rest are schemes calculated for other parameters.

### E-04: Calculated outputs for NOR, NAND, XOR, half adder

**Claim (verbatim).** "We also present calculated input-output curves for the different circuits." (SI p. 7, SFig. 6)

**Internal evidence.** With a resistor network and a 43 uA bias I recover NOR 8.2/1.8 mV, NAND 4.2/1.5 mV and carry 0.11 V. The bias current and gate model are not stated. Parameters (R = 15 and 4 kOhm, r = 200 Ohm, Ic = 43 uA) differ from the device (5.86 and 3.69 kOhm, 1 kOhm, 252-332 uA). Outputs are mostly millivolts with low levels up to 1.8 mV.

**Literature.** -

**Alternatives.** -

**Standard practice.** State bias and model; use measured parameters.

**Strongest reading.** The schemes give the intended truth tables for an idealised parameter set with a threshold read-out.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI pp. 7-9; paper: SI Table 2
- **Would settle it:** Recalculate with Table 2 values, retrapping included.
- **Summary:** Reproducible arithmetic, but for parameters unlike the measured device.

### E-05: Ring oscillator can be built

**Claim (verbatim).** "Since the ring oscillator can be built with 2n + 1 NOT gates, the Y-junction configuration can satisfy this condition with n=1." (SI p. 8)

**Internal evidence.** Oscillation needs gain of at least one per stage. The measured NOT gives a 0.16 V swing for a 5 V input step, a gain of about 0.03; no calculation or measurement of the oscillator is given. Bias resets would also be needed.

**Literature.** Gain is what the nTron provides [C-001].

**Alternatives.** -

**Standard practice.** Gain above unity or a simulation.

**Strongest reading.** A wiring diagram.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Table 8, Fig. 3g
- **Would settle it:** Simulate with measured transfer curves.
- **Summary:** Measured NOT gain is far below one.

### E-06: Same functionality with three wires as many devices elsewhere

**Claim (verbatim).** "the same functionality in our approach is implemented using only three superconducting NWs, highlighting the architectural efficiency of the proposed platform." (Sec. 1, p. 2)

**Internal evidence.** The half adder was not built; schemes also use external resistors and rewiring.

**Literature.** McCaughan and Berggren measured a half adder from several nTrons with gain and pipelining [C-001].

**Alternatives.** -

**Standard practice.** Compare measured circuits at equal function (cascadable output).

**Strongest reading.** Proposed schemes use three wires plus resistors.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: SI pp. 7-9
- **Would settle it:** A measured half adder.
- **Summary:** Compares a proposed circuit with a measured one.

### E-07: Gates are switched by choosing connections

**Claim (verbatim).** "It is also important that one can easily switch between different logic gates by choosing the appropriate connections." (Sec. 4, p. 5)

**Internal evidence.** Connections are not enough: each gate also has its own bias current and gate offsets, and NOT needs a shunt resistor.

**Literature.** -

**Alternatives.** -

**Standard practice.** -

**Strongest reading.** Reconfiguration by rewiring plus re-tuning bias and offsets.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Tables 5-9
- **Would settle it:** State the tuning needed.
- **Summary:** Also needs re-tuned bias, offsets and sometimes a resistor.

### E-08: Layout, scalability and speed make it a candidate

**Claim (verbatim).** "The general layout and scalability of our device, combined with recent experiments demonstrating fast switching and small voltage signals, make it a functional candidate in superconducting electronics." (Abstract)

**Internal evidence.** Traces are on a seconds scale with 0.1 s sampling; no speed is measured. Scaling is not tested, and gate onsets vary from 9 to 59 V among three nominally similar gates.

**Literature.** [26] reports ns switching of an Al/InAs nanowire switch with small gate pulses under its own conditions [C-003]; it does not transfer to long NbTiN wires with strong self-heating.

**Alternatives.** -

**Standard practice.** Timing and yield on this device.

**Strongest reading.** DC gate-controlled logic at 4 K; speed shown only in a different device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, SI Table 3; C-003
- **Would settle it:** Pulsed measurement of switching and reset times on these wires.
- **Summary:** Speed is borrowed from a different device and scalability is untested.

### E-09: Dissipationless operation and scalable architecture

**Claim (verbatim).** "The superconducting state allows dissipationless operation, whereas the control via gate electrodes suggests a scalable architecture." (Sec. 4, p. 5)

**Internal evidence.** Gates are held at 8-58 V with leakage visible at the working voltages (tenths of nA and above, i.e. roughly 1-100 nW per gate), bias flows through 200 kOhm, and a normal output dissipates about 0.1 mW or more (e.g. 210 uA times 0.86 V = 0.18 mW).

**Literature.** -

**Alternatives.** -

**Standard practice.** Power budget (P-14).

**Strongest reading.** The wire itself dissipates nothing while superconducting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b, SFig. 2, SI Tables 5-9
- **Would settle it:** Static and switching power per gate.
- **Summary:** Gate leakage and normal-state power make the circuit's operation dissipative.

## Group E summary

- Verdicts: 0 Supported, 7 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
