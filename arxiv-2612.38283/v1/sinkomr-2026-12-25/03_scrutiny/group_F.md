# Phase 3: Group F, Context and significance

### F-01: trapped flux degrades circuits

**Check.** Established; abstracts of the cited works report margin loss and malfunction from trapped flux.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-010; C-011; C-013
- **Summary:** Established; abstracts of the cited works report margin loss and malfunction from trapped flux.

### F-02: thermal methods are stochastic and hardly extendible to multilayer circuits

**Claim (verbatim).** "Thermal annealing methods can improve circuit operation reproducibility, but they rely on vortices spontaneously and stochastically reaching the intended trapping structures 33,34. These methods can be challenging and hardly extendible to work in high integration density multi-layer integrated circuits" (Introduction, p. 3)

**Internal evidence.** The statement is used to set this work apart.

**Literature.** Ref. 33 (full text opened) uses thermal gradients from on-chip resistive heaters that drive vortices towards aligned moats, on a chip in the MIT LL SFQ5ee process with three patterned Nb ground planes, and reports removal of field-cooled flux up to 60 µT with concurrent junction-chain readout [C-001]. That is directed transport, not spontaneous arrival. Ref. 34 was not opened.

**Alternatives.** The sentence may intend passive thermal cycling; ref. 33 is not that.

**Standard practice.** Describe ref. 33 as directed gradient transport and compare (P-14).

**Strongest reading.** Passive thermal cycling relies on chance; heater-gradient defluxing (ref. 33) does not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** A comparison of the two methods on field range, footprint and power.
- **Summary:** Ref. 33 drives vortices into moats with on-chip heater gradients and demonstrates it on a multilayer process.

### F-03: single-vortex shuttling by chip conductors

**Check.** The cited paper reports push, pull and shuttle with better than 100 nm precision.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007
- **Summary:** The cited paper reports push, pull and shuttle with better than 100 nm precision.

### F-04: moat acceptance criterion used before

**Check.** The abstracts report an expulsion-field criterion for strips and a Gibbs-potential comparison for moats.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-003
- **Summary:** The abstracts report an expulsion-field criterion for strips and a Gibbs-potential comparison for moats.

### F-05: flux trapping persists even behind strong shields

**Claim (verbatim).** "As a result, flux trapping remains a problem even in heavily shielded environment with shielding factors of exceeding ~104 to 105 in double magnetic shields of appropriate geometries or employing active magnetic shielding22." (Introduction, p. 3)

**Internal evidence.** Motivation only.

**Literature.** The abstract of ref. 22 reports a shield demagnetization method and says trapped flux might affect circuits [C-005].

**Alternatives.** The full text may report residual trapping.

**Standard practice.** A source that reports trapping at these shielding factors.

**Strongest reading.** Trapped flux is a concern in shielded experiments.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** The full text of ref. 22.
- **Summary:** The abstract of ref. 22 describes an active demagnetization setup and does not state this; full text not accessed.

### F-06: problem considered unsolvable before

**Claim (verbatim).** "This problem long considered unsolvable before the present work." (Introduction, p. 4)

**Internal evidence.** Asserted without a citation.

**Literature.** Ref. 33 calls flux trapping a long-standing challenge and reports a solution of its own [C-001]; the paper's own ref. 32 reports current-line sweeping [C-006].

**Alternatives.** Not applicable.

**Standard practice.** A defined problem statement with sources.

**Strongest reading.** Scalable deterministic flux removal has been a long-standing challenge with several recent approaches.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-001
- **Would settle it:** A source for the statement, or its removal.
- **Summary:** No source says it was considered unsolvable, and ref. 33 reports a working defluxing method.

### F-07: pathway to quantum and energy-efficient technologies

**Claim (verbatim).** "our results establish a pathway toward reliable, scalable superconducting technologies for quantum information processing and energy-efficient computing." (Abstract, p. 1)

**Internal evidence.** The imaging supports vortex transport as a tool. Reliability is not established for the circuit (E-03), and no qubit, resonator or millikelvin measurement tests compatibility with quantum devices (added NbN layers, loss).

**Literature.** Vortex motion causes microwave loss, which is why a buried superconducting plane holding vortices would need testing near qubits.

**Alternatives.** Not applicable.

**Standard practice.** Repeatability data and a quantum-device loss test (P-12).

**Strongest reading.** The method is a candidate route for SFQ flux management.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 7, 8, S18; p. 17
- **Would settle it:** Success statistics on a larger circuit and a resonator loss measurement with the NbN plane.
- **Summary:** A candidate approach is shown; reliability is not, and no quantum device is tested.

## Group F summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
