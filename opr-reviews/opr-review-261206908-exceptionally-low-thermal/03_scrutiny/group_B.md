# Phase 3: Group B: TDTR measurement and effective boundary conductance

Passages and figures re-read before this group: Sec. 2.2, p. 5; Fig. 2c–d; Sec. 4.3, p. 13; SI S3–S4; Sec. 4.3, p. 13; Sec. 2.2.

### B-01: Frequency independence shows robust, reliable measurements

**Claim (verbatim).** "For each sample, the Geff values remain nearly constant across different modulation frequencies fEOM. This consistency indicates that the measurements are robust and reliable for these samples." (Sec. 2.2, p. 5; Fig. 2c–d)

**Internal evidence.** Fig. 2c–d bear out the first sentence: within each sample Geff varies by about ±3–5% across 5.4–12 MHz (e.g. c 2 nm ≈66–70, a 4 nm ≈44–47 MW m−2 K−1), comparable to the error bars. The second sentence goes further: frequency independence is a necessary self-consistency check of the model but says nothing about systematic inputs common to all frequencies (Pt thickness and heat capacity, spot size, film heat capacity), which are not given in the main text (P-31). How the error bars were obtained is not stated (P-38).

**Literature.** Zhao et al. describe sensitivity analysis as the standard way to show which parameters a thermoreflectance signal determines [C-009].

**Alternatives.** A systematic error in a fixed input shifts Geff at all frequencies alike and would leave it frequency-independent.

**Standard practice.** A sensitivity analysis and an uncertainty budget (P-31, P-38) are what establish reliability; they may be in SI S3–S4, which was not supplied.

**Strongest reading.** Geff is self-consistent across modulation frequency; 'reliable' in the sense of accurate is not shown in the material available.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c–d; paper: Sec. 4.3; C-009
- **Would settle it:** A sensitivity analysis and uncertainty budget for Geff covering Pt thickness, heat capacities and spot size.

### B-02: Geff equal at 2 nm and falls with thickness

**Check.** Fig. 2c–d: at 2 nm Geff ≈66–70 (c) and ≈66–73 (a) MW m−2 K−1; both fall with thickness (c to ≈55, a to ≈36 at 8 nm). The text matches the figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: Steeper decrease implies lower κ in amorphous phase

**Check.** Between 2 and 4 nm Geff falls from ≈70 to ≈46 (a) versus ≈68 to ≈60 (c) MW m−2 K−1. A larger resistance added per nanometre means a lower film conductivity if the interface terms are similar, and an amorphous phase with lower κ than its crystal is the ordinary expectation. The qualitative statement holds; the size of the difference is the subject of C-05.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: Lumped effective-layer criterion

**Claim (verbatim).** "Because the SrTiO3 film thickness is less than 1/4.24 of the thermal penetration depth in the film (49 nm for c-SrTiO3 and 17 nm for a-SrTiO3), the film and the Pt/SrTiO3 and SrTiO3/Si interfaces were treated together as a single effective interfacial layer" (Sec. 4.3, p. 13; Sec. 2.2)

**Internal evidence.** The quoted depths could not be reproduced from the paper's own values. With the standard definition L = sqrt(2κ/ωC) = sqrt(κ/πfC) [C-009], κ = 2 W m−1 K−1, C ≈ 2.8 MJ m−3 K−1 for c-SrTiO3 and κ = 0.26 W m−1 K−1, C ≈ 2.1 MJ m−3 K−1 (75% density) for a-SrTiO3, one gets ≈138–206 nm and ≈58–86 nm over 12–5.4 MHz. The 49 nm and 17 nm imply different effective frequencies (about 95 and 140 MHz). The heat capacities are this review's assumption, since the paper gives none. The origin of the factor 1/4.24 is not explained. Either way the films (≤8 nm) are far thinner than any of these depths, so the lumping holds.

**Literature.** Zhao et al. give the penetration-depth definition used above [C-009]. Ref. 15 (Liu et al.) was not opened.

**Alternatives.** Not relevant: the conclusion holds with either set of depths.

**Standard practice.** P-33 asks that the criterion be checked with the stated definition; the inputs (heat capacities, frequency) are not given.

**Strongest reading.** The films are much thinner than the thermal penetration depth, so treating film and interfaces as one effective layer is justified; the quoted 49 and 17 nm are not reproducible from the stated parameters.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.3; C-009
- **Would settle it:** The heat capacities, frequency and formula used for the 49 nm and 17 nm values, and the source of the 1/4.24 factor.

### B-05: Geff and κapp weakly correlated

**Claim (verbatim).** "Both parameters remain weakly correlated over the entire delay-time range, except for the 8 nm a-SrTiO3 film at high modulation frequencies (correlation of about −0.8), so they can be determined separately for most samples" (Sec. 4.3, p. 13; SI S3–S4)

**Internal evidence.** The correlation analysis is in SI S3–S4, not supplied. The exception named (8 nm a-SrTiO3, ≈ −0.8) is the sample whose κapp drops by ≈30% (F-01), so that drop may partly be a fitting trade-off with Geff.

**Literature.** None needed.

**Alternatives.** Not applicable until the analysis is seen.

**Standard practice.** P-36: correlations are reported in words; the matrix or joint confidence regions are in the missing SI.

**Strongest reading.** Cannot be judged without SI S3–S4.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.3 (SI S3–S4 not supplied)
- **Would settle it:** The correlation matrices or joint confidence regions of Geff and κapp for each sample and frequency.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
