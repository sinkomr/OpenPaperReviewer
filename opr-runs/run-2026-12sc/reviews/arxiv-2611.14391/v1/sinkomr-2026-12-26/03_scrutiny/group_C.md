# Phase 3: Group C, Single-shot reset performance and temperature

### C-01: Residuals after 400 ns reset

**Claim (verbatim).** "A 400-ns reset pulse yields residual excited-state populations of 0.29% and 0.67% for qubits initialized in |g⟩ and |e⟩, respectively." (Abstract; conclusion)

**Internal evidence.** Fig. 3b and p. 4 give medians 0.29% (IQR 0.17-0.46) and 0.67% (0.47-1.75) with threshold fixed from no-reset data; Q0 example 0.18% and 0.37%. 0.29% of 8192 is 24 counts (about +/-20% counting error per qubit). The body calls them assignment probabilities; the abstract calls them populations.

**Literature.** Kim et al. (C-004) invert a confusion matrix and herald; neither is done here.

**Alternatives.** Readout error could shift values in either direction: false |e> assignment raises them; decay during readout lowers them (second order at this level). |f> population is not resolved by a two-state threshold.

**Standard practice.** Confusion-matrix correction and three-state readout (P-9); these refine rather than overturn a sub-percent result.

**Strongest reading.** After a 400 ns pulse the median probability of reading |e> is below 1% for both preparations.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, p. 4
- **Summary:** Direct single-shot result; values are uncorrected median assignment fractions.

### C-02: 30 mK bath temperature

**Claim (verbatim).** "with an effective bath temperature of 30 mK" (Abstract, sentence 5; p. 4)

**Internal evidence.** With pe/pg = exp(-h f/kB T): 0.29% at 3.724 GHz gives 30.6 mK (IQR 0.17-0.46% gives 28.0-33.2 mK). The same formula applied to the |e>-prepared residual 0.67% gives 35.8 mK. If the qubit had equilibrated with a bath, the two preparations would agree. The paper lists its assumptions (equilibration over 8 T1reset, no readout bias, no change before readout) on p. 4; the abstract states 'effective bath temperature' without them.

**Literature.** No independent thermometry is offered.

**Alternatives.** Residual excitation from non-exponential relaxation, spurious modes (paper's own suggestion), readout error, |f> population.

**Standard practice.** Correct readout error, check independence from initial state and pulse length, or use an e-f Rabi population measurement (P-10).

**Strongest reading.** Qubit excitation after reset from |g> corresponds to about 30 mK at most under the stated assumptions, if readout error only adds counts; the bath temperature itself is not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 3b
- **Would settle it:** Residual population versus reset duration to a plateau independent of initial state, with readout correction.
- **Summary:** A nominal population-equivalent temperature from one uncorrected median; the |e>-prepared data give about 36 mK.

### C-03: Assignment statistics

**Check.** Text, caption and Fig. 3b agree within reading precision; 20 qubits.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Measured, with spread, and consistent with the caption.

### C-04: Cause of the e-prepared tail

**Check.** Ref. [32] (C-004) reports long-lived resonances crossed during flux tuning. Stated as "could partly"; no dedicated test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 2a; C-004
- **Summary:** A hedged and plausible mechanism, untested.

### C-05: Reset efficiency

**Check.** 1 - 0.67/94.74 = 99.29%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4
- **Summary:** Consistent with the medians.

### C-06: Lower temperature and excess over base

**Check.** 46.2 and 30.6 mK recompute. They refer to different frequencies and dominant relaxation channels, so the comparison suggests but does not test the explanation; the wording is "could" and "may".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: p. 4
- **Summary:** Hedged; compares different frequencies and bath channels.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
