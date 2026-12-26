### E-01: QFP stages add 5 ns and about 1E-5 error

**Check.** Fig. 4B shows both QFPs at about 1-3×10^-5 for anneals of 2.5 ns. The test emulated the FQ with a Δ offset and left the FQ unannealed, which the paper states, so it measures the chain's own error, not the joint FQ-QFP sequence (P-17). The FQ-to-QFP transfer during a 10 ns FQ ramp is covered only by the Fig. 2 data, whose chain is unstated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4B, p. 6
- **Would settle it:** The same error measurement with the FQ annealed in a known state.
- **Summary:** The QFP error is measured with an emulated input, as the paper says.

### E-02: Tenfold gain per stage

**Check.** Currents of about 100 nA, 1 µA and 10 µA appear in the Fig. 4A schematic. No measurement of the QFP currents or gains is shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4A, p. 6
- **Would settle it:** Measured persistent currents or mutual-inductance calibration per stage.
- **Summary:** The gain is stated as design values without data.

### E-03: QFP1 error down to 1E-5

**Check.** Fig. 4B shows QFP1 falling from about 7×10^-4 at 0.8 ns to a floor near 1-3×10^-5 above 2 ns, with shot-noise bars. The scatter is consistent with counting a few events.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4B
- **Summary:** The plotted data show the stated floor.

### E-04: Full quantum-to-digital conversion in 15 ns

**Claim (verbatim).** "we demonstrated full quantum-to-digital conversion in only 15 ns" (Abstract)

**Internal evidence.** The 15 ns is a sum of stage times in Fig. 4A: 10 ns (FQ), 2.5 ns and 2.5 ns (QFPs), under 1 ns (ADC). The FQ ramp is measured in Fig. 2C and the QFPs separately in Fig. 4B with the FQ unannealed. No figure shows ADC output or an end-to-end sequence at 15 ns. The text says readout 'with both methods' was performed, but shows no timing or error for the ADC path.

**Literature.** The cited ADC patent describes a flux-switch design usable as an ADC and was not found to report this measurement [C-005].

**Alternatives.** If the Fig. 2 data were read through the tunable resonator, their total time was far longer than 15 ns (the earlier chain reported 98.6% with 80 ns integration [C-004]). The error of a 15 ns sequence with overlapped or back-to-back stages is unknown.

**Standard practice.** A demonstration of a conversion time needs the whole chain run at that timing with its error (P-13, P-17). The <1 ns ADC figure has no data.

**Strongest reading.** A timing budget: components that could give a digital result in about 15 ns, with the FQ and QFP stages each measured separately.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2C, Fig. 4A, Fig. 4B, p. 6; C-004, C-005
- **Would settle it:** ADC output statistics for CQ states prepared and converted in a 15 ns sequence.
- **Summary:** 15 ns is a sum of separately stated stage times; no end-to-end measurement is shown.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01, E-04
- Registry changes made in this phase: splits or merges, or none: none
