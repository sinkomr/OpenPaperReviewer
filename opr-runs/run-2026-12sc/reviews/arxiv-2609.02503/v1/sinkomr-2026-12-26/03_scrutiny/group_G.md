# Group G: Novelty and generality

### G-01: TES put on equal footing for the first time

**Claim (verbatim).** "it also puts energy-resolving detectors such as transition-edge sensors – whose efficiency and resolution contributions have not previously been disentangled – on equal footing with multiplexed click-based detectors for the first time." (Abstract, p. 1)

**Internal evidence.** The claim of priority is not argued beyond p. 3.

**Literature.** Humphreys et al. model the TES response as Gaussian elements weighted by loss, estimate the system efficiency from them, and plot one confidence measure for the TES and a time-multiplexed detector [C-004].

**Alternatives.** The exact product of Eq. (6) and its diagonal may not have been written in this form before.

**Standard practice.** A claim of priority needs the prior art discussed (P-8).

**Strongest reading.** The paper gives one particular composition and applies it to three data sets.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** Discuss [C-004] to [C-006] and state what is new.
- **Summary:** A 2015 TES tomography study separated loss from response and compared with a time-multiplexed detector.

### G-02: Applies to any graded output

**Claim (verbatim).** "it applies wherever a detector's output retains any gradient of confidence about the true photon number." (Conclusion, p. 24)

**Internal evidence.** Only the TES is processed with Eqs. (4)-(6); for the other two the published tomography diagonal is used. The diagonal element is defined for any detector; the accept-region step needs per-event likelihoods.

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** No other reading changes the outcome.

**Standard practice.** Checklist items P-10 apply.

**Strongest reading.** Any detector with a known confusion matrix has diagonal elements; those with per-event analogue output also admit rejection.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 19-22
- **Would settle it:** Show the construction on a second data set.
- **Summary:** The diagonal of a confusion matrix is general; the composition was carried out only for the TES.

### G-03: No rejection for multiplexed detectors

**Claim (verbatim).** "A detector based on multiplexing many on/off elements (an MSPD), by contrast, has already compressed its determination into a single integer, and this room for rejection is absent in principle." (p. 14)

**Internal evidence.** Collisions leave no trace, as said. The device of [31] sums pixels in series and assigns photon number from pulse-amplitude Gaussian peaks [C-003], so readout-overlap errors can be rejected.

**Literature.** [31] histogram of amplitudes with distinct Gaussian peaks [C-003].

**Alternatives.** No other reading changes the outcome.

**Standard practice.** Checklist items P-9 apply.

**Strongest reading.** Collision errors of an array cannot be rejected from its output.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; paper: p. 14
- **Would settle it:** Restrict the statement to collision errors.
- **Summary:** True for collisions; the cited device reads an analogue amplitude with noise that can be thresholded.

## Group G summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
