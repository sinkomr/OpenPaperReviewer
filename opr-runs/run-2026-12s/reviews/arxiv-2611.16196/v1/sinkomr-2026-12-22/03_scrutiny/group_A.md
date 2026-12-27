# Group A: Samples, method and controls

### A-01: samples and orientations

**Check.** App. A1 describes samples 23B and 28 and the three orientations of 28; Figs. 2 and 3 and Table I show data for each.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. A1; paper: Table I
- **Summary:** Both MSF samples and all three orientations appear in the data.

### A-02: 31 to 130 modes

**Check.** Figs. 2 and 3 show of order a hundred or more points; markers overlap too much to count exactly, and the circles and squares (CVT) in Fig. 3 number about 30. No table of modes per sample is given (P-13).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3
- **Summary:** Plotted points are consistent with the count; modes per sample are not tabulated.

### A-03: coverage of weight space

**Claim (verbatim).** "This collection of modes densely samples most of the space of induced-current weights" (Introduction)

**Internal evidence.** Fig. 3 shows dense coverage near the b corner, along the edges and in the a-c-rich half. The region w_a ≈ 0.5-0.8 with w_c below about 0.2 is almost empty, and the interior is sparse, with horizontal error bars of ±0.15 to ±0.2.

**Alternatives.** Points lying on the edges (w_i = 0 exactly) may reflect the fit hitting a bound, which the paper does not discuss.

**Standard practice.** A count of modes per region and per sample, and the fit constraints (P-13).

**Strongest reading.** Coverage is much wider than the prior 31 modes, but uneven.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** a table of modes with w_i, uncertainties and whether a bound was active.
- **Summary:** Coverage is broad but has a large empty region and many points pinned to edges.

### A-04: induced-current weights from the resistivity tensor

**Claim (verbatim).** "We are, however, able to use the characteristic anisotropy of the normal state dc resistivity tensor to estimate the fractions of the induced screening currents which flow in each crystallographic direction" (Introduction)

**Internal evidence.** Eq. A1 fits sqrt(Rs Xs) to Σ w_i sqrt(µ0 ω ρ_i/2) with G, X0 and w_i free. In Table II, computed here, sqrt(ρ_b/ρ_a) for the MSF input is 1.05 at 0 K, 1.02 at 3 K, 1.005 at 6 K, 0.97 at 8 K and 0.93 at 10 K; it reaches 0.70 only at 20 K. So w_a and w_b are separated mainly by data well above Tc ≈ 2.1 K, where the MSF bars of Fig. 4 were measured on other crystals (a, b from another batch-28 sample; c from another batch, RRR 14). The temperature range of the fit for this paper's samples is not stated. Ref. [31] fitted 2-20 K for CVT samples [C-001].

**Alternatives.** Correlated fit errors among G, X0, w_a and w_b; a resistivity input that does not match the measured crystal (needle 23B uses bars from the bulky batch 28).

**Standard practice.** Show the fit for MSF modes, the range used, the w_i covariance, and the change in w_i and R0 when ρ_i is varied within its sample-to-sample spread (P-6, P-15). The Fig. 3 error bars (3% degradation of fit quality) do not include resistivity-input error.

**Strongest reading.** The fit separates current along c from current in the a-b plane, since sqrt(ρ_c/ρ_a) ≈ 3.5. The a/b split for MSF samples is weakly constrained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. A1; paper: Table II; paper: Fig. 4; C-001
- **Would settle it:** refits of 23B and 28 with perturbed ρ_a, ρ_b and several fit ranges, with the resulting w_i, G and R0.
- **Summary:** MSF a and b resistivities are nearly equal at low temperature, so the a/b weights are weakly constrained and unvalidated.

### A-05: reactance peak in all data

**Check.** Fig. 1 shows the peak for one mode of sample 28. The statement about all other modes and samples is not shown here; prior CVT reports [C-001, C-005] cover CVT only.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Would settle it:** Xs(T) for all modes, or a tally.
- **Summary:** Shown for one mode only.

### A-06: σ1 falls below Tc

**Check.** In the Fig. 1 inset σ1 peaks near Tc ≈ 2.13 K and falls monotonically below it for that mode.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1 inset
- **Summary:** Visible in the plotted trace.

### A-07: quadratic low-T resistivity

**Check.** Fig. 4 shows the MSF data with dotted fits that are quadratic below 6 K, and Table II gives A and B. No residuals or low-temperature enlargement are shown, so the quality of the quadratic form rests on a coarse plot.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: Table II
- **Summary:** Fits follow the data at the plotted scale.

### A-08: TLS loss unlikely

**Claim (verbatim).** "It is unlikely that two-level system (TLS) loss plays a role in the residual loss described here" (Sec. II B)

**Internal evidence.** Fig. 7c inset shows Q of one sample-loaded mode (8.36 GHz) nearly independent of power from about −37 to −5 dBm at 0.26 K, which argues against a saturable loss for that mode. Fig. 7d shows the empty-resonator Q rising with power at all three temperatures.

**Alternatives.** TLS in the N-grease or oxide on the sample would be present only in the sample run, so background subtraction would not remove it. The text's argument that the effect seen in the empty resonator is not from the sample does not address this. Only one mode is shown, and it is not identified as one of the high-R0 modes.

**Standard practice.** Power dependence of 1/Q_sample for high-loss modes at base temperature (P-4, P-5).

**Strongest reading.** No saturable loss is seen in the one sample mode shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; paper: App. B2
- **Would settle it:** power sweeps of 1/Q_sample for the highest-R0 modes.
- **Summary:** Evidence covers one mode and does not address sample-borne TLS.

### A-09: data openly available

**Check.** Sec. VI says so but gives no repository, link or identifier, and the arXiv listing has no ancillary files (P-1).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. VI
- **Would settle it:** a repository identifier.
- **Summary:** No way to obtain the data is given.

## Group A summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
