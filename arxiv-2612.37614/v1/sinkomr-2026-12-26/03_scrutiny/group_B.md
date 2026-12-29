# Phase 3: Group B, Autonomous method

### B-01: Acquisition function

**Check.** The acquisition rule, kernel (SI S1) and motion constraint are stated. One consequence, taken up under H-type claims, is that measured values affect point selection only through hyperparameters.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.4, SI S1–S3
- **Summary:** Clearly described, with kernel given.

### B-02: Reuse of sampled points

**Check.** The sampled circles in Figs. 4 and S8 fill the domain fairly evenly, so refitting them post hoc is legitimate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4, S8
- **Summary:** The points cover the domain without evident selection on value.

### B-03: Real-time model quality

**Check.** Fig. S3 shows the stripes and out-of-range fits; Fig. S6 shows the same for GIWAXS. The paper states this openly. It also means the models that chose the points during the runs did not describe the data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. S3, S6
- **Summary:** Figs. S3 and S6 show the striped real-time models.

### B-04: Efficiency of exploration

**Claim (verbatim).** "This approach enables efficient exploration of irreversible materials transformations and provides informative data for machine-learning-guided materials design." (Abstract)

**Internal evidence.** Each run collected about 70 points in 2 h. No grid, random or space-filling comparison is given. The acquisition is posterior variance (Sec. 2.4), which the paper says depends mainly on where points were measured (Sec. 2.5). The real-time models were striped (Figs. S3, S6), and useful maps came from post-hoc refitting. No machine-learning use of the data is shown.

**Literature.** Refs. [10]–[16] are cited for autonomous methods generally, not for efficiency in this problem.

**Alternatives.** A pre-planned space-filling sequence under the same stage-speed constraint could give equivalent maps.

**Standard practice.** P-7, P-22: no baseline.

**Strongest reading.** An autonomous loop collected a well-spread set of (t, T) points on an irreversibly evolving film. Gradient heating with in-situ measurement covers (t, T) on one film in about 2 h, which is efficient beside separate anneals; what the autonomous selection adds over a fixed sequence is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4, 2.5, Figs. S3, S6
- **Would settle it:** Replay or repeat against a space-filling or grid design with the same budget, scored on a stated error of the reconstructed maps.
- **Summary:** Exploration with about 70 points per run is shown; greater efficiency than a fixed design is not.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
