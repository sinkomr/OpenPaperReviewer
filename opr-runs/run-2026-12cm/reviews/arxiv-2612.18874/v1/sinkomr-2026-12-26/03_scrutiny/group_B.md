# Group B: Sensor and double-dot tuning

### B-01: Single-score sensor optimisation

**Check.** Fig. 2a-c and S4 show the 60-evaluation search; random initial points scored about 2 at best and the guided search about 7.5 (step 32).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly in the sensor-search data.

### B-02: Score penalises spurious peaks

**Check.** The two panels with vertical (Ps-only) lines lie in low-score regions of Fig. 2a; the scoring steps are shown in Fig. S8.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Low scores where spurious lines appear.

### B-03: Network features measure proximity

**Check.** Fig. 2d shows the outputs rising with proximity; Fig. S5 ends at a score near 0.92 and the following stages succeed. A score of 0.88 was already reached in the random phase (about step 33).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The search reached a usable double-dot regime.

### B-04: Single-dot score maximum

**Claim (verbatim).** "as charge is depleted on the remaining dot, it rises smoothly to at most 0.15 + 0.20 + 0.20 = 0.55." (Double quantum dot tuning, p. 6)

**Internal evidence.** The stated maximum omits the tunnel-coupling term. The score of Eq. 2 includes w6·g(tc) in every regime. Eq. S2-S3 give w6·g(0) = a = 0.05 at tc = 0, so a single-dot diagram with one depleted dot and predicted tc = 0 scores up to 0.15 + 0.20 + 0.20 + 0.05 = 0.60 (Eq. 2 alone would allow 0.70 if tc were predicted at the target). Fig. 2d (top right) shows the term: contributions 0.15, 0.07, 0.20 and 0.05, total 0.47. The opening value '0.35' omits the same 0.05.

**Literature.** Not applicable.

**Alternatives.** The passage adds the tc term afterwards ('The final 0.15 derived from tc'), so the sums may be meant for the regime and distance terms only. The sentence speaks of the score, and Fig. 2d shows the tc term entering a single-dot score.

**Standard practice.** Text should match Eq. 2.

**Strongest reading.** With a predicted tc near zero, as in Fig. 2d, single-dot diagrams score at most 0.60, still below the both-dot values, so the interpolation argument holds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 2 and S2-S3; Fig. 2d
- **Would settle it:** Correct the two numbers.
- **Summary:** The score includes a tunnel-coupling term, giving 0.60 in the Fig. 2d case, not 0.55.

### B-05: Single-hole occupancy near-guaranteed

**Claim (verbatim).** "the same distance terms raise the score towards 0.45 + 0.20 + 0.20 = 0.85, at which point single-hole occupancy is near-guaranteed." (Double quantum dot tuning, p. 6)

**Internal evidence.** The distance terms saturate when the first line is half a diagonal from the corner (Eq. S1). No measurement of how often a high score coincides with last-hole occupancy is given; a line that is too faint to see would also read as distant.

**Literature.** No source.

**Alternatives.** Weakly coupled reservoir lines (the paper notes poorer charge sensitivity for the right dot, Fig. S16) could leave holes uncounted.

**Standard practice.** A count over several scans or tiles.

**Strongest reading.** High scores indicate that no line is seen near the upper-right corner. The later stage found the target transitions on this tile (Fig. 3a).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; Eq. S1
- **Would settle it:** Wider-range diagrams at many high-scoring points, counting remaining lines.
- **Summary:** No false-positive rate for the occupancy inference.

### B-06: Charge counting bypassed

**Check.** The double-dot score uses distance to the first line and a tunnel-coupling estimate, without counting; a later stage identifies the transition from triple points near the corner.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The score has no counting step.

### B-07: No need for non-stationary kernels

**Claim (verbatim).** "the absence of large jumps over the objective landscape also relieves the need for non-stationary Gaussian process kernels" (Double quantum dot tuning, p. 6-8)

**Internal evidence.** Fig. S5 shows evaluated scores jumping between 0 and about 0.8 between steps (different points, and the ξ factor switches sharply near MI = 70.1 with β = 2.5). No comparison of kernels is shown. The stationary Matérn 3/2 search did succeed.

**Literature.** Ref. [64] is cited for the drawbacks of non-stationary kernels, not for this run.

**Alternatives.** Success could come from the 40 random points: 0.88 was reached by about step 33.

**Standard practice.** A comparison or a smoothness measure.

**Strongest reading.** A stationary kernel was adequate in this run.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5; Table S2
- **Would settle it:** Offline replay with both kernel types.
- **Summary:** Adequacy is shown once; the stated reason is not tested.

## Group B summary

- Verdicts: 4 Supported, 0 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
