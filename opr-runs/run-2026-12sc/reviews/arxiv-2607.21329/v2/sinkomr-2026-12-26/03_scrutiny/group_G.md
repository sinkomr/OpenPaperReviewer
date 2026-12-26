# Phase 3: Group G, Literature bounds and appendices

### G-01: Literature disparity

**Check.** Ateshian et al. [C-006] give about 3×10⁻⁶ against 7×10⁻⁹; Azar et al. [C-007] about 10⁻⁶ against 10⁻⁸; Vool et al. [C-008] an order of magnitude. Pop et al. [C-009] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Confirmed in the sources opened.

### G-02: Bounds for this work

**Claim (verbatim).** "The estimated upper bounds on the QP densities for qubit Q1 in this work are extracted from the background T1 values under the conventional equal-gap assumption." (Table I caption, p. 9)

**Internal evidence.** Table I marks the array value (4×10⁻⁸) with ∗ and the small value (4×10⁻⁷) without. ∗ means a bound from a model with competing loss channels (App. A, method 2); no mark means all relaxation attributed to QPs. Eq. (H1) applied to Fig. 4(a) that second way gives at best 4.5×10⁻⁷ (small), matching, and 9.6×10⁻⁸ (array, at 0.48 Φ0). A competing-loss fit can put the array value below this, but the model used for Q1 is not given.

**Literature.** Not a literature question.

**Alternatives.** Not applicable: the array value can be neither reproduced nor ruled out.

**Standard practice.** State the loss model and inputs for each bound. (P-10)

**Strongest reading.** The small-junction bound follows from the background data; the array bound may follow from an undescribed loss model.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I and caption; App. A; Fig. 4(a); Eq. (H1)
- **Would settle it:** State the competing-loss model, T1 values and flux points behind each bound.
- **Summary:** The small-junction bound reproduces; the array bound relies on a competing-loss model that the paper does not describe for this qubit.

### G-03: Simplified model disparity

**Check.** Refit of Q1 gives 2.0 and 0.40×10⁻⁶ (Table III: 2.1 and 0.4). Q2-Q4 were not refitted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced for Q1.

### G-04: General model across qubits

**Claim (verbatim).** "This model, which assumes the same QP distribution in the small junction and in the junction array, quantitatively captures the main features of ∆Γ↓ while also accounting for the nonzero excitation rates" (Table III caption, p. 17)

**Internal evidence.** In Fig. 10 the dotted excitation curves lie below the orange points by factors of roughly 1.5 to 3 on Q1-Q3, and the IFQ peak is overshot on Q1 and Q3 in part. App. I itself says excitation is only qualitatively accounted for.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** No goodness of fit given. (P-12)

**Strongest reading.** The model captures the two-peak de-excitation profile on four devices and predicts excitation of the right order but too small.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 10; App. I
- **Would settle it:** Residuals and excitation ratios for each qubit.
- **Summary:** De-excitation is followed approximately; excitation is predicted nonzero but well below the data.

### G-05: Recovery mechanism

**Check.** With r⁻¹ = 10-100 ns and x_qp about 10⁻⁶ (the fit gives 3.5×10⁻⁶), 1/(r x_qp) is about 3-30 ms, not strictly much longer than 10 ms, but the recovery in Fig. 8 takes a few milliseconds; trapping is the usual explanation and is worded as likely.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Recombination is at least as slow as, and probably slower than, the few-millisecond recovery.

## Group G summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
