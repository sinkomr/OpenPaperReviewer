# Group E: Time and throughput

### E-01: QPU feature-acquisition times

**Check.** Table 2 gives 47 min 13 s (SOFC) and 64 min (battery), and the text repeats them. Rates recomputed: battery 38,343 patterns / 3,840 s = 10.0 patterns/s (0.100 s per pattern); SOFC (20,000 simulated + 7,879 experimental = 27,879) / 2,833 s = 9.8 patterns/s. The two systems agree. The Table 2 caption says queueing, local compilation and result download are excluded. Sec. 2.7 puts the SOFC calibration set on ibm_boston and the SOFC experimental data on ibm_kingston, so "47 minutes" is presumably a sum over two devices; the paper does not say. "Only" is an evaluation (see E-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table 2 and the text agree; both systems run at about 10 patterns/s; queueing and compilation are excluded

### E-02: Head inference times

**Check.** The values are those of Table 2 (1.3 ms for 7,879 and 14.0 ms for 18,343 patterns, that is 0.17 µs and 0.76 µs per pattern). They time the classical heads applied to features that are already measured; they exclude the QPU acquisition (E-01) and compilation. A side observation (calculation, not a finding): the heads need about 3.7 × 10⁴ and 4.7 × 10⁴ multiply-adds per pattern (B-08), so 1.3 ms implies about 2 × 10¹¹ multiply-adds per second for the SOFC and 6 × 10¹⁰ for the battery; Table 2 describes these as local CPU timings, and the factor of 3.6 between the two systems is unexplained. I cannot say whether this matters; it is not used in any verdict.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the values match Table 2; they time the classical heads only, on features already measured

### E-03: "Practical throughput" of the hybrid approach

**Claim (verbatim).** "underscoring the practical throughput of the hybrid approach for large-scale XRD-CT data evaluation" (Sec. 3.1, p. 8)

**Internal evidence.** The ms-scale numbers of Table 2 are for the classical heads after the QPU stage. The hybrid approach for a new dataset also needs, per pattern, QPU acquisition of about 0.10 s (E-01), which for the 18,343 experimental battery patterns is about 31 minutes (calculation: 18,343 × 0.100 s = 1,834 s); about 6 h of "classical pre-processing" for compiling and submitting the battery jobs (Sec. 2.4, p. 5; 38,343 patterns, about 0.56 s per pattern); queueing (excluded in the caption); and, once per system, 1 h 54 min (battery) to 9 h 09 min (SOFC) of pre-training (Table 2). The measured time that matters to a user is therefore hours, not milliseconds. The paper's own scope statement says it does not claim superiority "in speed" (F-09), but this sentence then calls the throughput "practical" without a comparison; the rubric treats a stated limitation as Minor only unless the conclusions go on to ignore it, and this one does.

**Literature.** The same group's classical network (C-006) reports analysing ca. 20 K XRD patterns in ca. 10 s, against ca. 4.4 h for Rietveld on 9 K patterns; different system and hardware, so context only.

**Alternatives.** The statement could be read narrowly as "the head inference is fast", which Table 2 supports.

**Standard practice.** A throughput claim states end-to-end time against an alternative (P-14, P-25).

**Strongest reading.** Once QPU features exist, head inference takes milliseconds; the hybrid pipeline as a whole processes about 10 patterns/s on the QPU plus hours of compilation, and no comparison shows it to be practical relative to the classical alternatives.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 2 and caption p. 9; Sec. 2.4 p. 5; C-006
- **Would settle it:** end-to-end wall time (compile, queue, QPU, heads) for the experimental maps, set against the classical network and Rietveld on the same hardware class
- **Summary:** milliseconds refer to the heads only; QPU time is about 0.1 s per pattern plus about 6 h of compilation, and no comparison shows practicality

### E-04: Tens of thousands of experimental patterns "within reasonable operational timeframes"

**Claim (verbatim).** "we demonstrate that physical quantum processors can handle complex chemical imaging datasets comprising tens of thousands of experimental diffraction patterns across multiphase energy devices (a solid oxide fuel cell and a commercial Li-ion battery) within reasonable operational timeframes [7, 6]" (Sec. 1, p. 2)

**Internal evidence.** 7,879 + 18,343 = 26,222 experimental patterns in total ran on the QPUs ("tens of thousands" holds across the two devices; each dataset alone is under 20,000). The times are in Table 2 and Sec. 2.4. "Reasonable" is not defined; the compile time of about 6 h and the queueing are outside the reported QPU times. The citations [7] (C-007, full text) and [6] (C-012, abstract and a text search, opened in Phase 7) are general papers on quantum neural networks and variational algorithms; neither contains a timing of hardware runs on experimental data.

**Literature.** C-007: Farhi and Neven introduce a QNN for classification; no hardware run.

**Alternatives.** None needed.

**Standard practice.** A timing statement should rest on the paper's own measurement and a stated criterion.

**Strongest reading.** 26,222 experimental patterns were processed on two IBM devices at about 10 patterns/s of QPU time, with hours of compilation outside that figure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2; Sec. 2.4 p. 5; C-007
- **Would settle it:** a stated criterion for "reasonable", and end-to-end times
- **Summary:** 26,222 experimental patterns ran at about 10 per second of QPU time; "reasonable" is undefined and the cited papers report no timings

### E-05: Pre-training takes "approximately 2 hours"

**Check.** Table 2 gives 1 h 54 min for the battery and 9 h 09 min for the SOFC for pre-training on 200,000 patterns. The text says "10 training epochs ... requires approximately 2 hours". The battery figure fits; the SOFC figure is 4.6 times the stated one (9.15 h / 2 h), and no reason (different epochs, different machine) is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Summary:** about 2 h matches the battery's 1 h 54 min; Table 2 gives 9 h 09 min for the SOFC, unexplained

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03
- Registry changes made in this phase: none
