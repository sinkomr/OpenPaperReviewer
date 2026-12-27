# Group B: Electronic structure (DFT)

### B-01: Calculated gap versus measured

**Claim (verbatim).** "predicts an indirect band gap (Eg) of 1.2 eV as shown in Figure 1b, similar to measured and reported values" (p. 4)

**Internal evidence.** Fig. 1b/1c show a gap that I read as ≈1.15 ± 0.1 eV (VBM ≈ −0.75 eV, CBM ≈ +0.4 eV relative to E_F; read from the enlarged panel), consistent with the stated 1.2 eV. The "measured and reported values" are not quoted; the paper cites [5] (not opened, C-009).

**Literature.** Reference [17], opened, gives an indirect gap of 1.6 eV [C-001], 0.4 eV (33%) above the paper's 1.2 eV: 1.6 − 1.2 = 0.4 eV; 0.4/1.2 = 0.33. PBE typically underestimates gaps (standard knowledge, not checked in this run), so a difference is expected; "similar" understates it ([24] likewise gives ≈1.1 eV at the PBE level and cites ≈1.6 eV from tunnelling and hybrid calculations [C-013]), and the pump-accessible window used in the BSE cutoffs (2.0, 2.5, 3.1 eV) is defined relative to this gap.

**Alternatives.** Not applicable.

**Standard practice.** Compare with the measured gap by value and say how the calculated gap differs (P-14, P-27).

**Strongest reading.** The calculation gives an indirect gap near 1.2 eV, about 0.4 eV below the 1.6 eV reported in [17].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 1; C-001, C-013
- **Would settle it:** state the measured gap and use it (or a corrected gap) in the cutoff definitions.
- **Summary:** DFT gap is 1.2 eV; the reported value in [17] is 1.6 eV, so "similar" is loose.

### B-02: Indirect gap between Γ and T

**Check.** Fig. 1c shows the valence maximum at the Γ end of the path and the lowest conduction states in the T–Y–V region. The statement agrees with the figure and is attributed to [24], which was opened in Phase 7 (arXiv:2401.14312): "an indirect band gap between the valence band maximum at Γ [k = (0, 0, 0)] and the conduction band minimum at T2" [C-013].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c, p. 4; C-013
- **Summary:** Matches the shown DFT bands and the cited theory paper, which was opened.

### B-03: Where the hole states sit

**Claim (verbatim).** "the hole states have strong Re orbital contributions, particularly near the top of the valence bands" (p. 9)

**Internal evidence.** Fig. 1c colours the top valence bands mostly blue (Re), with red (Se) patches at Γ and some other points; no numerical orbital weights are given. In the next paragraph the paper argues that "the Γ point at the top of the VB … has increasing contributions from Se atoms (Fig. 1c)" (p. 9). Both statements need numbers: the relative Re/Se weight of the VB top at Γ versus of the deeper valence states from which holes start is the quantity that decides the "transfer" argument (E-03).

**Literature.** [17] and [40] discuss band flattening and polaronic narrowing of the valence band edge at room temperature [C-001, C-006]; a 0 K DFT weight map may not describe thermally dressed holes.

**Alternatives.** None specific; the issue is quantification.

**Standard practice.** Report orbital-projected weights as numbers (P-17).

**Strongest reading.** In the DFT bands Re dominates most of the upper valence manifold, with Se admixture rising at some k-points including Γ; no quantitative Re/Se weight is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, p. 9
- **Would settle it:** Re and Se projected weights in the energy windows used for the cutoffs (3.1 → 1.5 eV below CBM).
- **Summary:** Qualitative colour map only; the two statements about Re and Se weights at the VB top are in tension.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
