# Phase 3: Group E, Coupled-state model

### E-01: Model captures normalized trajectories

**Claim (verbatim).** "A minimal phenomenological model coupling a vacancy-related switching variable to a slower Ag-related state captures the main features of the normalized depression trajectories within the measured pulse windows." (Abstract; §IV; Fig. 5a)

The normalized curves in Fig. 5a follow the data. The review re-ran Eqs. S1-S10 with Table S1; it reproduces the plotted main-device metrics (N50 26/27/34, W10-90 103-111, D5 0.89/0.28/0.24), and a second, separately written re-run agrees. The claim is limited to normalized trajectories within measured windows, and holds as so limited.

Caveat for readers: the unnormalized model output is unlike the data. Fraction of the range (Gmax - Gmin) lost by the end of each window: 1.3 V 100 %; 1.5 V 1.1-1.4 %; 1.6 V 5.4 %; 1.7 V 7.7 %. In Fig. 4b every amplitude loses essentially the whole measured range. The model's abrupt regime is a change of order 1 % rescaled to 1. The paper states that a common conductance mapping fails and that longer 1.5 V runs give negative conductance (p. 18, SI p. S6), and §IV keeps to "trajectory shapes"; it does not give this magnitude.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, Eqs. S1-S10, Table S1, §III p. 18, SI p. S6
- **Would settle it:** To claim more than shapes, fit G(N) with one Gmin, Gmax and beta for all amplitudes.
- **Summary:** Rescaled shapes are matched as claimed; the model's 1.5 V conductance change is only about 1 % of its range.

### E-02: Model reproduces the metric trends

**Claim (verbatim).** "Within the measured pulse windows, the fit captures the main features of the trajectories and the trends in the depression metrics shown in Fig. 5." (§III, p. 18)

The squares in Fig. 5b-d follow the data, and the review reproduces them. They are computed after rescaling each simulated trace over its own window. The dip at 1.5 V comes from that window (4-7 pulses): over 130 pulses the model gives N50 25.8 and W10-90 108 pulses at 1.5 V against 26 and 25 at 1.3 V (review calculation), so the fitted dynamics have no 1.5 V minimum of their own. The data's minimum belongs to saturated traces. So the metric values match, but the trend is not produced by the model's voltage dependence. The paper states that a common window weakens or largely removes the width minimum (p. 18, SI p. S6), so this is at most Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b-d, Table S1, §III p. 18, SI p. S6
- **Would settle it:** As for E-01.
- **Summary:** Metric values match, but the model's 1.5 V minimum comes from the short window, as the paper partly states.

### E-03: Held-out prediction, second device

**Check.** Re-running Table S1 for the second device gives predicted W10-90 37.6 and N50 1.45 at 1.35 V, matching the SI (37.50, 1.48). The errors are for normalized curves at one interpolated amplitude. The single-state baseline code is not available.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Numbers reported; W and N50 of the prediction reproduced by the review.

### E-04: Leave-one-trace-out

**Check.** Fig. S8 shows this. For ±1.3 and ±1.5 V the same |V| at the other polarity stays in the fit, so only ±1.6/1.7 V are true amplitude exclusions, as the SI says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. S8.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
