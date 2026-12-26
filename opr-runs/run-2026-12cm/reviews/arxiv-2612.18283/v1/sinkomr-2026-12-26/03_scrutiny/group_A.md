# Phase 3: Group A, Platform and method

### A-01: Connected two-way network

**Check.** Fig. 1b shows both networks and Fig. 1c a fabricated part. With the 250 µm bar, successive junctions are some hundreds of µm apart, of the order of the 0.5–1 mm quoted from [23, 24] (those sources were not opened).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** Fig. 1b,c shows the connected diverging/converging design; spacing is of the quoted order.

### A-02: Rounded cross-section

**Check.** Fig. 1d shows one rounded profile (its scale bar has no length). The mould height is 80 µm and Fig. 1b and Fig. 8 draw stem channels several times wider, which cannot be circular. No post-coating diameter is given for any branch.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; Sec. 2.1
- **Would settle it:** Cross-sections with dimensions at each branch order.
- **Summary:** One cross-section is shown; wide channels of 80 µm height cannot be circular.

### A-03: Low cost

**Check.** Soft lithography is cheap per replica, but no number is given and Sec. 2 lists a clean-room laser writer, a confocal microscope and a high-speed camera.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2
- **Would settle it:** A cost per chip and per setup against an alternative.
- **Summary:** No cost figure or comparison is given; the listed tools include a clean room, laser writer and high-speed camera.

### A-04: Detection pipeline enables quantification

**Check.** Table 2 gives validation precision 0.909 and recall 0.905. The 46-image test split is said to be 'reserved for final evaluation' but no result is given. Nothing shows performance at each Ht, although contrast changes strongly with Ht (Table 1, Fig. 2).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.4; Table 2
- **Would settle it:** Test-set precision and recall, broken down by Ht and illumination setting.
- **Summary:** Detector validation is reported, but not the test split or performance by hematocrit and LED setting.

### A-05: Each particle counted once

**Claim (verbatim).** "By linking frame-by-frame detections into continuous Lagrangian trajectories, each particle passage is counted exactly once regardless of its speed" (p. 9; also p. 8)

**Internal evidence.** Memory is zero (a track ends at any missed frame), tracks are also split at rejected links, and recall is 0.905 (Table 2). Calculation, assuming independent misses with probability q = 0.095 and a passage of N analysed frames: the expected number of fragments of at least 5 detections is about r^5 [1 + (N − 5) q] with r = 0.905, that is 2.6 for N = 40 and 12 for N = 200. A particle five times slower would be counted about 4.5 times as often. Correlated misses or frame skipping (mentioned, value not given) reduce this; how much is unknown.

The paper also says (p. 10) that the method 'provides resilience against transient optical occlusions'; with memory set to zero a missed frame ends the track.

**Literature.** No source is cited. Not applicable.

**Alternatives.** The residence-time weighting that the text says it removes can re-enter through fragmentation; nothing in the paper excludes it.

**Standard practice.** A tracking-based count normally reports gap closing and a check of tracks per particle (P-13, P-14). Neither is given. The paper does not say whether the 5-detection minimum or fragments apply to MI.

**Strongest reading.** Linking reduces repeated counting compared with counting every detection; exact single counting is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4 (memory zero; split at rejected links); Table 2
- **Would settle it:** Tracks per particle against hand-counted ground truth, near the wall and in the core, and MI recomputed with gap closing.
- **Summary:** Zero-memory linking breaks a track at every missed detection, so long-dwelling particles can be counted several times.

### A-06: Frame counting inflates by 300–400 %

**Check.** No frame-based result appears. Snapshot counting estimates number density; a count of passages estimates a flux fraction, weighted by velocity. They are different quantities, so their ratio (about the velocity ratio) is not an error of one of them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** MI computed both ways on one data set.
- **Summary:** No frame-count comparison is shown, and a frame count measures concentration, which is not an artefact.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
