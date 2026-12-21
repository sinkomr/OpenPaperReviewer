# Group G: Context, citations and significance

### G-01: Background claim on charge noise

**Check.** Cited [1] to [4]. [1]'s title ("A quantum-dot spin qubit with coherence limited by charge noise ...") and [2]'s abstract (charge noise challenges spin qubit operations) agree [C-006]; [3] shows individual TLFs in noise spectra [C-003]. Records of [1] to [4] match. Only metadata was read for [1] and [4].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard background with matching records and abstracts for [2], [3].

### G-02: Earlier attempts

**Check.** [3] (full text) localizes TLFs through cross-correlations between spectra of different qubits [C-003]. [16] (abstract only) simulates noise from displaced charges and compares with measured spectra [C-005]. The statement fits both, at the abstract level for [16].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Description matches [3] (full text) and [16] (abstract).

### G-03: Location estimates depend on assumptions

**Check.** [3] states: "extracted positions are sensitive to modeling assumptions. They depend on whether the TLF is an elementary charge or dipole, its distance to the 2DEG and screening metal, and the dipole's size and orientation. Without detailed knowledge or well-justified assumptions, absolute localization thus remains elusive." [C-003, full text]. The paper's wording tracks it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches [3]'s text.

### G-04: Electrostatic triangulation of donors

**Check.** [14] triangulates the Sb donor position by "modeling of the relative capacitive coupling between the donor and different pairs of control gates", combined with the implantation depth profile, with 68% and 95% regions [C-004, full text]. The statement is accurate for [14]; note that [14] uses a prior and reports low resolution along depth.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** [14] does capacitance triangulation of a donor.

### G-05: Charge noise and dielectric thickness, interfaces and well thickness

**Check.** [2]'s abstract: "We find that charge noise increases with aluminum oxide thickness" [C-006]. [9]'s abstract links reduced charge noise to improved semiconductor-dielectric interface and quantum well properties in 5 nm wells [C-007]. Abstract-level reading of both.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Abstracts of [2] and [9] support the statement.

### G-06: A route to identifying host materials and interfaces

**Claim (verbatim).** "This approach provides a route to determining which materials and interfaces host active charge fluctuators in semiconductor spin qubit devices." (Abstract)

**Internal evidence.** One real TLF in one device, using data from the same group's earlier paper; synthetic tests with the generating model (D-01). Horizontal TLFs are localized only to tens of nm (D-05); the search excludes interface sites (C-02, C-05), so "interfaces" cannot be identified by the procedure as run. The procedure needs the sensor shift and detuning lever arms for at least five gates with intervals narrow enough (B-03, B-04), and a TLF whose switching rate shifts with each gate in the available range. The Conclusion says further validation is needed.

**Literature.** [15] itself calls accurate TLF temperature and "triangulating TLF locations" future work [C-001].

**Alternatives.** None specific.

**Standard practice.** A claim that a method generalises to determining host materials rests on more than one case and on a test of discrimination between hosts (P-11, P-19, P-27).

**Strongest reading.** The approach could give position information, and a material assignment when the position is far from interfaces and the model is accurate, for TLFs with enough measured lever arms; it is shown on one TLF without an independent check.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3, 7; p. 2 (interfaces excluded); p. 5
- **Would settle it:** the method applied to several TLFs including interface and gate-edge cases, or to a device with a known defect position.
- **Summary:** One real TLF, no independent check, interface sites not searched, horizontal TLFs poorly localized.

### G-07: Measurements "readily accessible in existing architectures"

**Claim (verbatim).** "We have developed a methodology for spatially localizing individual charge fluctuators in semiconductor quantum dot devices using measurements readily accessible in existing architectures." (Conclusion)

**Internal evidence.** Asserted. The inputs are the sensor shift and five gate-specific detuning lever arms. In [15] the lever arms came from time-resolved reflectometry at 60 Hz, hidden Markov and Allan variance analysis, a temperature model with sensor heating, and datasets months apart, for one TLF that happened to switch in the measurable range; [15] calls the TLF temperature "challenging" to measure and its fit "relatively poor" [C-001]. Three of five lever arms (T1, S, SS2) were consistent with zero.

**Literature.** [15] [C-001].

**Alternatives.** None.

**Standard practice.** A statement of ease of access is supported by the demand it makes on the measurement (P-13, P-26).

**Strongest reading.** The method uses the type of measurements made in [15], which require a TLF with measurable gate-dependent switching, gate-by-gate time-resolved data and a temperature model; they are not shown to be routine.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, p. 5; C-001
- **Would settle it:** a statement of what fraction of TLFs in comparable devices allow the five lever arms to be measured at the needed precision.
- **Summary:** The inputs are those of one detailed study; ease of access is asserted and [15] describes them as difficult.

### G-08: A framework for using quantum dots as local probes

**Claim (verbatim).** "More broadly, our results establish a framework for using semiconductor quantum dots as local probes of their electrostatic environment, offering a pathway toward identifying microscopic sources of charge noise and understanding their impact on qubit performance." (Conclusion)

**Internal evidence.** An outlook sentence. The result is a position-and-dipole inversion for one TLF. Nothing about "understanding their impact on qubit performance" is shown. No other claim in the paper depends on this sentence.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Outlook statements are worded as prospects (P-13).

**Strongest reading.** The procedure points toward using sensing dots as electrostatic probes; the results do not yet establish a general framework.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** application to further TLFs and qubit-noise predictions.
- **Summary:** Outlook wording stronger than one worked case; nothing else rests on it.

## Group G summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
