# Group A: Context and prior work

### A-01: T1 distribution and logical error

**Check.** Asserted without a citation. That qubit T1 limits gate fidelity, and so error rates, is established; the opened source says T1 directly limits gate fidelity [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established dependence of error rates on T1.

### A-02: Reported T1 is not reproducible

**Check.** T1 fluctuation from near-resonant TLS and the resulting doubt about whether reported values are typical are stated in [C-005]. The generalisation about what reports 'focus on' is the authors' reading of the field and is not counted here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Prior benchmarking work reports the fluctuations and the reporting problem.

### A-03: TLS origin, dynamics, reshuffling

**Check.** [C-004] attributes the largest fluctuations to TLS spectral diffusion, tentatively explained by interacting defects; [C-006] reports that warming to room temperature rearranges defect frequencies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Cited sources report what is stated.

### A-04: Prior methods need long measurement times

**Claim (verbatim).** "These methods, however, require long measurement times per qubit" (p. 1)

**Internal evidence.** Asserted; no duration is given for any prior method, nor for the paper's own sweeps (P-23).

**Literature.** The sentence covers the AC-Stark, SWAP and electric-field methods of refs. 13 and 17–20. The preprint of ref. 20 says its electric-field control replaces hundreds of hours of measurements with ones spanning several minutes [C-002]. Ref. 13 reports that a single frequency-averaged snapshot of about 20 minutes correlates with the nine-month average (R of 0.76 to 0.84) [C-001]. Ref. 17 reports a swap scan of about 20 minutes, which it repeats over 24 hours [C-007]. The published version of ref. 20 was not opened (the publisher returned HTTP 503) and its title differs from the preprint's.

**Alternatives.** The sentence may mean the repeated sweeps over many hours of the previous sentence. That describes how some of the cited studies were run (ref. 17 over 24 hours), not what the methods require: the preprints of refs. 13 and 20 both present a shorter route as their result.

**Standard practice.** A comparison of methods would give the duration of each.

**Strongest reading.** Some cited studies repeated sweeps over many hours. At least two cited methods are reported as fast.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-001; C-007; paper: p. 1
- **Would settle it:** Stating the duration of one broadband sweep next to those of refs. 13 and 20.
- **Summary:** Two of the cited methods report minutes-scale measurements.

### A-05: Prior work used frequency averages

**Check.** [C-001] correlates a long-time T1 average with a frequency-averaged snapshot and [C-002] reports time-stabilised mean T1 and also distributions per qubit. The focus on averages is a fair description; neither pools a multi-GHz sweep into a CDF.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited methods report mainly frequency- or time-averaged T1.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: A-04 split into A-04 and A-05
