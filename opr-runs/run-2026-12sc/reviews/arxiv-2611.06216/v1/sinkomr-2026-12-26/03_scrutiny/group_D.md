# Group D: Interpretation and significance

### D-01: the dissipator is colder than the qubit

**Claim (verbatim).** "This indicates that the effective temperature of the dissipator without any control line is significantly lower than that of the qubit." (p.4)

**Internal evidence.** Calculation: assume the same readout offset e with and without reset. The fall of P(1|0) from 1.60 % to 0.66 % is a population drop of 0.94 %, so the passive qubit population is at least 0.94 %, T ≥ 44 mK at 4.31 GHz. After the swap the qubit holds at most the mode population plus re-excitation; the mode population is then at most about 0.66 %, which at 3.69 GHz (hf/kB = 177 mK) means T ≤ 35 mK. The conclusion survives the unknown readout error. It also holds if the mode were only as cold as measured.

**Literature.** Colder baths that reset qubits are known [C-005, C-011]; a similar lower-frequency reset mode was measured at 49 mK, hotter than its refrigerator bath [C-012].

**Alternatives.** A flux-pulse-induced readout shift (argued against by the unchanged |1⟩ histogram); leakage of population to |2⟩ read as |0⟩ (implausible at these levels).

**Standard practice.** Error bars and an off-resonant control would strengthen it (P-4, P-5); optional for the inequality.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c)
- **Summary:** The measured drop implies a mode population below the passive qubit population.

### D-02: dissipator temperature about 30 mK

**Claim (verbatim).** "the dissipator temperature Td can be estimated at approximately 30 mK (Td /Tq = ω2 /ωq )." (p.4)

**Internal evidence.** 35 × 3.687/4.309 = 30.0 mK. It assumes equilibration and takes Tq, which includes readout error and rests on noisy points (C-01). The data give an upper limit of about 35 mK (from 0.66 %) if the assumptions hold, and no lower limit.

**Literature.** Not needed.

**Alternatives.** The mode may be colder than the qubit's residual if the qubit is re-excited after the swap.

**Standard practice.** Measure the mode population directly after a long wait with a corrected readout (P-3).

**Strongest reading.** Td is at most about 35 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4
- **Would settle it:** A readout-corrected population measurement of the swapped-out excitation.
- **Summary:** An upper bound is supported; a value of 30 mK is not measured.

### D-03: control-line thermal excitation deserves attention

**Check.** A theoretical study [C-013] and a bolometric measurement of 63–71 mK equivalent noise from drive lines [C-003] support the concern. The present data do not isolate control lines as the cause of the qubit's higher population, but the claim is only that they deserve attention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited work supports the concern as worded.

### D-04: readout resonator serves as cold dissipator

**Claim (verbatim).** "the higher-frequency readout resonator tends to serve as the cold dissipator [20, 21, 23, 24, 26–28]" (p.1)

**Internal evidence.** Citation only.

**Literature.** Ref. [28] resets a transmon into a high-overtone bulk acoustic resonator, a phononic bath, not a readout resonator [C-005]. Refs. [20] and [23] use a resonator [C-007, C-008]. [27], read as a preprint, does use the readout resonator [C-006]. [21], [24], [26] were not opened.

**Alternatives.** Not applicable.

**Standard practice.** Cite [28] as a different cold bath.

**Strongest reading.** Several of the cited works use the readout resonator.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-005
- **Would settle it:** Moving [28] to the sentence on other cold baths.
- **Summary:** One of the cited works uses an acoustic resonator instead.

### D-05: practical solution for large-scale processors

**Claim (verbatim).** "The dissipator architecture provides a practical, calibration-friendly reset solution for large-scale superconducting quantum processors." (Abstract)

**Internal evidence.** Data are from one qubit with its own dissipator. Footprint, crosstalk, yield, leakage and multi-qubit operation are not measured. The 0.0028 setting uses 10 rounds (≈3.1 µs at T = 250 ns); errors near 0.004 appear with 5 rounds at T = 200 ns (≈1.3 µs). The outlook (p.5) names shorter reset, thermal environment and decoherence as open, not leakage or multi-qubit effects.

**Literature.** Published unconditional resets reach 0.08–0.2 % residual in 34–500 ns [C-007, C-008, C-009]; the metrics differ, and this paper's absolute residual is not established (C-05).

**Alternatives.** Readout-resonator resets need no extra circuit elements.

**Standard practice.** A comparison of speed and residual with prior resets, and leakage (P-14, P-15).

**Strongest reading.** A single-qubit proof of principle of a passive, line-free reset element that could plausibly be replicated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp.3–5, Table S3; C-007; C-008; C-009
- **Would settle it:** Several qubits with simultaneous reset, leakage and independently calibrated residual, against reset time.
- **Summary:** Scalability rests on single-qubit data with unquantified absolute error and tolerance.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
