# Group C: String statistics and densities

### C-01: Networks from PthDF and alignity

**Claim (verbatim).** "Quantitative analysis using path distribution functions and alignity metrics reveals an intricate distribution of networks of topological strings" (Abstract)

**Internal evidence.** PthDF curves show distance distributions with different maxima (about 80, 50, 190, 70 nm for A–D). The alignity values are not usable (C-03), and neither metric establishes that lines form a network.

**Literature.** [41] was not opened.

**Alternatives.** Distance distributions of any set of line-like features, including artefacts, would look alike.

**Standard practice.** PthDF definition and normalisation are not given here.

**Strongest reading.** The traced line features have different pairwise-distance distributions in the four particles.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: Figs. 4, 5
- **Would settle it:** Define the metrics, verify them on synthetic lines, and recompute.
- **Summary:** Only the distance distributions survive; the strings are unidentified and alignity is unreliable.

### C-02: String densities

**Claim (verbatim).** "The observed volumetric string densities can vary between the reconstructed crystals even by an order of magnitude (between 22.6 and 305.8 strings/µm3)." (Abstract; Results p.8)

**Internal evidence.** 31/0.167 = 185.6, 19/0.123 = 154.5, 5/0.221 = 22.6, 37/0.121 = 305.8: arithmetic agrees. The numerator counts traced pieces, after removal of short detections; a line cut into pieces counts several times, so the figure depends on segmentation. No uncertainty is given.

**Alternatives.** Differences in reconstruction quality or threshold could change piece counts.

**Standard practice.** Line length per volume with a threshold sensitivity is the comparable quantity (P-11).

**Strongest reading.** The number of traced phase-singularity pieces per volume ranges from about 23 to 306 per µm3 among the four particles.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: p.5, p.8, Fig. 5
- **Would settle it:** Report traced length per volume, with its change under threshold and reconstruction choice.
- **Summary:** Arithmetic is right, but these count traced pieces, not identified topological strings.

### C-03: Alignity implies coils or closed loops

**Claim (verbatim).** "All identified strings possess an alignity value below 0.05 ... these values suggest all strings are largely closed-loop or highly coiled configurations." (Results p.8; Fig. 5)

**Internal evidence.** Fig. 4 shows many short, open, nearly straight rods, for which L/C is near 1, yet no value exceeds 0.05. A rough estimate from the paper's own counts agrees: with 387, 113, 76, 276 cores on 31, 19, 5, 37 strings and a slice step of at most 14.5 nm (core-to-core distance along an oblique line can be larger), mean traced length is of order 90–220 nm (387/31×14.5 = 181 nm for A). Mean alignity 0.012 would then put the two ends about 2 nm apart, below the voxel step, for essentially open rods. The core counts are lower bounds, so this is an estimate, not a strict limit. A likely but unconfirmed explanation is that path length is summed over unordered picked points from three sweeps.

**Literature.** [41] was not opened; S.14 applies the same code to other data and also gets values near 0.01.

**Alternatives.** A computational error in C or in the end points explains the values; nothing shows the code was tested on a straight line.

**Standard practice.** Test the metric on a synthetic straight segment (P-12).

**Authors' reply.** Strings are said to be curved and looping (p.7), and C could include point-to-point jitter of unsmoothed paths (Fig. 6 smooths them). Jitter would lower L/C without showing that lines are coiled or closed, so the interpretation still fails.

**Strongest reading.** The reported alignities do not describe the geometry shown in Fig. 4.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; Fig. 5; Methods, p.18
- **Would settle it:** Run the script on a straight synthetic segment and publish L and C for each string.
- **Summary:** Fig. 4 shows open, nearly straight pieces that cannot have end separation under 5% of length.

### C-04: Alignity contrast A vs D

**Claim (verbatim).** "While Crystal A shows a tight clustering of strings with extremely low alignity (≈0.01), Crystal D exhibits a broader distribution extending toward 0.05. This quantifies the visual evidence of parallel propagation in Crystal D" (Results, p.8)

**Internal evidence.** Fig. 5: D has mean 0.024 against 0.012 for A. A is not tight: it spans about 0.001–0.026 and is two-peaked, with σ = 0.008 against 0.010 for D. The metric itself is not reliable (C-03).

**Strongest reading.** The computed values are higher in D than in A.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Fig. 5
- **Would settle it:** Recompute with a validated metric.
- **Summary:** Built on an unreliable metric; A's distribution is also not tight.

### C-05: DyMnO3 comparison

**Claim (verbatim).** "This quantitative shift confirms that the topological strings in the previously studied DyMnO3 crystals exhibit higher directional stability and less frequent looping than the high-density networks identified in the current study." (Supp. S7, p.17–18; main text p.8)

**Internal evidence.** By the paper's own numbers the DyMnO3 mean alignity is 0.014. That is higher than Crystal A (0.012) but lower than B (0.016), C (0.019) and D (0.024); higher alignity means straighter. So three of the four DyInO3 particles are straighter than DyMnO3 by this metric.

**Literature.** [41] was not opened.

**Strongest reading.** Only Crystal A has a lower mean alignity than the DyMnO3 data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Fig. 5; Fig. S.14
- **Would settle it:** Restate the comparison per crystal after fixing the metric.
- **Summary:** The DyMnO3 mean alignity is lower than in three of four DyInO3 crystals.

### C-06: Areal densities from the literature

**Claim (verbatim).** "we consider the vortex densities reported for bulk RMnO3 ceramics [43]. While surface-sensitive probes typically report a two-dimensional density (n= 10−3 to 101 µm−2" (Discussion, p.14)

**Internal evidence.** The range matches Fig. 3 of [43] [C-003]. [43] measured floating-zone and flux-grown single crystals, not ceramics.

**Literature.** [C-003]

**Strongest reading.** The quoted areal range is reported for RMnO3 single crystals.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** Say single crystals.
- **Summary:** Range is right; the samples were single crystals, not ceramics.

### C-07: 3D density versus 2D

**Claim (verbatim).** "our BCDI approach provides a direct measure of the 3D string density." (Discussion, p.14)

**Internal evidence.** A count of pieces per volume (µm−3) is not the line density (µm of line per µm3, unit µm−2) that compares with areal vortex counts, and it depends on how lines are broken into pieces.

**Literature.** [C-003] reports areal densities.

**Standard practice.** Report length density.

**Strongest reading.** A segmentation-dependent count of pieces per volume is obtained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: p.14; C-003
- **Would settle it:** Length of traced line per volume.
- **Summary:** A piece count per volume is not a physical string density.

### C-08: PthDF peaks as mean separations

**Claim (verbatim).** "The peaks indicate characteristic spatial correlations (mean separations) within the string networks." (Fig. 5 caption)

**Internal evidence.** A maximum of a distance distribution is its mode, not the mean separation; for skewed curves such as B and D they differ.

**Strongest reading.** The peaks mark the most frequent distances.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Would settle it:** Write 'most probable separation'.
- **Summary:** Peaks are modes, not means.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
