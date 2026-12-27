# Group F: Context and significance

### F-01: Charge noise as a central obstacle

**Check.** [1] (C-009, arXiv version read) reports that free-evolution dephasing of a silicon spin qubit "is caused by charge (instead of conventional magnetic) noise featured by a 1/f spectrum" and that gate fidelity is limited by it. The statement as a general motivation is supported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** [1] shows charge noise limiting a silicon spin qubit.

### F-02: Noise versus dielectric thickness, interfaces and well thickness

**Check.** [2] (C-007) reports that "charge noise increases with aluminum oxide thickness" in devices with 0, 15 and 46 nm of oxide (0.84, 0.94, 1.77 µeV/√Hz at 1 Hz), with strong dot-to-dot variation, from three devices. [9] (C-008) addresses "the semiconductor-dielectric interface and the buried quantum well" and finds improved 2DEG properties corresponding to reduced charge noise in thin (5 nm) wells. Both support the sentence. An erratum exists for [2] (found on Crossref); the arXiv v3 text read was dated July 2020, the same month, but the erratum's content was not read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** [2] and [9] report the trends cited; three devices only for [2].

### F-03: Noise-correlation localization depends on assumptions

**Check.** [3] (C-005) says its location inference depends on "whether the TLF is an elementary charge or dipole, its distance to the 2DEG and screening metal, and the dipole's size and orientation", and that ambiguities remain. Matches the sentence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** [3] states these dependencies.

### F-04: Electrostatic triangulation of donors

**Check.** [14] (C-006) reports that "we triangulated the most likely location of the 123 Sb+ donor by combining the implantation depth profile with a modeling of the relative capacitive coupling between the donor and different pairs of control gates", with a probability density and a note of the "low resolving power ... in the y direction". Matches.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** [14] triangulates a donor position from simulated gate couplings.

### F-05: Earlier approaches

**Check.** [3] (C-005) infers TLF positions from cross-correlations of noise between qubits. [16] (C-004) simulates the shift of a dot's ground-state energy from point charges and compares simulated and measured noise spectra. Both fit the sentence ("locate" for [3], "compare simulated TLFs with experimentally measured noise spectra" for [16]). [16] does not attempt to locate a TLF.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** [3] localizes from correlations and [16] compares simulated and measured spectra.

### F-06: A route to identifying hosting materials and interfaces

**Claim (verbatim).** "This approach provides a route to determining which materials and interfaces host active charge fluctuators in semiconductor spin qubit devices." (Abstract 6; Conclusion)

**Internal evidence.** One real TLF is localized within the model (C-03) and its material is inferred (C-05); five synthetic sources show narrow localization only for vertical orientations (D-02, D-04). Interfaces were excluded from the search (C-06), so interface hosts were not demonstrably distinguishable. The approach needs measured lever arms for several gates and a sensor shift for the same TLF, a validated device model and sub-nanometre-accurate electrostatics. The paper's own conclusion calls for "Additional measurements in devices with higher gate densities, or experiments involving deliberately positioned defects" to validate the locations.

**Literature.** [3] (C-005) and [14] (C-006) indicate that electrostatic localization is feasible in principle in these systems.

**Alternatives.** None apply; this is a prospective statement.

**Standard practice.** A prospective claim of this kind should name what remains to be shown (known-position validation, interface tests).

**Strongest reading.** The approach is a plausible route to identifying the host layer of well-characterised, vertically polarised fluctuators, subject to validation; interface hosts and general applicability are not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Conclusion; paper: p. 2 (interfaces excluded); paper: Fig. 7
- **Would settle it:** a validation on a known-position defect and a test with interface sources
- **Summary:** A plausible route for vertical sources in layers, but interface discrimination and validation are not shown.

## Group F summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
