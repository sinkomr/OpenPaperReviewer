# Group F: Prior work, novelty and significance

### F-01: LP power window in prior work

**Claim (verbatim).** "The disadvantage of directly coupled qubits is that the accessible microwave power is limited to the fW range (−140 dBm to −100 dBm) [17, 18]." (p. 2)

**Internal evidence.** 1 fW is -120 dBm; the bracket spans 10 aW to 0.1 pW.

**Literature.** [17] (C-002) shows data from -132 to -84 dBm; neither source read states a -140 to -100 dBm limit.

**Alternatives.** Not applicable.

**Standard practice.** Give the scaling P ~ ħωΓ.

**Strongest reading.** Directly coupled qubits sense weak signals, with a window set by Γ1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003
- **Would settle it:** State the source of the limits or give them as a function of Γ1.
- **Summary:** Approximate window; limits not found in the cited texts.

### F-02: Prior dispersive sensing only qualitative

**Claim (verbatim).** "have been employed for qualitative but not quantitative sensing of microwave signals by detecting the induced AC Stark shift." (p. 2, about Refs. [19, 20])

**Internal evidence.** The paper then says it remains unclear whether the method can be quantitative.

**Literature.** [19] (C-004) extracts drive amplitude with stated uncertainties and says the system can calibrate power at the qudit and characterise transmission from room temperature. [20] (C-005) infers on-chip amplitude and measures the transfer-function amplitude with uncertainties.

**Alternatives.** The authors may mean not referenced to feedline power in SI units.

**Standard practice.** State precisely what prior work did not do.

**Strongest reading.** Prior work sensed amplitude quantitatively at the qubit; it did not convert it to feedline power through a simulated transfer function and compare with a waveguide qubit.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-004; C-005
- **Would settle it:** Rewrite the statement to the narrower difference.
- **Summary:** Both cited works report quantitative amplitude sensing.

### F-03: Novelty of quantitative dispersive formalism

**Claim (verbatim).** "To the best of our knowledge, the quantitative power sensing formalism using dispersively coupled qubits and the detailed comparison between directly and dispersively coupled qubits has not been demonstrated yet." (p. 12)

**Internal evidence.** Two claims in one sentence: the formalism and the comparison.

**Literature.** Quantitative AC Stark amplitude sensing is in [19] and [20] (C-004, C-005). I found no earlier same-chip comparison in a limited search.

**Alternatives.** Not applicable.

**Standard practice.** Narrow the wording.

**Strongest reading.** The referral to feedline power via simulated H_r and the same-chip comparison appear new.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-004; C-005
- **Would settle it:** Cite [19, 20] as quantitative and name the added step.
- **Summary:** Comparison may be new; quantitative AC Stark sensing is not.

### F-04: Y-factor statement

**Check.** [16] (C-007) uses a variable-temperature 50 Ω load as a calibrated noise source in a modified Y-factor measurement. It is a use of the method rather than its origin.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Source uses the described method.

### F-05: Method needs the equivalent circuit

**Check.** For referring power to the feedline, the HP results show that an accurate H_r is needed. Amplitude at the qubit itself does not require it ([19], C-004).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Holds for feedline-referred power.

### F-06: Broad applicability

**Claim (verbatim).** "The dispersively coupled qubits are ubiquitous in circuits for superconducting quantum computing, constituting a cryogenic power-sensing method being highly applicable without specialized hardware." (p. 12)

**Internal evidence.** No added hardware is needed for relative sensing. Absolute feedline power from this implementation is uncertain by several dB.

**Literature.** [19] (C-004) supports use as a local sensor.

**Alternatives.** Not applicable.

**Standard practice.** State the accuracy reached.

**Strongest reading.** Widely available as a relative or at-qubit sensor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Would settle it:** Demonstrate ~1 dB absolute accuracy on a processor-type device.
- **Summary:** Applicable for relative sensing; absolute accuracy not yet shown.

## Group F summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
