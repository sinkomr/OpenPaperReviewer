# Phase 3: Group E

### E-01: Topological field-effect memristor demonstrated

**Claim (verbatim).** "we demonstrate a topological field-effect memristor based on inverted InAs/GaInSb/InAs trilayer quantum wells operating in the quantum spin Hall regime." (abstract)

**Internal evidence.** Figs. 3 to 5 show history-dependent V–I loops in gate-shorted Hall bars of this material, in two sizes; Fig. 2 shows the gate peak in the gap.

**Literature.** That this material is a quantum spin Hall insulator at these temperatures rests on ref. 30 [C-001], which reports length-independent and nonlocal quantization in it.

**Alternatives.** The loop itself needs no topology; it is gate-charge hysteresis. The label 'topological' rests on the material.

**Standard practice.** Nothing further is needed for the demonstration as worded.

**Strongest reading.** A gate-hysteresis memristive device has been made from a material shown elsewhere to be a quantum spin Hall insulator.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3-5; C-001
- **Summary:** Memristive loops are shown in the stated material.

### E-02: Reconfiguration with broad tunability

**Check.** Figs. 2 to 4 show the same Hall bar used in both circuits, with the ratio tuned from about 1 to 22 by back-gate voltage and amplitude. The circuit follows an established floating-gate scheme [C-011].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both modes and the tuning range are shown.

### E-03: High state entirely dissipationless helical transport

**Claim (verbatim).** "one resistance state is governed entirely by dissipationless, coherent transport through helical edge channels, while the other arises from incoherent bulk conduction." (abstract)

**Internal evidence.** In the large device the high state is 13 to 170 kΩ, up to 13 × h/2e2, and the text says it is not fully coherent (p. 9). Only the 3 µm device's single down-sweep peak is near h/2e2 (D-02). No measurement bounds the bulk share of the high state, so 'entirely' is untested.

**Literature.** Benlemqwanssa et al. [C-002] find dissipative edge currents in large bars of this system.

**Alternatives.** As D-03.

**Standard practice.** Edge-only conduction is shown with nonlocal and length-dependent data (P-12, P-13).

**Strongest reading.** In the 3 µm device the high state is consistent with edge transport and the low state is bulk; in the 20 µm-wide device the high state is at most edge-dominated and dissipative.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9; Figs. 4c, 5b; C-002
- **Would settle it:** As D-03.
- **Summary:** Holds only as 'consistent with edge transport' for one device; the large device's state is not dissipationless.

### E-04: Unlike other memristors

**Claim (verbatim).** "Unlike other memristor implementations, one resistance state is governed entirely by dissipationless, coherent transport" (abstract)

**Internal evidence.** Asserted; no comparison with other devices is made.

**Literature.** Non-volatile devices built on chiral edge states exist: Chen et al. [C-003] switch a Chern insulator, whose edge states are dissipationless, among quantized and intermediate retained levels for neuromorphic use, and Liu et al. [C-004] report memristors using chiral edge states in a magnetic topological insulator (partly dissipative and not quantized at their 2 K). The paper cites both. An arXiv search for memristor and topological terms found no earlier helical (quantum spin Hall) memristor; the search was not exhaustive.

**Alternatives.** Not applicable.

**Standard practice.** A priority statement should name what is new relative to the nearest prior devices.

**Strongest reading.** A memristive device whose high state is attributed to helical (not chiral) edge channels at zero magnetic field appears to be new.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-004
- **Would settle it:** Narrow the wording to helical edge channels and compare with Chern-insulator devices.
- **Summary:** Memory devices based on chiral edge states were already reported.

### E-05: Non-volatile memory functionality

**Claim (verbatim).** "These results establish a direct link between topological protection and non-volatile memory functionality, introducing a new class of quantum-coherent memory elements." (p. 15)

**Internal evidence.** All evidence is continuous sweeps. No retention time, no read after removal of bias, no endurance, no sweep rate. The two states are read at zero bias while passing through it in opposite directions.

**Literature.** Gate hysteresis in InAs/GaSb-type devices is reported [C-001, C-005], but these do not give retention. Chua [C-012] defines a memristor by the pinched loop alone and lists non-volatility among the issues the article clarifies (abstract); that non-volatility must be shown by retention data, and endurance by repeated cycling, is this review's judgement of standard practice (recollection; the abstract of the methods article by Lanza et al. [C-013], the only part opened, describes recommended characterization methods without naming either).

**Alternatives.** Slow relaxation of traps, over seconds to hours, gives the same loops and is volatile. Nothing excludes it.

**Standard practice.** Retention and endurance (P-14).

**Strongest reading.** The device state depends on sweep history over the (unstated) duration of a sweep.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3-5; C-012
- **Would settle it:** Set each state, hold at zero bias, and read it against time for at least several hours.
- **Summary:** History dependence is shown; non-volatility is not measured.

### E-06: Robustness confirmed

**Claim (verbatim).** "the quantized resistance value of h/2e2 in the microscopic device confirms the robustness and dissipationless character of the underlying topological edge states, even under device-level operation." (p. 15)

**Internal evidence.** One peak in one down-sweep at one back-gate voltage and 4.2 K. Nothing was varied to probe robustness; the up-sweep of the same device exceeds 1.3 h/2e2, and the paper ascribes that to lost coherence.

**Literature.** Ref. 30 [C-001] shows that reaching the quantized value can require gate training, that is, it depends on history.

**Alternatives.** As D-02.

**Standard practice.** Robustness means invariance under repeated or changed conditions (P-10, P-11).

**Strongest reading.** The value was reached once.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b; C-001
- **Would settle it:** The maximum across cycles, back-gate voltages, temperatures and devices.
- **Summary:** A single trace cannot confirm robustness.

### E-07: Logic and memory in one coherent medium

**Claim (verbatim).** "enabling information to be stored and processed locally in the same coherent medium. … offers a route to overcoming the von Neumann bottleneck." (p. 15)

**Internal evidence.** No logic operation, write/read protocol or circuit is shown; storage beyond a sweep is not shown (E-05).

**Literature.** Prior edge-state devices demonstrate computing tasks [C-003, C-004].

**Alternatives.** Not applicable.

**Standard practice.** A route claim normally rests on at least a demonstrated operation.

**Strongest reading.** The device has two circuit modes, transistor and memristive.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 15
- **Would settle it:** A demonstrated write, hold, and logic or weighted-sum operation.
- **Summary:** No computing operation or retained storage is demonstrated.

### E-08: Outlook to hybrid architectures

**Claim (verbatim).** "paving the way for hybrid quantum-neuromorphic architectures." (abstract)

**Internal evidence.** No quantum operation and no network element function is shown.

**Literature.** Not a statement a source can decide.

**Alternatives.** Not applicable.

**Standard practice.** Rubric: a statement too vague to test is Unsupported.

**Strongest reading.** An outlook. It would be testable if it named an operation, for example a retained weight read through the edge channel coupled to a qubit readout.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: abstract
- **Would settle it:** A stated, measurable function.
- **Summary:** Too vague to test.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05 (E-07)
- Registry changes made in this phase: splits or merges, or none: none
