# Group E: Performance, stability and timing

### E-01: Stability against decoherence

**Claim (verbatim).** "The model combines noise-aware classical simulator pre-training with fast downstream fine-tuning on quantum processing unit features, ensuring stability against hardware decoherence." (Abstract)

**Internal evidence.** The two steps are described and were run. No comparison without noise injection, without head retraining, across calibrations, or between backends is reported. The SOFC cross-backend subset is mentioned (Sec. 2.7) with no result.

**Literature.** Refs. [10, 11], cited for this strategy, concern Hamiltonian learning and readout mitigation (F-05).

**Alternatives.** Head retraining on hardware features alone could account for usable outputs; a shallow 6-qubit circuit may need no special protection.

**Standard practice.** An ablation of each ingredient and a repeat run (P-5).

**Strongest reading.** With heads retrained on features from one hardware campaign, the pipeline gives informative predictions on that hardware.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Secs. 2.3, 2.5, 2.7
- **Would settle it:** Ablate noise injection and retraining; rerun on another day or backend with the saved heads.
- **Summary:** Usable hardware predictions are shown; stability from either ingredient is never tested.

### E-02: QPU times

**Check.** Text and Table 2 agree (47 min 13 s, 64 min). Queueing, compilation (about 6 h for the battery) and download are excluded, as the caption says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2, Sec. 2.4
- **Summary:** Consistent with Table 2; excludes compilation and queueing, as stated.

### E-03: Practical throughput

**Claim (verbatim).** "underscoring the practical throughput of the hybrid approach for large-scale XRD-CT data evaluation" (Sec. 3.1)

**Internal evidence.** The millisecond figures time the classical heads only. Feature acquisition took 64 min for 38,343 patterns, about 0.10 s each, after about 6 h of compilation. Rietveld time for these data is not given.

**Literature.** A classical CNN was reported to analyse about 20,000 patterns in about 10 s against 4.4 h for Rietveld on 9,000 [C-005]. The same 6-qubit circuit (64 amplitudes) was simulated here exactly, without noise, for 38,343 random inputs in 7-8 s on a 4-core container.

**Alternatives.** Not applicable.

**Standard practice.** End-to-end time against a baseline.

**Strongest reading.** The workflow completes in hours; it is not shown to be faster than any alternative, and the paper says it is not claiming speed superiority.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Secs. 1, 2.4, Table 2; C-005
- **Would settle it:** End-to-end wall time beside Rietveld and a classical network.
- **Summary:** Fast inference excludes quantum acquisition and compilation.

### E-04: Stored statistics allow transfer

**Check.** No transfer or recalibration result is reported. Stored normalisation statistics from one device would not by themselves absorb another device's offsets.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Secs. 2.5, 2.7
- **Would settle it:** Report the SOFC cross-backend results with and without refitting.
- **Summary:** No transfer test is reported.

### E-05: Shot budget

**Check.** 18 x 28 = 504 and x 4 = 2016. Fig. 2 boxes say 2,048, pre-training uses 2000 (Sec. 2.3), and the released code targets 2048 with 114 physical shots per replica and backend ibm_pittsburgh [C-004].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Secs. 2.3, 2.4, Fig. 2; C-004
- **Would settle it:** One stated shot number per stage.
- **Summary:** Arithmetic is right; the shot number differs across text, figure and code.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
