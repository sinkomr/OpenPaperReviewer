# Phase 3: Group B, The SPQR criterion

### B-01: Change of variables to terminal space

**Check.** The Jacobian 1/sqrt(det SᵀS) for a full-column-rank linear map onto its column space is correct.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The Jacobian 1/sqrt(det SᵀS) for a full-column-rank linear map onto its column space is correct.

### B-02: Polytope volume bounded by (2ε)^n

**Claim (verbatim).** "The volume is less than or equal to the volume of the full hypercube (in the event there are no additional constraints)" (p. 11, Eqs. 6–7)

**Internal evidence.** SM Sec. 6 has ΔR = (δB, −δT, 0, δB − δT). The allowed δ region |δT|,|δB|,|δB−δT| ≤ ε is a hexagon of area 3ε². The polytope area in measurement space is sqrt(3)·3ε² = 5.20 ε² > (2ε)² = 4ε². So P(A) = 3ε²/(4μ²) = 0.75 (ε/μ)², while Eq. 7 gives 0.58 (ε/μ)². For square S (N = n) the bound holds with equality.

**Literature.** Not needed: the calculation is elementary.

**Alternatives.** None.

**Standard practice.** Evaluate the δ-space volume directly.

**Strongest reading.** Eq. 7 is exact for square invertible S. For N > n it is not an upper bound. No 5σ verdict in the paper changes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 7; SM Sec. 6
- **Would settle it:** Replace V by the exact polytope volume.
- **Summary:** False for N>n: in the paper's own SM Sec. 6 case the polytope area is 5.20 ε², above 4 ε², so the stated upper bound understates P(A) by 30 %.

### B-03: Φ bounds the likelihood of hidden localized defects

**Claim (verbatim).** "This criterion essentially bounds the likelihood of hidden localized defects arising from quantum Hall breakdown" (Abstract)

**Internal evidence.** Eq. 3 integrates the fault prior over the window: it is P(readings within ε | every arm has a Laplace fault). The prior puts zero probability on a healthy arm, and no Bayes step gives P(fault | readings), so 1 − P(A) is not a confidence that nothing has broken. For one localized fault of scale μ in one arm, the other δ vanish and P(|δ| ≤ ε) ≈ ε/μ, with no n-th power. Using the paper's own ε and μ: device 2.6e-3, 100 Ω 6.7e-3, 1 MΩ 1.1e-3, 1 GΩ 0.057, 1 TΩ 0.021. None reaches 5.7e-7; all five designs or devices fall short of 5σ for a single fault under the paper's own prior. These are pass probabilities given that a fault exists. With a prior fault probability π, the chance of a hidden fault is about π·ε/μ; reaching 5.7e-7 would need π below 2.2e-4 (device), 8.6e-5, 5.2e-4, 1.0e-5 and 2.8e-5. The paper states and measures no π. A shared-shunt fault enters all pair readings equally and gives no spread; only the comparison with nominal (p. 10) could see it.

**Literature.** No source supports the interpretation; none is cited for it.

**Alternatives.** Consistent readings arise from: healthy device; equal faults in all arms; a shared-shunt fault; a fault smaller than ε. The criterion separates only unequal faults larger than ε.

**Standard practice.** A fault-probability statement needs a fault-occurrence model and posterior, or a coverage study with injected faults (P-5, P-18).

**Strongest reading.** Pair readings that agree to ε rule out, deterministically, a fault that shifts some pairs and not others by much more than ε. That is a consistency check, not a probability bound on hidden defects.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. 1–8; SM Secs. 1, 5
- **Would settle it:** A posterior for "at least one faulty element" with a single-fault term and a stated prior probability of fault; or Monte Carlo and hardware tests with one injected fault.
- **Summary:** P(A) is the prior chance that n independent arm faults all fit the window, not the chance of a hidden fault; one localized fault is suppressed only as ε/μ.

### B-04: Larger n means more confidence against localized breakdown

**Claim (verbatim).** "as N and n increase, the SPQR criterion approaches 1, indicating greater confidence against localized quantization breakdown" (p. 9)

**Internal evidence.** (ε/μ)^n → 0 for ε<μ by construction.

**Literature.** None cited.

**Alternatives.** Extra arms add redundancy but each new arm is also a new place to fail.

**Standard practice.** Show the single-fault detection probability against n.

**Strongest reading.** More independent measurements can only tighten a fault bound; the exponential gain applies to the all-arms-faulty hypothesis only.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: Eqs. 1, 8; SM Sec. 5
- **Would settle it:** Single-fault detection probability versus n.
- **Summary:** Φ→1 with n because (ε/μ)^n assumes n simultaneous faults; a single localized fault is no less likely to hide when n grows.

### B-05: ε is the standard deviation and also the acceptance window

**Claim (verbatim).** "corresponding to the standard deviation of the 𝑁𝑁 measurements" (p. 9; SM Sec. 3)

**Internal evidence.** p. 10 requires every |ΔR_k| ≤ ε (deviation from nominal); p. 9 and SM Sec. 3 define ε as the standard deviation, which is blind to offsets. In Fig. 4(c) the points near 0.10 and −0.078 µΩ/Ω lie outside ±0.05. The three pair means (about −0.03, 0.05, −0.04) fall inside, pair 2 at the edge.

**Literature.** None.

**Alternatives.** With Gaussian noise about a third of readings lie outside one standard deviation, so an all-within-σ rule rejects healthy data.

**Standard practice.** A tolerance set from the uncertainty budget, fixed before measurement, would be expected.

**Strongest reading.** ε = 6.45e-4 Ω reproduces the spread of the plotted points (σ ≈ 0.051 µΩ/Ω from ten values). p. 10 and SM Sec. 3 assign offsets to the uncertainty budget, the pair means lie within ±ε, and Φ for the device stays beyond 5σ by Eq. 8 even for ε four times larger. The definition needs stating; no conclusion turns on it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 9–10; Fig. 4(c); SM Sec. 3
- **Would settle it:** State the inputs to ΔR_k and set ε from the budget, independent of the data tested.
- **Summary:** A spread ignores common offsets, while the integral needs |ΔR_k|≤ε against nominal; two plotted runs lie outside ±ε and the combining rule is unstated.

### B-06: Systematic offsets are outside the criterion

**Check.** A correct statement of a limit; the conclusions also note common-mode contributions that elude detection.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A correct statement of a limit; the conclusions also note common-mode contributions that elude detection.

### B-07: 5σ is a reasonable acceptance threshold

**Claim (verbatim).** "the proposal of 5σ appears reasonable, especially since it is also commensurate with confidence in other physical discoveries" (pp. 18–19)

**Internal evidence.** The threshold is chosen by analogy.

**Literature.** [33] not read beyond its record.

**Alternatives.** A threshold could follow from the risk of a wrong calibration.

**Standard practice.** A risk-based justification.

**Strongest reading.** A strict number may be adopted by convention; the analogy does not establish it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 14, pp. 18–19
- **Would settle it:** A threshold derived from the acceptable calibration risk.
- **Summary:** An analogy to discovery thresholds is not a reason: Φ is a prior-volume ratio, not a test-statistic p-value; 5.73e-7 is the two-sided value.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-05
- Registry changes made in this phase: none
