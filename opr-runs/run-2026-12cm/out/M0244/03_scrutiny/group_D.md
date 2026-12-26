# Phase 3: Scrutiny, group D (buckle statistics and comparisons)

### D-01: delaminated area difference

**Claim (verbatim).** "A statistical comparison between ductile (0.14, 5, 10 nm) and brittle (0, 1, 25 nm) interlayer systems reveals a highly significant difference in delaminated buckle area" (Discussion, p. 30)

Buckles from one film share preparation; the grouping is three conditions against three, for which an exact two-sided rank test cannot go below p = 0.1. The effect size stands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods; paper: Fig. 10A
- **Would settle it:** Test per-sample medians or use a hierarchical model.
- **Summary:** The 3.5-fold difference in medians is real; p = 3.1e-70 treats buckles as independent replicates of three conditions per group.

### D-02: permutation p of 0.02

**Claim (verbatim).** "yielded significantly tighter within-group distributions of δ/h than random partitioning of the dataset (p = 0.02)" (Discussion, p. 32)

**Internal evidence.** Methods: the six conditions were randomly reassigned into two groups of three, 10,000 times. C(6,3)/2 = 10 distinct partitions, and the statistic is symmetric in the two groups. Even if the observed grouping is the most extreme, its exact p is 1/10. Sampling 10,000 times only repeats these ten. p = 0.02 cannot result from the described test. The reviewer's check on the Fig. 10D matrix (2D distances, not δ/h) finds brittle/ductile is the tightest of the ten (ratio 0.57; next 0.74), so the ordering is suggestive.

**Alternatives.** A buckle-level shuffle may have been run instead; it would not be the described test, would pseudo-replicate, and at these sample sizes would more likely give p below the shuffle resolution, as for area.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods, Statistical analysis
- **Would settle it:** Release the code and data; report the exact condition-level p (at least 0.1).
- **Summary:** Six conditions split 3+3 give only 10 distinct partitions, so p cannot be below 0.1.

### D-03: independent signature of failure mode

**Claim (verbatim).** "demonstrating that normalized buckle amplitude is a geometric signature of the failure mode independent of the classification criteria." (Discussion, p. 32)

The grouping was defined from crack morphology (same post-mortem images; buckles form at crack flanks, as the paper explains) and resistance curves. It is not independent of crack morphology, and at condition level p ≥ 0.1.

**Strongest reading.** δ/h tends to be lower in the three conditions classed ductile.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods; paper: Fig. 5
- **Would settle it:** A classification fixed from resistance alone, tested on per-sample buckle data with more conditions.
- **Summary:** The test does not reach significance, and the classification used crack patterns from the same AFM images.

### D-04: self-similar regimes

**Claim (verbatim).** "The 5 and 10 nm as well as the 1 and 25 nm systems are very similar (W = 0.34, 0.42, respectively), indicating self-similar ductile and brittle regimes." (Discussion, p. 31)

So the ductile group is not internally similar: in this metric the one-cycle system sits between the groups, or nearer the brittle one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 10D
- **Would settle it:** Restrict the statement to the two pairs.
- **Summary:** The two pairs are similar, but 0.14 nm is closer to 1 and 25 nm (1.09, 0.85) than to 5 and 10 nm (1.35, 1.43).

### D-05: ductile systems lowest in literature comparison

**Claim (verbatim).** "Ductile ALD IL systems (0.14, 5, and 10 nm) cluster at the lowest δ/h and b/h; the 5 nm system outperforms even the optimally processed Al/PI reported previously." (Discussion, p. 34)

**Internal evidence.** Approximate ellipse extents (b/h; δ/h): literature Al/PI 2.4–3.9; 0.47–0.9. 10 nm 2.7–4.5; 0.5–1.15. 0.14 nm 4–6.2; 0.5–0.95. 5 nm 2.9–4.3; 0.3–0.7. Ag/FEP also reaches δ/h as low as the 0.14 nm cluster. 5 nm is lower in δ/h but not in b/h. The text cites ref. 46 for the Al/PI data while the caption cites refs. 39, 87, 88.

**Strongest reading.** The 5 nm system has lower δ/h than literature Al/PI at similar or slightly larger b/h.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 11
- **Would settle it:** Tabulated medians with intervals for each literature set and each condition.
- **Summary:** In Fig. 11, 0.14 nm has larger b/h than literature Al/PI, and 10 nm sits at or above it in both ratios.

### D-06: smaller than any conventional system

**Claim (verbatim).** "confirms that the optimized ALD systems achieve a qualitatively distinct adhesion regime with smaller delamination features than any conventional system in the comparison." (Conclusion)

**Internal evidence.** As D-05: the black Al/PI ellipse overlaps the 10 and 5 nm ones and lies at lower b/h than 0.14 nm. Films also differ in metal, thickness and processing, so normalized buckle size is not a direct adhesion comparison.

**Strongest reading.** 5 and 10 nm are comparable to the literature Al/PI and smaller than most other systems plotted.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 11
- **Would settle it:** Matched-thickness comparison at a common stored elastic energy.
- **Summary:** Smaller than the Ag-based and Tormed systems, but not than literature Al/PI, except 5 nm in δ/h.

### D-07: buckle geometry as fingerprint

**Claim (verbatim).** "We demonstrate that buckle geometry serves as a quantitative fingerprint of interface quality" (Introduction, p. 5)

**Internal evidence.** Γ(25 nm) = 32.9 versus 13.4 J/m² for the reference, yet their buckle areas overlap widely (Fig. 10A). Geometry also depends on film thickness, residual stress and crack morphology. No independent adhesion measurement calibrates the descriptor.

**Strongest reading.** Buckle statistics are a descriptor of post-test damage that separates these conditions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2; paper: Fig. 10
- **Would settle it:** Calibration against independent Γ over several interfaces.
- **Summary:** It separates cracking behaviour but does not track the paper's own Γ: 25 nm has Γ near 10 nm with buckles like the reference.

### D-08: forty buckles

**Claim (verbatim).** "For each interlayer condition, buckle geometry was extracted from 40 buckles and delaminated area from at least 80 buckles." (Experimental, p. 40)

Counting markers in Fig. S2 gives about 150, 90, 70 and 90 for 0, 1, 10 and 25 nm (approximate, since markers overlap).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2
- **Would settle it:** State the actual counts per condition and per sample.
- **Summary:** Fig. S2 plots roughly 70–150 geometry points per condition.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
