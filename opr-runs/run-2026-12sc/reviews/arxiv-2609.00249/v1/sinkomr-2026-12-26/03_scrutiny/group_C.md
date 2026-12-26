# Group C scrutiny

### C-01: The Haar-like filter

**Claim (verbatim).** "The difference between successive median values is then calculated, producing a filter response analogous to that of a Haar filter." (Sec. 3.2, p8)

**Internal evidence.** Fig. 4 shows filter peaks equal to the full step (about 4.5×10^5, and 9.4×10^5). A moving median of a monotone transition spread over several samples is still spread over them, so a one-sample difference would reach only the step per sample. Fig. 6 shows tree points at intermediate levels inside transitions.

**Literature.** Not applicable.

**Alternatives.** The transitions could be a single sample long, or the difference could be taken at a lag of about the window length; the text does not say which (P-11).

**Standard practice.** State the lag.

**Strongest reading.** A median-difference filter marks the steps, as Fig. 4 shows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2; Figs. 4, 6
- **Would settle it:** State the lag used, or plot one transition at sample resolution.
- **Summary:** Filter as worded may not reproduce full-height peaks.

### C-02: Minimizing missed jumps

**Check.** No missed-jump rate is measured and no injected or hand-labelled data are used (P-18); a threshold of 2–3×10^5 ADU is below one quantum but nothing shows how often a jump is missed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.2; Sec. 4
- **Would settle it:** Inject steps of one and two quanta into jump-free timestreams and report the recovered fraction.
- **Summary:** No false-negative measurement.

### C-03: DBSCAN settings perform well

**Check.** With min_samples = 1 in one dimension, DBSCAN merges indices closer than eps. No performance figure is given (P-18).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.2
- **Would settle it:** Hit and false-alarm rates against labelled jumps.
- **Summary:** No measure of performance.

### C-04: Thresholds perform robustly

**Check.** Table B1 lists three settings; Appendix B says there is no single optimum and values are adjusted per dataset. No scan of results against parameters is shown (P-13).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Appendix B
- **Would settle it:** Event counts and amplitudes across a grid of the four parameters.
- **Summary:** Robustness asserted, not shown.

### C-05: Rejecting false positives

**Claim (verbatim).** "This two-stage approach (Haar filter detection followed by decision-tree baseline modeling) allows the identification of genuine flux jumps while rejecting false positives." (Sec. 3.3, p13)

**Internal evidence.** Fig. 6 shows one detector where short tree segments inside transitions are removed by the duration filter. No example, count or rate shows a false candidate from the first stage being rejected. The amplitude filter merges levels differing by less than thr_amp, by construction. Fig. 8 contains many events far from any multiple of the quantum (reviewer's count: 17 % of 2025 events more than 0.2 quanta away), which are either poorly measured jumps or false detections; the paper does not separate them.

**Literature.** Change-point work normally scores detectors by precision and recall against labelled or simulated changes [C-007].

**Alternatives.** Sky or atmosphere steps during sky dips, glitches and drifts could pass the amplitude cut (P-8).

**Standard practice.** An injection test or a labelled sample is needed for this claim (P-7, P-18).

**Strongest reading.** The duration and amplitude filters remove intermediate tree segments and level changes below the threshold.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6; Figs. 7, 8
- **Would settle it:** Precision and recall on timestreams with injected jumps, and a labelled sample of real candidates.
- **Summary:** Removal of intermediate segments is shown; rejection of false detections is not measured.

### C-06: Precise jump boundaries

**Claim (verbatim).** "It also yields precise onset and termination times, which are essential for subsequent correction." (Sec. 3.3, p13)

**Internal evidence.** Figs. 5 and 6 show marks at the visible steps on a 1000 s axis. Boundaries come from samples within about 10^2 ADU of a segment value (p12). With a scatter near 10^4 ADU (Table 2), a Gaussian sample falls in ±100 ADU with probability 0.008, so the typical distance to the first such sample is about 125 samples (reviewer's estimate; about 0.8 s at 157 Hz, assuming white noise). The value may be misprinted.

**Literature.** Not applicable.

**Alternatives.** Marks look right at plot scale even if wrong by a second (P-11).

**Standard practice.** Boundary errors need a known truth, or at least sample-scale zooms.

**Strongest reading.** Boundaries are located to within what a full-length plot can show.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3; Table 2
- **Would settle it:** Zoomed transitions with marks, and the tolerance with its unit.
- **Summary:** Precision is not quantified and the stated tolerance looks too tight.

### C-07: Tree depth rule

**Check.** The rule is a definition of the method. A depth K tree allows up to 2^K leaves, so the later filters do the pruning; Fig. 6 shows the result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A stated setting, illustrated in Fig. 6.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
