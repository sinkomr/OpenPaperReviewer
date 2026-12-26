# Group E: Conclusions and imported statements

### E-01: Compact, anharmonic, long-lived

**Claim (verbatim).** "we demonstrated a self-shunted superconducting flux qubit (SSFQ) as an ultracompact, strongly anharmonic, and long-lifetime qubit" (Conclusion; Abstract)

**Internal evidence.** All three properties have data. "Long-lifetime" refers to T1 and is relative to flux qubits without shunt capacitor.

**Literature.** [11], [12] give the scale [C-002] [C-003].

**Alternatives.** None for the existence demonstration.

**Standard practice.** One device suffices for a demonstration (P-12).

**Strongest reading.** As written, for T1; phase coherence is short (D-01).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 3, 4
- **Summary:** Small loop, 0.8 GHz anharmonicity, T1 of about 16 µs are shown on one device.

### E-02: Junctions suited to SSFQ and MET

**Claim (verbatim).** "This indicates that the large epitaxial NbN-based junction can be adopted for SSFQ as well as merged-element transmon with the relatively large junctions" (Abstract; Conclusion)

**Internal evidence.** Quality factor about 3.3e5 with most of the capacitance in the junctions bounds junction loss at that level. T2E = 3.4 µs, pure dephasing 3.8 µs.

**Literature.** The C-shunt qubit with the same junction family has T2E of 21.5 µs [C-001].

**Alternatives.** Flux noise, photon noise, charge or critical-current noise, possibly junction-related; none is separated. The authors can reply that the 21.5 µs of [10] shows this junction family need not limit dephasing, and that "can be adopted" is forward-looking; but that is another circuit, and the conclusion (Sec. 4: "suitable for SSFQs as well as merged-element transmons") does not carry the dephasing limit stated in Sec. 3.

**Standard practice.** Dephasing diagnosis and a MET (P-16, P-9).

**Strongest reading.** Large NbN junctions allow an SSFQ with T1 near 16 µs; MET suitability is an inference about energy loss only.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5; C-001
- **Would settle it:** Echo time against flux and photon number on several devices, and one MET from the same trilayer.
- **Summary:** T1 supports junctions not limiting relaxation at this level; T2E of 3.4 µs is unexplained and no MET was made.

### E-03: New platform for scaling

**Claim (verbatim).** "The results presented in this work will offer a new choice of the scalable qubits" (Abstract; Conclusion)

**Internal evidence.** One qubit; no reproducibility, coupling between qubits or gates.

**Literature.** [11] shows what a reproducibility study looks like [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Multi-device data (P-12).

**Strongest reading.** A compact design that may be worth scaling studies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3
- **Would settle it:** Several qubits with yield, spread and gate fidelities.
- **Summary:** A new option is shown; scalability is untested.

### E-04: Theory basis

**Claim (verbatim).** "it has been demonstrated theoretically that a long lifetime and high anharmonicity could be simultaneously achieved by increasing the junction size (like MET) without the external shunt capacitor" (Sec. 1)

**Internal evidence.** Only the statement is given.

**Literature.** [13] could not be opened [C-012].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** The design follows calculations in [13].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-012
- **Would settle it:** Access to ref [13].
- **Summary:** Ref [13] was not reached.

### E-05: MET lifetimes

**Check.** Confirmed in the full text of [4] (arXiv) [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005
- **Summary:** [4] reports mean T1 above 200 µs on an annealed device.

### E-06: C-shunt flux qubit lifetimes

**Check.** 55 µs in [8] [C-006] and up to 90 µs in [9] [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-006, C-007
- **Summary:** Both values are in the cited works.

### E-07: NbN qubit lifetimes

**Check.** Confirmed [C-001] [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001, C-008
- **Summary:** 16.3 µs in [10] and 15.8 µs in [20].

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
