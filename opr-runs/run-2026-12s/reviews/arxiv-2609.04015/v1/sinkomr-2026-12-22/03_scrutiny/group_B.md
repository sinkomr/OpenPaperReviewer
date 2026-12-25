# Group B

### B-01: Channel assignments

**Check.** Table S2 gives stable primary channels in 4/4 runs: phase for domain tasks, height for topography, frequency for artifacts. Amplitude is not listed as primary for any task. The narrower statement (phase, height and frequency assignments were stable) holds; Sec. 3.1 naming amplitude as primary is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S2
- **Would settle it:** The recommendation JSON listing primary and secondary channels.
- **Summary:** Table S2 does not list amplitude as a primary channel.

### B-02: Lower confidence for grain boundaries

**Check.** Table S2 and Fig. 3D give 0.60 in all four runs, the lowest task value. The number is the model's self-report and has no ground truth.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S2, Fig. 3D
- **Summary:** Reported values show it.

### B-03: Recurring criterion categories

**Check.** Table S3 shows the three categories in 4/4 runs. The grouping of differently named criteria into categories was done by hand, which the SI states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S3
- **Summary:** Table S3 shows the recurrence.

### B-04: Concepts more reproducible than pixel maps

**Check.** Category recurrence is 4/4 for three concepts while pixel correlations are 0.40-0.42 for the wall map and 0.02 for the combined score (Table S4). The comparison holds, though the two measures are not on a common scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Tables S3, S4
- **Summary:** The tables show the contrast.

### B-05: Agreement on regions to avoid only

**Check.** Safety-map r is 0.96 on the full image but 0.13-0.26 once the common artifact band or excluded pixels are removed (Table S4). The runs agree on the large top band, not clearly on which other pixels to avoid. The negative half (no agreement on ranking, r = 0.02) is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S4
- **Would settle it:** Overlap of excluded pixels outside the band.
- **Summary:** Agreement on avoidance is essentially the one large artifact band.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
