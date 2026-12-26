# Phase 3: Group A, Device, link and prior work

### A-01: Links built

**Check.** Fig. 1 shows the packages, the push-on (CSMP) connector joint and four installed cables, and Fig. 2 shows that one link carries an excitation. "Demountable" here describes the mechanical design; performance after disconnecting is a separate question, judged in E-01. Only one of the four links has data.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c-e; p.2
- **Summary:** Push-on connectors and one operating cable link between two 60-qubit chip packages are shown.

### A-02: Each cable reconnectable by hand

**Claim (verbatim).** "Each 52.5 cm cable can be disconnected and reconnected by hand." (Introduction, p.1)

**Internal evidence.** The connectors are push-on parts (p.2), so mechanical removal is plausible. Neither the text nor the SM reports a single disconnect and reconnect, or any channel parameter before and after.

**Literature.** A prior detachable-cable study reports 13 mounting cycles across five samples, calls its mount reliable, and also finds a wide spread of parameters between cycles [C-003], so reconnection is not automatically neutral.

**Alternatives.** Not applicable.

**Standard practice.** Remount cycles with bus T1 and coupling after each (P-12).

**Strongest reading.** The joint is mechanically a push-on connector that can be taken apart.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; p.2; no remount data in text or SM; C-003
- **Would settle it:** Bus T1, FSR and transfer efficiency over several disconnect and reconnect cycles.
- **Summary:** The push-on design makes hand removal plausible; no reconnection was measured or reported.

### A-03: Normal metal makes the channel lossy

**Claim (verbatim).** "The joints in this implementation contain normal-metal components, making the channel lossy." (Abstract)

**Internal evidence.** The joint contains normal metal (Fig. 1d) and T1,bus = 140 ns (Fig. 2i), Q about 3.6e3. The body says only "possibly because of the normal-metal joints" (p.3); the abstract and conclusion state the cause without that hedge. No all-superconducting joint, cable-only measurement or loss budget is given.

**Literature.** An earlier NbTi link with direct wire bonds reports T1 = 473 ns [C-004], consistent with this joint being worse, but it differs in cable, chip and frequency.

**Alternatives.** Dielectric loss in the PCB and silver-filled epoxy, loss at the wire bonds (which sit on the chip-PCB path), the cable itself, or cable superconductivity spoiled by trapped flux. Nothing in the paper excludes these.

**Standard practice.** A control joint or a participation-based loss estimate (P-4).

**Strongest reading.** The link, whose joints include normal metal, has a bus lifetime of 140 ns; the normal metal is a likely but untested main source.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; p.3; C-004
- **Would settle it:** Repeat with superconducting PCB and connector metal, or measure the same cable and joints separately (several lengths or modes) to split the loss.
- **Summary:** The channel is lossy, but no measurement isolates the normal-metal parts as the cause.

### A-04: Multiqubit demountable links not previously shown

**Check.** The two cited demountable links connect single-qubit modules [C-003, C-005], as does an earlier demountable cavity bus [C-002]. The independent 120-qubit work did not remate a connection [C-006]. A limited search found no counterexample; this is not an exhaustive search.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-002; C-003; C-005; C-006
- **Summary:** No counterexample found in a limited search; the footnoted IBM work did not remate any connection.

### A-05: Prior demountable benchmarks

**Check.** The preprint of [11] reports a 73 mm cable with 99%-level SWAP efficiency [C-003]; the preprint of [12] reports a 13.5 cm cable, Q = 1.7e6 and 98.2% state transfer [C-005]. The journal versions were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003; C-005
- **Summary:** Both preprints report the quoted lengths and figures.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
