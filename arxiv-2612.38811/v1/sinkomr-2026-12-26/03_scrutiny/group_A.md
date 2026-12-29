# Phase 3: Group A, System, tracking and intrinsic parameters

### A-01: Clockwise surface circles

**Check.** Fig. 1c shows circling tracks; the handedness matches Lauga et al. [C-003] (P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c; C-003
- **Summary:** Established behaviour, seen in the tracks and reported by the cited work.

### A-02: Typical radius 45 µm

**Check.** The histogram's tallest bin is near 45 µm, but the lognormal fit drawn with it peaks near 30 µm (read ±5 µm), and about 53 tracks (p.15) give a coarse histogram. No uncertainty is given. C = 2Rt/L and the plotted positions in Fig. 4c scale with this choice; the ordering of the widths does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Would settle it:** Quote median and mode with bootstrap intervals.
- **Summary:** 45 µm is one tall histogram bin of about 53 tracks; the fitted lognormal in the same panel peaks near 30 µm.

### A-03: Rotational diffusion coefficient

**Check.** The distribution is in Supplementary Fig. S1b, which was not supplied. The single example in Fig. 8c gives 1/τp = 0.021 s⁻¹, which is consistent in scale.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supplementary Fig. S1b not supplied
- **Would settle it:** Supply Supplementary Note 1.
- **Summary:** The distribution is in unsupplied supplementary material.

### A-04: Tracking ensures identification

**Check.** Videos are 500 frames in 50 s, so 10 frames/s (p.14); at 28 µm/s a cell moves 2.8 µm per frame. A 50 µm limit is about 18 steps, twice the narrowest channel width. Dense tracking is a known source of linking errors [C-005]. A global assignment can still be correct, but no track-length statistics, manual check or parameter variation is shown (P-9).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p.14; C-005
- **Would settle it:** Repeat the analysis with a link limit of about 6 µm and report the change in P_R.
- **Summary:** A 50 µm link limit at 10 frames/s is far above the ~3 µm step, and no tracking validation is shown.

### A-05: Large statistics

**Check.** The vector bar heights of Fig. 2 give 458, 1166, 1374 and 706 events, so the numbers are large. The paper states no event count, no number of bacteria, videos or channels, and no uncertainty (P-2, P-8). One trajectory can give several events (p.3).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 (vector bar heights)
- **Would settle it:** Report events, distinct bacteria and independent experiments per width.
- **Summary:** Hundreds to thousands of events exist, but neither counts, replicates nor independence are stated.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
