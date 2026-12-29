# Phase 3: Group B: Setup and method

### B-01: Bath temperature

**Claim (verbatim).** "A silica microsphere of diameter 2 µm in water is held in the optical tweezers system as described in Refs. [48, 50] at room temperature T = 293 K." (Sec. III)

**Analysis.** The deposited temperature files give 23.4–23.6 °C and the notebooks normalize each work by kB(T+273). The stated 293 K is not the value used. Works are normalized per run, so no probability changes. The deposit also applies a Faxén wall correction to γ that Sec. II does not mention.

**Checklist.** P-6.

**Strongest reading.** Deposit records 23.4–23.6 °C and the analysis uses T+273 ≈ 296.5 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III; C-009
- **Would settle it:** State the temperature and drag actually used.
- **Summary:** Deposit records 23.4–23.6 °C and the analysis uses T+273 ≈ 296.5 K.

### B-02: Thermalization

**Check.** The companion tutorial (arXiv:2503.20894, Fig. 9) reports that 20 ms lets the position variance settle at λi. A moment-equation estimate of the model gives a 1–3% residual variance deficit after the fastest expansions (about +0.5 point in compression P); noted in the methods analysis, not a finding against the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Tutorial shows the variance settling within 20 ms.

### B-03: Parameter-free simulation

**Claim (verbatim).** "We use the measured stiffness ratios and no adjustable parameter." (Sec. III)

**Analysis.** No parameter is fitted. The ratios used (11.96; scan 5.397–10.911) are about 6% above the ratios of the deposited per-run calibrations (mean 11.24; 5.11–10.25). The deposit README states this for the three main sets (1.3σ at r≈12); the paper does not. Using the per-run ratios moves measured P by up to ±2 points, comparable to or larger than the error bars and the protocol effect at r=12. Their origin is not stated.

**Checklist.** P-2, P-6.

**Strongest reading.** No fit, but the ratios differ from the per-run calibrations by up to 7%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III; C-009
- **Would settle it:** Say how 1.97, 3.89, 11.96 and the scan ratios were measured and show results for the per-run values.
- **Summary:** No fit, but the ratios differ from the per-run calibrations by up to 7%.

### B-04: Error budget

**Check.** Deposit README and notebook 01 implement binomial and threshold-shift terms in quadrature; calibration term exceeds the binomial one in 125 of 136 runs, as the text says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV A; C-009
- **Summary:** Implemented as described; ratio choice is covered under B-03.

### B-05: Data and code availability

**Check.** The deposit holds 136 work and calibration files, notebooks and a README; recomputed probabilities match the paper. Notebooks were read, not re-executed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-009
- **Summary:** Downloaded; 136 runs present and probabilities recomputed.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
