# Group E: Quantum current

### E-01: Triple connection

**Claim (verbatim).** "paired with an optimized CCC that suppresses parasitic series resistance effects to a negligible level [97]" (Quantum current, p. 7)

**Internal evidence.** No windings, sensitivity, location or test of this CCC is given.

**Literature.** Ref. [97] shows that a triple connection leaves corrections of order 10⁻⁹ even with 50 Ω inserted in a lead [C-002], far below the 6.6×10⁻⁸ claimed here.

**Alternatives.** Wiring differs between set-ups, but the margin is large.

**Standard practice.** Describe the CCC and windings (P-2).

**Strongest reading.** Negligible at the claimed level if wired as in ref. [97].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Triple connection is shown to do this in ref. [97]; this CCC is not described.

### E-02: Current from the two standards

**Claim (verbatim).** "with quantum current derived within the same platform via Ohm’s law" (Abstract)

**Internal evidence.** The text and Methods describe the loop: PJVS across the QHR through CCC windings, 1:1 secondary read on 10 kΩ. 50 µA × 12 906.40 Ω = 0.645 V, within the array's range. Fig. M1 labels no CCC, so whether it sits in the same cryostat is not stated; 'platform' does not require it.

**Literature.** The scheme is that of ref. [97] [C-002].

**Alternatives.** None for the statement of method.

**Standard practice.** CCC description (P-2).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 7, p. 11
- **Summary:** The current is set by the platform's PJVS and QHR through a CCC.

### E-03: 50 µA current

**Claim (verbatim).** "a quantum current of 50 μA is realized with a relative standard uncertainty of 6.6×10-8" (Abstract)

**Internal evidence.** Table 3: √(5.3² + 3.8² + 0.5² + 0.02²) = 6.54 (printed 6.6; rounding). Neither the measured current nor its difference from the value calculated from V and R appears anywhere. The terms describe the read-out chain (scatter, DVM, 10 kΩ, CCC ratio); no term for the source loop (leakage, finite SQUID gain, connection) is listed, though these are expected to be small.

**Authors' reply.** V and R are each validated (Tables 1, 2), the circuit is proven in ref. [97], and the CCC ratio is budgeted, so Ohm's law fixes the current. That supports a current far better than parts in 10⁶ if this set-up is wired and working as intended; only a comparison of this current with V/R shows that it is.

**Literature.** Ref. [97] tests its source by reporting the deviation of the generated current from the calculated value [C-002].

**Alternatives.** A wrong winding, leakage path or DVM offset would shift the current without enlarging its scatter.

**Standard practice.** Report ΔI/I with its uncertainty, at more than one value (P-15).

**Strongest reading.** A nominal 50 µA current was produced from the two standards and read out with an estimated uncertainty of 6.6×10⁻⁸.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 3; pp. 7, 11
- **Would settle it:** The deviation of the measured current from n f_J/(K_J⁻¹ R) terms, i.e. from the calculated V/R, with the same budget.
- **Summary:** A budget is given but no measured current or deviation, so the accuracy is not tested.

### E-04: Self-consistency and no transfer

**Claim (verbatim).** "The self-consistent measurement results of quantum voltage, resistance, and current verify the capability of the proposed platform to realize three core electrical quantum units within a single compact system, eliminating the need for intermediate multi-stage calibration transfer." (Quantum current, p. 7)

**Internal evidence.** No relation between measured V, R and I is evaluated. The authors could reply that external references are needed to validate any new platform and not in later use; that is so, but the sentence rests on self-consistency of the measured results, which is not quantified. The validations use an external PJVS, a national standard through a calibrated 100 Ω resistor, a calibrated 10 kΩ resistor and a DVM calibrated against a PJVS. The 50 µA value is assessed through the last two, which are calibration transfers.

**Literature.** None needed.

**Alternatives.** The platform may remove transfers in later use as a source; that use is not demonstrated.

**Standard practice.** A closure test, I_measured against V/R, with its uncertainty (P-15).

**Strongest reading.** The platform holds both standards from which a current can be generated; no transfer-free calibration of anything is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: pp. 7, 10-11
- **Would settle it:** A closure result ΔI/I, and a stated use case that needs no external calibrated artefact.
- **Summary:** No V-R-I consistency figure is given, and each validation uses external references and calibrated transfer artefacts.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
