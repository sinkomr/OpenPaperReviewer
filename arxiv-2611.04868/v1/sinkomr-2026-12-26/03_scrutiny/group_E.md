# Group E: conditions and outlook

### E-01: conditions for cooling

**Check.** S7A shows the pair-creation term becomes stationary if the readout lies above the drive, and Eq. (S22) gives the thermal condition; both follow from the stated model. nth,b is not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Conditional statement follows from the model.

### E-02: regime previously only dissipative

**Check.** Prior >100 s values are from dissipative cats [C-004]; Kerr-cat values are ms [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches the sources read.

### E-03: promising platform for error correction

**Claim (verbatim).** "These results make Kerr-cat qubits a promising platform for quantum error correction that exploits their strongly biased noise." (p.6)

**Internal evidence.** No error-correction primitive is shown. At the long-lifetime points TZ is about T1/2n̄ ≈ 8 µs/68 ≈ 120 ns, shorter than the 204 ns X(π/2) gate and the 4 µs readout. With 55.7 µs T1 [C-001] the same estimate gives about 0.8 µs. The paper notes that phase-flip coherence must improve.

**Strongest reading.** Bit flips are strongly suppressed; usefulness for error correction is untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5–6; C-001
- **Would settle it:** a stated criterion, for example phase-flip probability per syndrome cycle against a repetition-code threshold.
- **Summary:** "Promising" is not testable as written, and present phase-flip times are short.

## Group E summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
