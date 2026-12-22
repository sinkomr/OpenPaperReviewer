# Phase 3: Group A, Structure and reconstruction

### A-01: ADF can estimate reconstruction qualitatively

Stacking-dependent ADF contrast is visible in Fig. 1c in both simulation and experiment. The claim is limited to a qualitative estimate, which the images carry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c, 2
- **Summary:** Stacking contrast is visible in ADF images; only a qualitative use is claimed.

### A-02: Reconstruction weakens with twist angle

**Claim (verbatim).** "As the twist angle increases, the extent of structural reconstruction decreases gradually, manifesting as a systematic increase in the relative size of AA-stacked domains until the areas of AA, BSe/W and BW/S are roughly the same" (p. 4, Fig. 1c)

**Internal evidence.** Fig. 1c shows simulated AA spots growing from 0° to 2.3°. Experimental panels are noisy and low-pixel, with one cell per angle. Fig. 2d gives Bernal/AA ≈ 1.45–1.5 at 2.3° (experiment) and ≈ 2.8 (calculation), so neither shows equal areas.

**Literature.** Twist suppression of reconstruction is well established in TMD bilayers (recalled, not checked here).

**Alternatives.** Contrast differences from thickness, tilt or filtering could change apparent domain size; the paper raises hBN thickness itself (Figs. S9, S10, unseen).

**Standard practice.** A segmentation rule and the number of cells would be expected (P-20).

**Strongest reading.** Bernal/AA area ratio is larger at 0° than at 2.3°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c, 2d
- **Would settle it:** Area ratios for all three angles with segmentation rule and cell count.
- **Summary:** The direction is supported; 'roughly the same' is not what Fig. 2d shows.

### A-03: Intralayer strain 1% to 0.7%

**Claim (verbatim).** "Computational modeling corroborates this picture, revealing that differential intralayer strain at the individual stacking sites also reduces from a maximum value of ~1% to ~0.7% as the twist angle changes from 0° to 2.3°" (p. 4)

**Internal evidence.** Fig. 1b displacements (≈0.17 Å over a few nm) give strains of order 1 % at 0°, which is the right size (0.17 Å / 2 nm ≈ 0.9 %). The 2.3° value is shown nowhere in the main text.

**Strongest reading.** Strain of order 1 % at 0° is plausible from Fig. 1b.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4 (Fig. S3 not supplied)
- **Would settle it:** Fig. S3.
- **Summary:** The calculation is only in the unavailable supplement.

### A-04: Bernal domain shape

**Claim (verbatim).** "The Bernal stacking sites, however, form triangular domains in the reconstructed heterostructure and remain circular in the partially-reconstructed case." (p. 5, Fig. 2a,b)

**Internal evidence.** In Fig. 2a,b the triangles and circles are drawn on filtered images; domain boundaries are not evident by eye and no segmentation is shown in the main text. Fig. 1c experimental maps at 0° are noisy.

**Alternatives.** Filtering and choice of overlay can impose shape.

**Strongest reading.** Domain contrast differs between the two samples; simulations show triangular Bernal domains at 0°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b
- **Would settle it:** Segmented domain maps with a shape measure for many cells.
- **Summary:** The shapes are drawn overlays; no segmentation shows them.

### A-05: Area ratio 2.2 to 1.5

**Claim (verbatim).** "The area ratio changes from 2.2 ± 0.5 to 1.5 ± 0.5 as we transition from a reconstructed to a partially-reconstructed regime" (p. 5, Fig. 2d)

**Internal evidence.** Quoted errors combined in quadrature give 0.7 ± 0.71, about 1σ. The bars drawn in Fig. 2d are smaller (≈±0.3–0.35), giving about 1.5σ. Both Bernal sites show the same direction. Error definition and number of cells are not stated. The 2.2 is the BW/S value; BSe/W reads ≈2.0.

**Alternatives.** hBN thickness and external strain differ between samples.

**Strongest reading.** The ratio is probably higher at 0°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 2d
- **Would settle it:** Per-cell ratios with N and the standard error.
- **Summary:** The difference, 0.7 ± 0.7 on the quoted errors, is weakly resolved and the errors are undefined.

### A-06: hBN thickness explains simulation gap

**Claim (verbatim).** "This discrepancy may stem from varying hBN thickness, which changes the local contrast and the area ratio" (p. 5)

**Internal evidence.** The gap is large: experiment ≈2.1 against calculation ≈3.65 at 0° (Fig. 2d). External strain in the experiment is another candidate, and the paper later invokes it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5 (Figs. S9, S10 not supplied)
- **Would settle it:** Figs. S9 and S10, with the sample's measured hBN thickness.
- **Summary:** Offered as a possibility; evidence is in the unavailable supplement.

## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
