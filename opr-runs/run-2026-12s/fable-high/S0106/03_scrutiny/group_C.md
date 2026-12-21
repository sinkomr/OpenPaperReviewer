# Group C: Hardware execution and timing

Passages re-read for this group: Sec. 2.3–2.5 (pp. 5–6), Sec. 2.7 (pp. 6–7), Sec. 3.1 (pp. 7–8), Table 2 and its caption (p. 9), Fig. 2.

### C-01: 38,343 patterns executed in 64 minutes

**Claim (verbatim).** "The 38,343 compiled patterns were executed on an IBM quantum computer in 64 minutes using 2016 cumulative effective shots per pattern." (Sec. 2.4, p. 5)

**Internal evidence.** 20,000 + 18,343 = 38,343, and Table 2 gives 64 min for the battery feature acquisition. The two datasets can be checked against each other (P-16): battery, 64 min × 60 s / 38,343 = 0.100 s per pattern; SOFC, 47 min 13 s = 2,833 s over 20,000 + 7,879 = 27,879 patterns = 0.102 s per pattern. The two rates agree to 2%, as they should for the same circuit and shot protocol. No job records, dates or device data are given (P-5), and each figure is a single run (P-19). The Table 2 caption states that queueing, compilation and download are excluded.

**Literature.** Not applicable.

**Alternatives.** None bears on the stated time; whether 0.1 s per pattern is "practical" is judged in C-03.

**Standard practice.** Job identifiers and the processors' reported error rates at run time are usually given so that a hardware result can be placed; their absence does not change this number.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4; Table 2
- **Summary:** The count and time agree with Table 2, and the SOFC and battery runs give the same 0.10 s per pattern.

### C-02: Pre-training times

**Check.** The two values are those of Table 2, step 1. Sec. 2.3 says ten epochs on 200,000 patterns take "approximately 2 hours", which fits the battery model (1 h 54 min) but not the SOFC model (9 h 09 min, 4.8 times longer for the same number of patterns and the same circuit). The paper does not say what differs for the SOFC (more epochs, other hardware, other settings). This is a gap in the description (P-15), not a conflict in the reported numbers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2; Sec. 2.3
- **Summary:** The times are those of Table 2; the 4.8-fold difference between the two models is not explained.

### C-03: Millisecond inference shows practical throughput

**Claim (verbatim).** "Downstream inference across complete tomographic image masks was executed virtually instantaneously (1.3 ms for 7,879 patterns in the SOFC dataset and 14.0 ms for 18,343 patterns in the battery dataset), underscoring the practical throughput of the hybrid approach for large-scale XRD-CT data evaluation." (Sec. 3.1, p. 8)

**Internal evidence.** The millisecond figures are step 4 of Table 2: the classical heads applied to features that already exist. The cost of producing those features is in step 2 and in Sec. 2.4. Per pattern, for the battery (P-16):

- processor time: 0.100 s (C-01);
- compilation and submission: about 6 h for 38,343 patterns = 21,600 s / 38,343 = 0.56 s;
- total, excluding queueing and download: about 0.66 s.

The throughput of "the hybrid approach" is therefore about 0.66 s per pattern, against the 14.0 ms / 18,343 = 0.76 µs that the sentence quotes. At that rate the 10⁶ patterns of one beamtime (F-07) would take 6.6 × 10⁵ s, about 7.7 days.

**Literature.** The paper's own classical comparator [C-004] reports analysing "ca. 20 K XRD patterns" in "ca. 10 s", that is 0.5 ms per pattern, and 4.4 h for 9,027 patterns by Rietveld refinement (1.75 s per pattern). The hybrid pipeline is about 1,300 times slower than the former and about 2.6 times faster than the latter, before queueing.

**Alternatives.** Not applicable.

**Standard practice.** A throughput statement covers the whole pipeline (P-13).

**Strongest reading.** Head inference is negligible in time; end-to-end throughput is roughly 0.7 s per pattern. The Table 2 caption states the exclusions and the Introduction says the hardware "remains inherently slower", so the limitation is disclosed; only this sentence reads past it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2 and caption; Sec. 2.4; C-004
- **Would settle it:** An end-to-end time per pattern, including compilation and queueing, stated beside the head-inference time.
- **Summary:** The millisecond figure is the classical head only; with compilation and processor time the pipeline takes about 0.66 s per pattern, as the paper's own numbers show.

### C-04: Experimental patterns processed with the same circuit, protocol and calibrated heads

**Claim (verbatim).** "Experimental XRD-CT patterns are processed with the same circuit, shot protocol, fixed PMN transformation, and retrained heads to generate quantitative spatial maps." (Fig. 2 caption, p. 3)

**Internal evidence.** For the battery this is consistent throughout: calibration patterns and experimental patterns ran on ibm_kingston in one 64-minute acquisition (Sec. 2.4, 2.7; Table 2). For the SOFC, Sec. 2.7 says "The principal SOFC simulated calibration corpus was processed on ibm_boston, while ibm_kingston was used for the SOFC cross-backend calibration subset and experimental XRD-CT inference." The Fig. 2 graphic says "Same IBM QPU circuit" and Table 2 gives one time, 47 min 13 s, for "20k simulated + experimental". The paper does not say which processor's features the SOFC heads and PMN statistics were fitted on, how large the cross-backend subset was, or which runs the 47 min covers (P-9, P-15). Since the point of the calibration stage is to fit the heads to "hardware-specific distortions" (Sec. 2.5), this matters for how the SOFC maps were obtained.

**Literature.** Not applicable.

**Alternatives.** The SOFC heads may have been refitted on the ibm_kingston subset, or fitted on ibm_boston features and applied to ibm_kingston features. In the second case the SOFC result would show some robustness across devices; in the first, the "20,000-pattern" calibration would not be what produced Fig. 7.

**Standard practice.** The device, date and calibration state for each data set (P-5).

**Strongest reading.** The statement holds as written for the battery. For the SOFC the circuit and shot protocol are the same, but calibration and inference were on different processors and the bridging step is not described.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 caption and graphic; Sec. 2.7; Table 2
- **Would settle it:** A statement of which hardware features trained the SOFC heads, with the size of the cross-backend subset.
- **Summary:** True for the battery; for the SOFC, calibration ran on ibm_boston and inference on ibm_kingston, and the step linking them is not described.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (F-03, F-05); C-03 (F-03)
- Registry changes made in this phase: none
