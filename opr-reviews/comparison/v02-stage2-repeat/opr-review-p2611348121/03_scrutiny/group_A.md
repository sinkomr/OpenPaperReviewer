# Group A: Background and prior work

### A-01: Location estimates depend on assumptions [3]

**Check.** Ref. [3] (C-003, full text) says "extracted positions are sensitive to modeling assumptions. They depend on whether the TLF is an elementary charge or dipole, its distance to the 2DEG and screening metal, and the dipole's size and orientation. Without detailed knowledge or well-justified assumptions, absolute localization thus remains elusive." The paper's sentence restates this, and [3] does localize TLFs from noise correlations, as the first half says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** The statement matches what [3] reports.

### A-02: Electrostatic triangulation of donors [14]

**Check.** Ref. [14] (C-004, full text) triangulates the position of a single Sb donor by comparing simulated gate-to-donor capacitive couplings with measured ones and gives 68% and 95% confidence regions (Extended Data Fig. 4; Methods S7.1.2). The paper's description is accurate. The source also shows what a triangulation result can carry: a probability density with stated confidence levels, and an independent check of the predicted position against separate data (used in P-22, P-23).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** [14] triangulates a donor electrostatically, as stated.

### A-03: Earlier attempts used correlations or chemical-potential shifts [3, 16]

**Check.** [3] (C-003) uses cross-correlations between qubits to infer TLF locations. [16] (C-005, full text) simulates the ground-state energy shift of a dot caused by displaced point charges and compares noise spectra with experiments; it is a simulation study that does not locate a measured TLF, which the sentence's "or compare simulated TLFs with experimentally measured noise spectra" covers. The characterization is fair. Whether this paper is the first to use detuning lever arms is not testable here: no later or other work was searched beyond these references.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; C-005
- **Summary:** Both cited works do what the sentence says; novelty beyond them was not tested.

## Group A summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
