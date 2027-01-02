# 03 Scrutiny, group C: Shorter nanotubes

### C-01: Ensemble MSDs

**Check.** Fig. 1c shows overlapping points; the slight upward curvature in log-log is the negative offset of the MSD formula. Only three of seven intensities are plotted, and a log axis hides differences of a few percent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** Fig. 1c curves at three intensities coincide within a few percent.

### C-02: End points agree

**Check.** Read from Fig. 1a, both means are 2.45 ± 0.05 µm²/s. No uncertainty is printed; the scatter is covered under C-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a
- **Summary:** Fig. 1a means at 0.25 and 5.1 agree near 2.45 µm²/s.

### C-03: Slope of D against intensity

**Claim (verbatim).** "the diffusion coefficient changes over a twentyfold range of intensity are zero within the statistical uncertainty, 0.2 ± 0.5% per kW cm-2 (estimate ± SE)." (Abstract; p. 3)

**Internal evidence.** Fig. 1a means are flat to within about ±0.1 µm²/s. With s.d. near 0.85 µm²/s (read from the figure) and 600 tracks at each of seven intensities, per-track least squares gives about 0.33% per kW/cm²; the quoted 0.5% is somewhat larger, which a skewed distribution of ln D could explain. The quoted value is therefore not smaller than per-track scatter requires. The twentyfold range is 5.1/0.25.

**Literature.** Ref. 1's tracking reports a large decrease, at lower nominal intensity [C-001].

**Alternatives.** Video-to-video or drop-to-drop differences (temperature, gap height, drift) are not in a per-track SE; tracks broken into several pieces also inflate the count. The number of videos, drops and their order are not given for the shorter tubes (Fig. 1b implies about 12 videos per setting, an inference from 621/52). The all-track slope is 1.3 ± 0.6; the paper attributes the difference to detection (accepted under C-04), so the corrected value rests on that correction (C-05).

**Standard practice.** Resample by video or preparation, randomise order, give the slope per replicate (P-16, P-17).

**Strongest reading.** Among the brightest 600 tracks per setting no slope is resolved at about the 1% per nominal kW/cm² level; any between-video variation would widen the interval. In intensity at the tubes (B-05) the figure is about 0.3 ± 0.7 to 0.4 ± 1.1. Particle identity is open (B-01).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, p. 6, Fig. 1a,b
- **Would settle it:** Per-video mean D with video and drop labels, and a clustered or bootstrap SE.
- **Summary:** No slope is resolved, but the quoted precision has no replicate-level check and the tracked signal is unidentified.

### C-04: Detection explains the all-track trend

**Check.** Higher intensity lifts more faint particles over threshold, and restricting to a fixed number removes the trend (1.3 to 0.2% per kW/cm²). Heating (0.3) covers only a small part of 1.3. Equal video numbers per setting are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 1b
- **Summary:** More dim, fast tubes crossing threshold explains both the count and the trend.

### C-05: Fixed-number ranking removes the bias

**Claim (verbatim).** "keeping a fixed number removes the additional dim, faster nanotubes detected at higher intensity, because brightness scales with intensity." (p. 6)

**Internal evidence.** Argument, not tested.

**Literature.** None cited.

**Alternatives.** Keeping 600 takes 97% of tracks at 0.25 (621) and 72% at 5.1 (834). This selects the same subpopulation if every setting has the same number of videos, concentration and field, and brightness rank is preserved. Unequal videos would change the fraction of the population kept. Brightest also means longest and nearest the beam centre, equally at all settings under those assumptions.

**Standard practice.** An absolute threshold scaled with intensity, or a per-video fraction, with the slope shown for several cut-offs (P-20, P-9).

**Strongest reading.** A reasonable correction under equal sampling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** Show s for N = 300 to 600 and for an intensity-scaled threshold.
- **Summary:** Works only if each intensity samples the same number of equivalent particles.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
