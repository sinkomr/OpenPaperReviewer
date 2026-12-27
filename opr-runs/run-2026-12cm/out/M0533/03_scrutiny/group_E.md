# Phase 3: Group E, DLS of the mixture

### E-01: NP2 dominates mixture DLS

**Check.** Fig. 3e: the mixture curve lies close to NP2 (≈ 0.265 vs 0.31 at 0.1 ms; NP1 0.157) and crosses it near 0.26 ms.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Summary:** The plotted curves show it.

### E-02: Scattering bias explains the dominance

**Claim (verbatim).** "This is because DLS is strongly biased toward larger particles due to their greater scattering intensity, making it difficult to resolve the sizes and relative proportions of the two particle populations." (Results, p. 6)

**Internal evidence.** Calculation with the paper's Eq. (2): intensity weight of NP2 = 0.1×110^3/(0.9×70^3 + 0.1×110^3) = 0.30. With the measured NP1 and NP2 curves at 0.1 ms, g1 = 0.396 and 0.557, the predicted mixture is (0.70×0.396 + 0.30×0.557)^2 = 0.197, against ≈ 0.265 measured; the data need a weight near 0.75. The paper's own Fig. 4a puts the 9:1 curve nearer to NP1.

**Alternatives.** A mixture richer in NP2 than stated, aggregates in the mixture, or concentration and interaction effects on diffusion. The tail near 1000 Å in the mixture CONTIN result also points to something else. None is examined.

**Standard practice.** DLS of mixtures at several ratios.

**Strongest reading.** Bias towards large particles exists but is too small, on the stated composition, to give the measured curve.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e, Fig. 4a, Eq. (2)
- **Would settle it:** Verify the mixture composition and repeat DLS on fresh mixtures.
- **Summary:** Eq. (2) predicts far less NP2 dominance than measured.

### E-03: CONTIN shows only a shift

**Check.** The mixture distribution has one main peak between those of NP1 and NP2, plus a weak broad tail.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Summary:** No second main peak is resolved.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
