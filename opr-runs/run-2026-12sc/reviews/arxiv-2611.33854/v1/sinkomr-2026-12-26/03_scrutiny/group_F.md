# Group F: Conclusions and outlook

### F-01: A metric for fabrication quality

**Claim (verbatim).** "These results establish the broadband Q distribution as a reproducible metric for qubit fabrication quality." (Abstract)

**Internal evidence.** Within a cooldown and across TC#1–TC#3 on one qubit the distribution repeats well (C-04, C-06). No two processes or materials are compared, so sensitivity to fabrication is not shown. The offset between TC#3 and TC#4 on one qubit (about 17 % of the median) is larger than the copy-to-copy spread the metric resolves (14 %).

**Literature.** A frequency-averaged snapshot predicting a long-time mean was already reported over a narrow range [C-001]; electric-field control reports stable Q values [C-002]. The pooled multi-GHz CDF is an extension of these.

**Alternatives.** Stability may come from averaging many TLS, as claimed, while absolute values still depend on the setup.

**Standard practice.** A comparison metric is normally shown to agree between setups and to separate samples known to differ (P-7, P-10, P-11).

**Strongest reading.** The broadband Q distribution is a much more repeatable descriptor of one tunable qubit in one setup than single-frequency or 50 MHz measurements, and a promising candidate metric.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2–4; C-001; C-002
- **Would settle it:** The same devices measured in two setups, and two processes with a known difference.
- **Summary:** Repeatability is shown for one qubit; cross-setup transfer and sensitivity to fabrication are not.

### F-02: Stationary within and across cycles

**Claim (verbatim).** "we have established the Q distribution pooled from a single broadband Q spectrum as an energy-relaxation metric stationary within and across thermal cycles" (Conclusion)

**Internal evidence.** Within cycles D is 0.03 (1.4 times the floor in TC#3). Across cycles D reaches 0.13 and medians differ by up to 24 % (p. 3; Table S2). The next sentences of the conclusion report that spread and ascribe the larger value to reshuffling, which D-06 finds unestablished.

**Literature.** None beyond D-01.

**Alternatives.** Setup dependence, as in D-01.

**Standard practice.** Stationarity is normally stated with its tolerance (P-12, P-17).

**Strongest reading.** Stationary within a cooldown to about D = 0.03; across cycles the medians agree to 10 % for TC#1–TC#3 and 24 % including TC#4.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3–5; Table S2
- **Would settle it:** As for D-01.
- **Summary:** Holds within cycles; across cycles only within 10–24 %.

### F-03: Alternatives would have masked them

**Claim (verbatim).** "broadband Q distributions resolved coherence differences that single-frequency or narrowband measurements would have masked" (Conclusion)

**Internal evidence.** No single-frequency or narrowband data are shown for the six qubits. The inference rests on the 37–74 % median spreads of one qubit (Fig. 2), larger than the 4–14 % differences in Fig. 4. That qubit is one of the six (Fig. 3 caption).

**Literature.** A narrow frequency average was reported to track long-time means [C-001], so masking is not automatic.

**Alternatives.** Averaging repeated single-frequency or narrowband data over days could reduce their spread.

**Standard practice.** The comparison would be run on the same six qubits (P-7).

**Reply considered (defence pass).** Fig. 2c and p. 3 show that single narrow measurements of equal duration scatter far more than the differences in Fig. 4d, on one of the same qubits. This supports 'would probably have masked' for one-off measurements, so the claim holds in that weaker form.

**Strongest reading.** Given the Fig. 2 spreads, one-off narrow measurements of equal duration would probably have been too noisy to show differences of this size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; Figs. 2, 4
- **Would settle it:** Single-frequency and narrowband measurements on the same six qubits, with equal time.
- **Summary:** A fair inference from Fig. 2, not tested on all six qubits.

### F-04: Costs of the method

**Check.** The need for a tunable qubit and flux line, and longer repetition times for longer T1, follow from the sequence itself.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Evident trade-offs.

### F-05: A faster characterization device

**Check.** A design proposal worded with 'could'; larger TLS coupling broadens features and allows coarser steps. Not tested here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Reasonable as a proposal; untested.

## Group F summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: F-03 set to not headline
