# Phase 3: Group A, Device and characterization

### A-01: Size of the parameter deviation

**Claim (verbatim).** "with critical currents three orders of magnitude away from theoretical predictions and IcR products an order of magnitude above conventional values" (Abstract; repeated Sec. II A, p. 2)

**Internal evidence.** Ic = 0.672 mA and the predicted 3.09 µA are given. 0.672 mA / 3.09 µA = 217 (2.3 decades). At fixed R the IcR ratio is the same number: the prediction IcR = 3.09 µA × 91.5 Ω = 0.283 mV, against 0.672 mA × 91.5 Ω = 61.5 mV (the paper prints 61.25 mV), again 217. So 'three orders' is too large by a factor of about 5 and 'an order of magnitude' too small by a factor of about 20.

**Literature.** The Ambegaokar-Baratoff relation is the paper's own cited benchmark [23]; no outside source is needed for the arithmetic.

**Alternatives.** A different 'conventional value' for Al junctions would change the second ratio, but not to 10: the Al gap sets IcR below a few tenths of a millivolt.

**Standard practice.** A single stated prediction and ratio (P-8). The abstract, text and Ic values should agree.

**Strongest reading.** The measured critical current is about 200 times the value predicted from R for an Al tunnel junction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II A, p. 2, Ic = 0.672 mA and predicted 3.09 µA
- **Would settle it:** A corrected ratio, with the gap and R used.
- **Summary:** The deviation is large but is a factor of 217 for both Ic and IcR, not 1000 and 10.

### A-02: Hysteretic I-V curve

**Check.** Fig. 1(a) shows the hysteresis, a switch near 0.67 mA and a fit line of slope consistent with 91.5 Ω. That the branch structure is that of a single tunnel junction is a separate question (B-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(a)
- **Summary:** Fig. 1(a) shows a hysteretic curve with these values.

### A-03: Fabrication of the junctions

**Check.** The process, oxidation conditions and nominal area (about 1 µm²) are stated. No micrograph of the measured device is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV B, Fig. 6
- **Summary:** A standard process is described; no micrograph is shown.

### A-04: Origin of the deviations

**Claim (verbatim).** "These deviations, probably from shadowing-induced parasitic paths during evaporation" (Sec. II A, p. 2)

**Internal evidence.** Nothing in the paper tests the suggestion.

**Literature.** None cited.

**Alternatives.** A short through the barrier, a continuous Al constriction bypassing the junction, or a circuit in which the measured element is not the tunnel junction would each give a large Ic.

**Standard practice.** An SEM image of the device and Ic of neighbouring junctions (P-3).

**Strongest reading.** The device is strongly anomalous; why is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II A, p. 2
- **Would settle it:** SEM of the measured device and a temperature sweep of Ic up to the Al transition.
- **Summary:** No microscopy, resistance statistics or other test of the suggested cause.

### A-05: Unusable for SFQ, discarded elsewhere

**Claim (verbatim).** "the specimens that would normally be discarded in any SFQ circuit fabrication [20]" (Sec. II A, p. 2)

**Internal evidence.** The device's Ic is far from design, which any circuit specification would reject.

**Literature.** [20] [C-005] is about patch-integrated junctions for transmon qubits; it discusses reproducibility, not SFQ rejection.

**Alternatives.** None needed.

**Standard practice.** A source on SFQ acceptance margins would support the sentence.

**Strongest reading.** A junction this far off design would be rejected; the cited work is not the evidence for that.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; paper: Sec. II A
- **Would settle it:** A citation to SFQ process acceptance limits.
- **Summary:** A 200-fold Ic anomaly would fail any circuit specification, but [20] is a qubit-junction fabrication study that does not discuss SFQ.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
