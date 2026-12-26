# Phase 3: Group B: Micromagnetic model

### B-01: Transverse field profile

**Check.** Fig. 3b shows nine periods with these extrema. Model result with stated parameters; no mesh-convergence test (cells 4 nm, exchange length 4.05 nm).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** The plotted profile matches the statement.

### B-02: Edge enhancement

**Claim (verbatim).** "Thus, the field magnitude reaches approximately 365 mT near the left edge for the negative scan and near the right edge for the positive scan, while it is reduced at the opposite edge." (Sec. III A, p. 5, Fig. 3c)

**Internal evidence.** Fig. 3c shows the two tracked profiles. The sign of the correction follows from σm = M·n for remanence along −x, which was checked by hand.

**Literature.** Same construction as [23] (about 280 mT there) [C-002].

**Alternatives.** The edge value depends on where the last tracked point lies and on the cell size; no convergence test is shown.

**Standard practice.** The simulated remanent fraction is not compared with the measured 0.65 and 0.5 Ms (P-15).

**Strongest reading.** A coherent in-plane remanence gives edge fields of opposite sign, a few hundred mT in this model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** The asymmetry follows from the edge magnetic charges and is shown.

### B-03: Robustness across two calculations

**Check.** [23] was read: about 160 mT interior and 280 mT edges with 128 nm period [C-002]. Both use one code and one construction, which supports only qualitative robustness, as worded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-002
- **Summary:** The earlier calculation read here shows the same qualitative features.

### B-04: Magnetostatic basis for polarity reversal

**Check.** Follows from linearity of magnetostatics. It assumes the reversed remanent state mirrors the original.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5
- **Summary:** Reversing M reverses the sign of the edge charges by symmetry.

### B-05: Self-field is small

**Check.** (µ0 × 1 mA/(2π × 4.5 µm)) × [ln(900) + 1] = 0.347 mT, so 1.7 mT at 5 mA against hundreds of mT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 7
- **Summary:** Recomputed as 0.35 mT/mA.

## Group B summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
