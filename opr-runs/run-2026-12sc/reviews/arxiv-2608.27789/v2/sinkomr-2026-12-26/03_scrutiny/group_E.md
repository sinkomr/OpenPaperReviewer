# Phase 3: Group E, Gates, coherence and significance

### E-01: Processor with high gate fidelity

**Claim (verbatim).** "we demonstrate a successful implementation of ABAA tuning on a quad-module quantum processor (Rigetti Cepheus-1-36Q™) that achieved high median two-qubit gate fidelity" (Abstract; Sec. V)

**Internal evidence.** All 36 qubits operate; 59 of 60 couplers have CZ data; the median 99.5% is defined as the median over the best iRB result per edge in one optimization cycle.

**Literature.** Interleaved RB [C-007] gives an estimate of gate error with bounds that depend on the reference-gate noise.

**Alternatives.** Taking the best of many noisy iRB records per edge biases each value upward. No per-edge uncertainties are given, so the size of the bias cannot be judged.

**Standard practice.** Uncertainties and the typical (not best) value would be expected (P-18).

**Strongest reading.** As written, with the fidelity understood as a best-per-edge median. The paper does not isolate how much ABAA contributes to it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. V, Fig. 4(e)
- **Summary:** A working 36-qubit device with a 99.5% median of best-per-edge CZ fidelities is reported.

### E-02: Detuning accuracy and gate ceiling

**Claim (verbatim).** "We observe an association between detuning accuracy and the attainable ceiling of 2Q gate performance: the upper range of measured CZ fidelities decreases as the qubit-qubit (q-q) detuning deviates from the design value" (Introduction; Sec. V; Conclusion)

**Internal evidence.** Best-per-edge: Spearman ρ = −0.24, p = 0.07; within against beyond 25 MHz, p = 0.16; static detuning ρ = −0.18, p = 0.17. The 90th percentile over all calibration records falls from 99.69% to 99.31%, but records from one edge are not independent and bins are unequally filled. Sec. V states these limits and calls it an association.

**Literature.** None.

**Alternatives.** Edge-to-edge coherence and coupler quality, and uneven numbers of records per detuning bin (a maximum or high percentile rises with more samples), could produce the trend.

**Standard practice.** An edge-level analysis or a controlled sweep (P-8, P-15).

**Strongest reading.** A weak trend in the expected direction, not distinguishable from zero at the 5% level per edge.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V
- **Would settle it:** Sweep detuning on fixed edges with all other settings re-optimized, or test the trend with edge-level resampling.
- **Summary:** The per-edge trend is weak and not significant by the paper’s own tests; the all-record percentile is untested.

### E-03: Efficacy and scalability for Hamiltonian targeting

**Claim (verbatim).** "These results confirm the efficacy and scalability of ABAA for high-precision Hamiltonian targeting" (Abstract)

**Internal evidence.** Resistance precision (A-01) is established across wafers. On the one processor, detunings are within 32 MHz with no mean error, but frequencies are 132 ± 30 MHz from design against 9 ± 12 MHz predicted, and tuned prediction and measurement are uncorrelated (D-05). No untuned processor was cooled, so the measured improvement is inferred from predictions and from the untuned couplers (TC spread 81 MHz against 30 MHz for qubits).

**Literature.** Ref. [28] [C-001] reported the same kind of targeting on monolithic 9-qubit chips, also with global offsets.

**Alternatives.** The authors could reply that the offset is stated in the abstract, that the design is built on detunings (Sec. V), and that 30 MHz is a precision, not an accuracy. Yet the closing sentences (Abstract; Conclusion, "∼ 30 MHz (1𝜎)" in both f01max and detunings) do not limit the result to relative frequencies, and design f01max values are part of the targeted Hamiltonian. Fabrication of this wafer could also partly explain the detuning accuracy; the coupler comparison argues that tuning helps.

**Standard practice.** One device is one independent unit for the cryogenic claim (P-14); Sec. V and App. A openly give the offset and its likely sources.

**Strongest reading.** ABAA holds resistances to about 0.5% at wafer scale and, on one four-chiplet processor, gave relative frequencies within about 30 MHz of design; absolute frequency targeting is not yet at that level.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table III; Sec. V; Appendix A
- **Would settle it:** A second processor (ideally with an untuned control) cooled with calibrated α_AB and E_C, showing the absolute error reduced to the level of the predicted spread.
- **Summary:** Resistance and relative-frequency targeting are shown; absolute frequency is off by 132 MHz and only one processor was cooled.

### E-04: About 30 MHz precision in frequencies and detunings

**Check.** Table III gives 30 and 32 MHz spreads. For f01max this is the spread about a mean 132 MHz from design (rms error about 136 MHz), which the abstract and Table III state.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table III, Table S2
- **Summary:** 30 MHz and 32 MHz are the measured spreads; the word precision excludes the offset.

### E-05: Qubit coherence on the processor

**Check.** Fig. S3 shows the distributions for n = 36 with the quoted medians. Prior work [27, 28] [C-002] [C-001] reports no coherence loss from ABAA; no untuned control is on this device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S3
- **Summary:** Fig. S3 shows 36 qubits with these medians.

### E-06: First wafer-flow and chiplet implementation

**Check.** The earlier ABAA work [28] [C-001] used monolithic chips. No systematic literature search was made, so this rests on limited access.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Sec. I
- **Summary:** No counterexample is known among the works read; no novelty search was done.

### E-07: Cited advance in mechanisms

**Claim (verbatim).** "elucidating the microscopic mechanisms of defect healing and performance enhancement in Josephson-junction-based qubits [31, 32]" (Introduction)

**Internal evidence.** The text presents both references as part of the field's advance since ABAA.

**Literature.** The abstract of [32] [C-008] reports Al L-edge XANES of crystals and glasses; it predates ABAA and concerns neither defect healing nor qubits. Ref. [31] was not opened.

**Alternatives.** Possibly a wrong entry in the bibliography.

**Standard practice.** The cited work should concern the statement (P-10).

**Strongest reading.** At most ref. [31] bears on the statement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-008
- **Would settle it:** Replace ref. [32] with the intended work.
- **Summary:** Ref. [32] is a 2008 X-ray absorption study of minerals and glasses and says nothing about ABAA or junctions.

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
