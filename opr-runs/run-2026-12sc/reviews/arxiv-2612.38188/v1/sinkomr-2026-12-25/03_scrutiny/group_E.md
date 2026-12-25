# Phase 3: Group E, Conclusions and availability

### E-01: Feasibility of demountable connectivity

**Claim (verbatim).** "These results establish the feasibility of demountable connectivity between multiqubit processors while clarifying the performance penalty imposed by the present joints." (Summary, p.6)

**Internal evidence.** One of four links, two of 120 qubits, excitation population only (no state or process tomography), no disconnect cycle. The scope restriction to one channel is stated (p.2); the absence of any reconnection test is not. The penalty is not quantified against an alternative joint (A-03).

**Literature.** Remount cycles have been reported for a detachable link [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Remounting and performance of the other channels (P-12).

**Strongest reading.** A push-on cable between two multiqubit chip packages can carry an excitation between one qubit pair with up to about 79% receiver population.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; p.2; no remount data; C-003
- **Would settle it:** Remount cycles and data on the other three channels.
- **Summary:** One link between multiqubit chips transfers excitations; reconnection, other channels and multiqubit operation are untested.

### E-02: Loss penalty and protocol guidance

**Claim (verbatim).** "These results quantify the loss penalty of the present joints and provide experimentally grounded guidance for protocol selection in demountable and other loss-dominated quantum interconnects." (Abstract)

**Internal evidence.** The bus lifetime and protocol efficiencies are measured. No reference link isolates the joints' share. Protocol guidance from Fig. 4 excludes dephasing, under which detuning would not have been recommended (D-06).

**Literature.** Not needed.

**Alternatives.** As for A-03 and C-06.

**Standard practice.** A control joint; guidance based on all significant rates (P-4, P-10).

**Strongest reading.** The paper measures this link's loss and shows that hybrid transfer beat this double swap, and that some positive detunings helped further on this device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2i; Fig. 3d; Fig. 4; SM S3
- **Would settle it:** A joint-material comparison and a dephasing-aware phase diagram.
- **Summary:** The link's total loss is measured, not the joints' penalty, and the Fig. 4 guidance omits the dephasing the fit requires.

### E-03: Data openly available

**Claim (verbatim).** "The data that support the findings of this study are openly available in [repository name] at [DOI]." (Data availability, p.6)

**Internal evidence.** The statement contains placeholders. SM S1 and S1.6 send readers to the data package for fit details, numerical values and code.

**Literature.** Not needed.

**Alternatives.** An unfinished draft.

**Standard practice.** A working identifier (P-1).

**Strongest reading.** No data are available from this version.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.6
- **Would settle it:** A deposited archive with its DOI.
- **Summary:** The repository name and DOI are unfilled placeholders, so the raw data, fit details and code cannot be obtained.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
