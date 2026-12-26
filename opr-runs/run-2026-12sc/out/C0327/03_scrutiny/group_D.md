# Scrutiny, group D: Results

### D-01: α range

**Claim (verbatim).** "Across 16 flavors, α ranges from ∼26 to ∼670, confirming that the fabricated designs spanned a wide range in transition steepness." (Sec. 4)

**Internal evidence.** Table 1 matches the Fig. 10 labels to rounding, and counts sum to N. The range is of medians; single detectors run from about 0 to about 1400.

**Literature.** None needed.

**Alternatives.** Fit artefacts could widen the individual-device range, not remove the spread between medians.

**Standard practice.** N = 9-28 per flavor, medians stated (P-10).

**Strongest reading.** Median α differs by a factor of about 25 between flavors under one analysis.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1; Fig. 10
- **Summary:** Median α runs from 26.4 to 670; individual detectors spread further.

### D-02: α12 and α13 are lowest

**Claim (verbatim).** "α12 and α13 show systematically the lowest α values (∼57 and ∼26 respectively) of any grouping" (Sec. 4)

**Internal evidence.** Fig. 10: tight distributions, well below every other flavor on the same wafer (next lowest α16, 145).

**Literature.** [12] also found structures that lower α, for a different film [C-002].

**Alternatives.** Sigmoid fits to broad or two-step transitions could understate the steepest slope (C-01); R(T) curves are not shown.

**Standard practice.** Curves would be needed to know what α means for these.

**Strongest reading.** α12 and α13 have the lowest fitted α of the 16.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 10; Table 1
- **Summary:** All 27 and 28 detectors lie in the lowest histogram bin of their wafer.

### D-03: Proximity plus strain with Al-first is most effective

**Claim (verbatim).** "which suggests that the dual attack of proximity effect and strain with the Al-first stack order proved most effective at reducing α." (Sec. 4)

**Internal evidence.** α12/α13 are low (D-02). But α10 and α11 (steps only) are 502 and 658, α13 (no extra steps) is lower than α12, and α14-α16 (patterns underneath) are 145-303. No flat Al-first device exists to set the baseline.

**Literature.** [12] found normal-metal structures lower α [C-002]; it says nothing on strain.

**Alternatives.** Normal-metal proximity from bars alone; bar geometry; wafer 2 Ti properties; fit behaviour on broad transitions.

**Standard practice.** Factorial controls on one wafer (P-4).

**Strongest reading.** Two Au bars under Al-first Ti give much lower α than the other designs; which ingredient is responsible is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; Sec. 2.2
- **Would settle it:** On one Al-first wafer: flat control, steps only, Au under (planarised), Au under with steps, with R(T).
- **Summary:** No Al-first control; strain-only flavors show no clear reduction, and adding steps to bars raised α.

### D-04: α4 is closest to target

**Check.** |105.6-100| = 5.6, smaller than for α16 (45) and α12 (43).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1; Fig. 10
- **Summary:** |105.6-100| = 5.6, smaller than for α16 (45) and α12 (43).

### D-05: Too-low α not viable

**Claim (verbatim).** "While a lower α was desired, a ‘too low’ α would also not be viable since the bandwidth over which we could bias would be too small." (Sec. 4)

**Internal evidence.** Asserted only. As worded it is unclear: a broader transition spans a wider temperature range; the usual concern with low α is low loop gain.

**Literature.** None cited.

**Alternatives.** None.

**Standard practice.** A numerical lower bound from the noise and linearity budget.

**Strongest reading.** A lower bound on α may exist; it is not quantified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4
- **Would settle it:** State the minimum loop gain or α and how it follows.
- **Summary:** No lower limit, calculation or definition of the bias bandwidth is given.

### D-06: α3 gives a factor of three

**Claim (verbatim).** "An α ∼193 offers a robust factor of three reduction from the α1 control" (Sec. 4)

**Internal evidence.** 541/193 = 2.8. α3 has the fewest devices (9), spread over about 115-470; α1 (13) spans about 375-910. Order-statistic 95% intervals for the medians, read to bin edges, are about 115-380 and 375-730 (this review), so the ratio is only loosely fixed although the two distributions barely overlap.

**Literature.** None.

**Alternatives.** Chip-to-chip variation is not reported.

**Standard practice.** Uncertainty on medians (P-2).

**Strongest reading.** α3 lowers median α by about 2.8 relative to the control in unreleased devices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; Fig. 10
- **Would settle it:** More α3 devices across chips, with a bootstrap interval on the ratio.
- **Summary:** The ratio of medians is 2.8, from 9 devices with a wide spread; "robust" is not shown.

### D-07: α3 avoids α4's fabrication difficulty

**Claim (verbatim).** "would not pose the same fabrication difficulties as α4." (Sec. 4)

**Internal evidence.** Sec. 4 says α4 "may pose" constraints. N is 13 for α4 and 9 for α3, but N is not stated to be a yield.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Yield or alignment-tolerance data.

**Strongest reading.** A larger TES is plausibly easier to make; this is not measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4
- **Would settle it:** Device yield and dimensional tolerance for both designs.
- **Summary:** No yield, tolerance or process data for α3 or α4 are given.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06, D-07
- Registry changes made in this phase: none
