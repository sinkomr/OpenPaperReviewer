# Phase 3, Group C: Hardware execution and throughput

Passages re-read: Abstract; Secs 2.4, 2.6, 2.7 (pp. 5–7); Sec. 3.1 last paragraph (p. 8); Table 2 (p. 9); Sec. 3.2 first paragraph (p. 8).

### C-01: deployment on an IBM quantum computer for both datasets

**Claim (verbatim).** "We demonstrate the practical utility of this approach by deploying the trained network onto an IBM quantum computer to analyse experimental X-ray diffraction computed tomography datasets from a three-phase solid oxide fuel cell containing ca. 10,000 patterns and a four-phase lithium-ion battery containing ca. 20,000 patterns)." (Abstract)

**Internal evidence.** Sec. 2.4 and 2.7 name the backends (ibm_boston, ibm_kingston), the replica layout, shots and Qiskit Runtime; Table 2 gives QPU times for each dataset; Figs 7–9 show maps for 7,879 SOFC and 18,343 battery pixels. The deployment is described concretely and consistently, and nothing in the paper suggests the features were not acquired on hardware. Job identifiers, calibration snapshots or raw counts are not given (P-5), and the data links could not be opened in this run. Two qualifications that do not change the claim: the SOFC count is 7,879, not "ca. 10,000" (C-05); and the SOFC calibration features came from a different backend (ibm_boston) from the SOFC experimental features (ibm_kingston) (Sec. 2.7), a point taken up under C-06. "Practical utility" is judged under F-06 and F-07.

**Literature.** Not applicable.

**Alternatives.** None that the paper's description leaves open for the fact of deployment.

**Standard practice.** Hardware experiments usually report backend, date, calibration data and job identifiers (P-5); here only the backend names are given. Optional for the claim as written.

**Strongest reading.** The pipeline was run on IBM hardware for one XRD-CT slice of each device, about 8,000 and 18,000 masked patterns, plus 20,000 simulated calibration patterns each.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Secs 2.4, 2.7; Table 2; Figs 7–9
- **Summary:** Hardware deployment on both datasets is described concretely and consistently; counts are approximate (C-05).

### C-02: 38,343 patterns in 64 minutes

**Check.** 20,000 + 18,343 = 38,343 (Sec. 2.4). Calculation: 38,343 patterns × 4 parts = 153,372 circuit executions × 28 shots ≈ 4.3 × 10⁶ shots in 3,840 s, ≈ 1.1 × 10³ shots s⁻¹ including overheads, a rate a superconducting processor can plausibly sustain (judgement, no source opened). Table 2 says the time excludes queueing, compilation (≈ 6 h, Sec. 2.4) and download, and the text says so too.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4, p. 5; Table 2
- **Summary:** The count adds up and the implied shot rate is plausible; exclusions are stated.

### C-03: QPU feature acquisition took 47 and 64 minutes

**Check.** Matches Table 2 (47 min 13 s; 64 min). The paper states what the times exclude (Table 2 caption). "Only" is a judgement the paper is entitled to, given its own disclaimer that it does not compete on speed (p. 2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2, p. 9
- **Summary:** The stated QPU times match Table 2, with exclusions stated.

### C-04: inference in milliseconds shows the throughput of the hybrid approach

**Claim (verbatim).** "Downstream inference across complete tomographic image masks was executed virtually instantaneously (1.3 ms for 7,879 patterns in the SOFC dataset and 14.0 ms for 18,343 patterns in the battery dataset), underscoring the practical throughput of the hybrid approach for large-scale XRD-CT data evaluation." (Sec. 3.1, p. 8)

**Internal evidence.** The milliseconds are the classical heads only (Table 2, step 4). Every experimental pattern must first pass through the QPU stage. Calculation for the battery: (≈ 6 h compilation + 64 min QPU) / 38,343 patterns ≈ (21,600 + 3,840) s / 38,343 ≈ 0.66 s per pattern, against ≈ 0.8 µs per pattern for the heads, so the heads account for about one part in 10⁶ of the per-pattern time. The throughput of the hybrid approach is set by the QPU and compilation stages, not by step 4. The paper states elsewhere that it does not claim speed superiority (p. 2).

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** End-to-end time per pattern, with what is excluded (P-14).

**Strongest reading.** Once QPU features exist, the classical heads are negligible in cost; the hybrid pipeline's throughput is ≈ 1 pattern s⁻¹ including compilation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2; Sec. 2.4, p. 5
- **Would settle it:** an end-to-end time per pattern, including compilation and queueing.
- **Summary:** The milliseconds are the classical heads; end-to-end is ≈ 0.7 s per pattern, set by compilation and QPU.

### C-05: "ca. 10,000" SOFC patterns

**Claim (verbatim).** "Processing the ca. 10,000 experimental powder diffraction patterns through the IBM quantum processor yielded spatial reconstructions of phase distributions across the monolithic device cross-section." (Sec. 3.2, p. 8)

**Internal evidence.** Table 2 and Sec. 3.1 give 7,879 masked SOFC patterns; the reconstructed image is 147 × 147 = 21,609 pixels (Sec. 2.6.1). "ca. 10,000" overstates 7,879 by 27 %; the abstract repeats it. The battery's "ca. 20,000" against 18,343 is a fair rounding.

**Literature.** Not applicable.

**Alternatives.** The QPU run may have included unmasked pixels; nothing says so.

**Standard practice.** One count throughout (P-16).

**Strongest reading.** About 8,000 SOFC patterns were processed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table 2, p. 9; Sec. 2.6.1, p. 6
- **Would settle it:** the number of SOFC patterns actually run on hardware.
- **Summary:** Table 2 gives 7,879 SOFC patterns, not ca. 10,000.

### C-06: saved statistics allow quick transfer to another backend

**Claim (verbatim).** "The saved statistics allow the model to adapt quickly after transfer to another quantum computer or hardware recalibration, reducing the need for full retraining." (Sec. 2.5, p. 6)

**Internal evidence.** Sec. 2.7 reports that the SOFC calibration corpus ran on ibm_boston while "the SOFC cross-backend calibration subset and experimental XRD-CT inference" ran on ibm_kingston, but the size of that subset, the heads it produced and any comparison of performance before and after transfer are not reported. Head retraining times are given (Table 2), which shows retraining is fast, not that fixed PMN statistics transfer. The PMN statistics are "fixed" and "used without modification" (Sec. 2.5), which would, if anything, work against adapting to a recalibrated device.

**Literature.** None cited.

**Alternatives.** Transfer may need new PMN statistics or full head retraining; nothing distinguishes these.

**Standard practice.** Show performance on a second backend with and without recalibration (P-5, P-26).

**Strongest reading.** Retraining the heads takes seconds to minutes (Table 2).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.5, p. 6; Sec. 2.7, p. 7; Table 2
- **Would settle it:** test metrics on ibm_kingston features using heads and PMN statistics fitted on ibm_boston, and after recalibration.
- **Summary:** A cross-backend subset is mentioned but no transfer result is reported.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
