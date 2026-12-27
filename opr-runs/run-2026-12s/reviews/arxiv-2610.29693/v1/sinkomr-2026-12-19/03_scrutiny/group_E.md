# Group E: Identifiability analysis

### E-01: At least three independently observable combinations

**Claim (verbatim).** "An identifiability analysis shows that the directional ZGV measurements provide access to at least three independently observable combinations of the stiffness tensor components" (Abstract)

**Internal evidence.** Table 2 and Sec. 4.4: for the FH and RX orthorhombic tensors (9 independent entries) the normalised sensitivity matrix of f_ZGV(α), 19 angles from 0° to 180°, has rank 6 at a singular-value threshold of 10⁻⁶ and rank 3 at 2×10⁻² (condition numbers 36 and 30; Table 2 and App. B do not say whether the thresholds are relative to the largest singular value). The analysis is a local linearisation around the Hill tensor with thickness and density treated as known. It is a model calculation, with no inversion of measured data and no noise model. I could not recompute it (no implementation supplied to this review), but its rank is as expected: for an orthorhombic plate f_ZGV(α) is a smooth, π-periodic function dominated by the mean, cos 2α and cos 4α terms, so three combinations at a coarse threshold is what one expects.

What "practical" means is not shown: the threshold 2×10⁻² is said to account for "the limited precision of experimental measurements" but is not tied to the measured precision (≈ 0.1 % in f, Fig. 5b) or to a parameter prior. A reviewer's estimate from App. B (Eq. B.3: relative change of f per relative change of a parameter): scaling all stiffness entries by (1+ε) scales f by (1+ε/2), so every row of the normalised matrix sums to 0.5 and, for 19 angles, σ₁ ≥ 0.5·√19/3 = 0.73. With the stated condition numbers (35.7 FH, 30.0 RX) the third singular value is then σ₃ = σ₁/κ ≥ 0.020 (FH) and ≥ 0.024 (RX), at or near the 2×10⁻² cut-off. For uncorrelated relative noise s in f, a combination is resolved to about s/σ₃ (1σ): 1.8–5 % at s = 0.1 % (σ₁ between 0.73 and about 2) and 5–15 % at s = 0.3 % (FH repeatability). That is access, at a resolution that is useful against texture changes of several per cent and marginal against stiffness changes of 1–2 %; the numbers depend on the noise model and on σ₁, which the paper does not give. Whether the third combination is observable in real data at that resolution is not shown; the third singular value sits near the cut-off, so the rank is sensitive to it; the cos 4α component in the measured curves is small (Fig. 5, Fig. 10).

**Literature.** Method after Tarantola [44] (C-012, metadata only); the isotropic and silicon cases are said to be consistent with [22] (Clorennec et al., abstract read in Phase 7, C-007; it concerns the S1 minimum and isotropic plates) and [30] (not opened).

**Alternatives.** None for the arithmetic; the open point is the threshold.

**Standard practice.** Relate the threshold to the noise and parameter ranges, and test on synthetic or real data by inversion with confidence intervals (P-31, P-3).

**Strongest reading.** In a linearised model analysis at a relative singular-value cut-off of 2×10⁻², the directional f_ZGV(α) carries three independent combinations of the stiffness tensor (rank 3 of 9), conditional on known thickness and density; resolution at the measured precision is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.4 p. 10, Table 2 p. 11, App. B
- **Would settle it:** Invert one measured f_ZGV(α) curve for three combinations with uncertainties from the measured scatter, or tie the threshold to a stated noise level.
- **Summary:** Rank 3 follows at a 2×10⁻² cut-off in a linearised model; the cut-off is not tied to the measured precision and no inversion of data is shown.

### E-02: Practical rank 3 for ZGV, 4 with c_L

**Check.** Table 2 gives for FH and RX: ZGV 3 (35.7 / 30.0), ZGV + c_L 4 (37.7 / 31.8) at the practical threshold, and 6 / 7 / 9 at 10⁻⁶ across the three modalities; text and conclusion agree with the table ("3 of 9", "6 or 7"). Silicon (3 independent entries) and isotropic steel (2) rows are consistent with their text (full rank only with c_SAW for silicon at the practical threshold; ≥ 2 modalities for isotropic). One additional modality (c_L) adding exactly one combination is plausible since c_L is a single number. Not recomputed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Text, conclusion and Table 2 agree on ranks 3 and 4; the values were not recomputed.

### E-03: Texture changes that ZGV sees and c_L does not

**Check.** A direct consequence of rank 3 against rank 1 (c_L alone): the null space of the c_L sensitivity contains directions that change f_ZGV(α). Stated with "may", and the paper's own table (ZGV 3, ZGV + c_L 4) supports it in the sense of the null space; not tested on a real texture change.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the stated null space; hedged with "may".

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
