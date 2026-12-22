# Group B: Hardware execution and noise

### B-01: the network ran on IBM hardware

**Claim (verbatim).** "deploying the trained network onto an IBM quantum computer to analyse experimental X-ray diffraction computed tomography datasets" (Abstract, p. 1; Secs. 2.4, 2.7)

**Internal evidence.** Backends, shot plan and run times are given. The times are mutually consistent: 38,343 patterns x 3 bases x 28 shots x 4 parts = 1.288e7 circuit executions in 3,840 s, or 298 us each; for the SOFC, 27,879 x 336 = 9.37e6 in 2,833 s, or 302 us each. Two datasets giving the same time per execution is what one hardware shot plan would produce.

**Literature.** The released code contains working compile, submit and download steps for IBM Runtime [C-001]. Its configuration names ibm_pittsburgh and 2048 shots, not ibm_kingston and 2016.

**Alternatives.** None that the timing leaves plausible.

**Standard practice.** Job identifiers and raw counts would make this checkable from outside; they are optional for the claim.

**Strongest reading.** The circuit part of the network was executed on IBM processors for both experimental datasets. The heads ran on a CPU, as the paper says.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2, p. 9; Secs. 2.4 and 2.7, pp. 5-7; C-001
- **Summary:** Shot counts and run times for both datasets agree at about 300 microseconds per execution.

### B-02: shots and time for the battery run

**Check.** 20,000 + 18,343 = 38,343 and 18 x 28 x 4 = 2016. The implied 298 us per execution matches the SOFC run (B-01). The paper is careful to say that these are not 2016 shots on one circuit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The arithmetic and the implied time per shot are consistent.

### B-03: number of experimental patterns

**Claim (verbatim).** "a three-phase solid oxide fuel cell containing ca. 10,000 patterns and a four-phase lithium-ion battery containing ca. 20,000 patterns" (Abstract, p. 1; Sec. 3.2, p. 8)

**Internal evidence.** Table 2 gives 7,879 and 18,343 patterns. The first is 21% below "ca. 10,000"; the second is 8% below "ca. 20,000".

**Literature.** None needed.

**Alternatives.** The rounded number may refer to a looser mask. The text does not say so.

**Standard practice.** One count per dataset throughout (P-16).

**Strongest reading.** About 7,900 and 18,300 experimental patterns were analysed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2, p. 9
- **Would settle it:** Stating the counts of Table 2 in the abstract.
- **Summary:** Table 2 gives 7,879 SOFC patterns, not about 10,000.

### B-04: stability against decoherence

**Claim (verbatim).** "The model combines noise-aware classical simulator pre-training with fast downstream fine-tuning on quantum processing unit features, ensuring stability against hardware decoherence." (Abstract, p. 1; Sec. 4, p. 11)

**Internal evidence.** The scheme is described and was carried out. Its effect is never measured: there is no result without noise injection, without head retraining, or for simulated against measured features, and no run repeated on another day. An SOFC "cross-backend calibration subset" is mentioned (p. 7) but no result from it is given.

**Literature.** The two references cited for the idea do not test it (F-01).

**Alternatives.** Head retraining on hardware features can absorb any fixed distortion by itself, so good output says nothing about the noise-aware step. The simulated noise also covers only part of the executed circuit. Errors follow the ansatz gates (p. 5), which hold 12 CNOTs. State preparation must set 63 real amplitudes; 6 initial rotations plus at most 2 per CNOT means at least (63 - 6)/2, about 29, CNOTs for an exact general state. That larger part is not mentioned in the noise model.

**Standard practice.** An ablation of each step and a repeat at a second calibration (P-6, P-25). The claim needs both.

**Strongest reading.** Heads retrained on hardware features give usable predictions from the same hardware in one campaign. "Ensuring stability" is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Secs. 2.3-2.7, pp. 5-7; Sec. 3, pp. 7-11
- **Would settle it:** Test error with and without noise injection and head retraining, on the same hardware features, repeated on a second day or device.
- **Summary:** The training scheme was carried out, but no ablation, repeat or simulator comparison tests whether it gives stability.

### B-05: fast transfer to another machine

**Claim (verbatim).** "The saved statistics allow the model to adapt quickly after transfer to another quantum computer or hardware recalibration, reducing the need for full retraining." (Sec. 2.5, p. 6)

**Internal evidence.** No transfer result is shown. The stored mean and SD describe one device, and the procedure in Sec. 2.5 computes them again from new hardware features.

**Literature.** No reference is given.

**Alternatives.** What makes adaptation cheap is that the circuit stays frozen, not the saved statistics.

**Standard practice.** Scores before and after moving to the second backend, against the number of new calibration patterns.

**Strongest reading.** Retraining only the heads takes seconds to minutes once new hardware features exist (Table 2).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Secs. 2.5 and 2.7, pp. 5-7
- **Would settle it:** The scores for the ibm_boston and ibm_kingston SOFC subsets.
- **Summary:** No transfer result is shown, although two backends were used.

### B-06: practical throughput

**Claim (verbatim).** "(1.3 ms for 7,879 patterns in the SOFC dataset and 14.0 ms for 18,343 patterns in the battery dataset), underscoring the practical throughput of the hybrid approach for large-scale XRD-CT data evaluation" (Sec. 3.1, p. 8)

**Internal evidence.** The millisecond times cover only the classical heads. Each new pattern also needs its own compiled circuits and hardware time. From p. 5: (6 h + 64 min) / 38,343 = 0.66 s per pattern, of which 0.10 s is on the processor. For 18,343 patterns that is about 3.4 h before queueing, not 14 ms.

**Literature.** The group's classical network reports results "orders of magnitude faster" than Rietveld [C-006].

**Alternatives.** None needed.

**Standard practice.** End-to-end time per pattern for the workflow named in the sentence (P-14).

**Strongest reading.** The whole workflow handles tens of thousands of patterns in hours. The paper states elsewhere (p. 2) that it does not compete on speed, and the Table 2 caption lists the exclusions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.4, p. 5; Table 2, p. 9
- **Would settle it:** An end-to-end time per experimental pattern beside the Rietveld and PQ-Net times.
- **Summary:** The quoted milliseconds leave out compilation and hardware time, which come to about 0.66 s per pattern.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
