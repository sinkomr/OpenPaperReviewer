# Group B: search and selection

### B-01: size of the search space

**Claim (verbatim).** In the registry. (Abstract; p. 9)

**Internal evidence.** The text gives ~20 trillion (2 x 10^13) three times. Fig. 1A prints "~ 200000000000000 candidate space", 15 digits, which is 2 x 10^14. The grid (step sizes, ranges) that would fix the number is not given.

**Alternatives.** A typing error in either place.

**Standard practice.** State the grid (P-16).

**Strongest reading.** A very large space was sampled, about 250,000 candidates per round.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1A; paper: p. 9
- **Would settle it:** the grid definition.
- **Summary:** Fig. 1A shows a space ten times larger than the text.

### B-02: what Ψ selects for

**Claim (verbatim).** In the registry. (p. 20)

**Internal evidence.** Eqs. 1–5 define Ψ, but λ, k, S_mid and the enthalpy and radius data are not given, so it cannot be computed. σ²(ΔH) carries units of enthalpy squared while σ²(Φ) is normalised, so the sum depends on the units and on λ. No result tests Ψ: no synthesis below the 0.87 threshold, no comparison with selection by LaSAN alone, and no correlation of Ψ with phase purity or with cation rearrangement. The text defines the quantity z/r and calls it cationic potential; the cited work introduces "cationic potential" for predicting stacking [C-013], of which only the abstract was reachable.

**Literature.** Ref. 36 supports the idea that a potential-based descriptor can predict stacking; it does not test Ψ [C-013].

**Alternatives.** Single-phase products may come from the synthesis window and the narrow Na range (0.66–0.70) whatever Ψ is.

**Standard practice.** An ablation or a negative control for a selection rule (P-6).

**Strongest reading.** Ψ is a heuristic that was used to prune candidates.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 19–20; C-013
- **Would settle it:** synthesis of high-performance predictions above and below the Ψ threshold, with the constants published.
- **Summary:** Ψ is never tested against its stated aims and cannot be computed from the paper.

### B-03: Ψ filter leaves about 400, four made

**Check.** A statement of procedure; four samples per round appear in Table 1. The rule that picked four of about 400 is not given (P-22).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Procedural statement consistent with Table 1; the final choice rule is unstated.

### B-04: predicted front moved between rounds

**Check.** Fig. 3D marks (180, 90) for round 1 and (200, 90) for round 3. These are model predictions; a change between them reflects the updated model, not a measured gain. The claim says "predicted".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** As a statement about predictions it matches Fig. 3D.

### B-05: progression shows strategic exploration

**Claim (verbatim).** In the registry. (p. 10, Fig. 3E)

**Internal evidence.** Fig. 3E is a UMAP projection; distances in it are not quantitative. R3-4 lies next to R2-1 and R3-1.

**Alternatives.** Random or greedy selection from the same filtered pool could give a similar picture.

**Standard practice.** A comparison with a baseline strategy (P-6).

**Strongest reading.** Later candidates lie in different regions of the projection from the literature data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3E
- **Would settle it:** a measurable definition of exploration compared with a baseline search.
- **Summary:** "Strategic" is not testable from a UMAP picture.

### B-06: all twelve phase-pure P2

**Claim (verbatim).** In the registry. (p. 10)

**Internal evidence.** The patterns and refinements are in figs. S15–S26 and tables S1–S12, which are not supplied. The only patterns shown are Fig. 5A, for R3-4 and the Cu-free control.

**Alternatives.** Minor impurity phases common in multi-element sodium oxides.

**Standard practice.** Observed, calculated and difference curves with fit indices (P-26) [C-003].

**Strongest reading.** R3-4 is predominantly P2.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 25
- **Would settle it:** the supplementary patterns and refinement tables.
- **Summary:** The evidence is entirely in supplementary material that was not supplied.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
