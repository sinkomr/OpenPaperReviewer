# Group A: Setup and processing

### A-01: Fiber aligned to pixel 36

**Claim (verbatim).** "Pixel 36 was aligned with the optical fiber and was the intended illumination target." (p. 3)

**Internal evidence.** The alignment procedure is described (Fig. 2): transverse adjustment at room temperature, then closing the shield. No image or cold check of the final position is given. In Fig. 8a (rows labelled Px36, Px44, Px35 in the caption) the fitted means are 2.26, 0.42 and 7.07: Px35 receives 7.07/2.26 = 3.1 times the photons of Px36. The text notes only that the three "receiv[e] different mean photon numbers" (p. 10). Figs. 5-7 do not name their pixel.

**Literature.** Not applicable.

**Alternatives.** (a) The fiber ended up nearer Px35, through assembly or cooldown shifts: nothing excludes this. (b) Labels of Px35 and Px36 are swapped, or the channel map differs: nothing excludes this. (c) Px35 absorbs far more at 405 nm than Px36: unlikely for identical Bi surfaces and not argued. (d) Fig. 8 was taken in a different configuration from Figs. 5-7: not stated.

**Standard practice.** A map of µ across the biased pixels shows where the spot is (P-17). Six pixels were biased; only three are reported.

**Weight.** No conclusion depends on which pixel the fiber is centred on: the combs, Poisson and linearity results need only some illuminated pixel, η̂ is measured end to end, and the paper states that light reaches other pixels (p. 10) and names optical confinement as future work (p. 12).

**Strongest reading.** Pixel 36 was the intended target. The data do not show that the fiber was centred on it, and one dataset indicates a neighbour was illuminated about three times more.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. 8a, p. 11
- **Would settle it:** µ for all six biased pixels, with their positions, for one acquisition, and a statement of which pixel supplied Figs. 5-7.
- **Summary:** A neighbouring pixel received about three times more photons than the pixel said to be aligned.

### A-02: Pulses effectively instantaneous

**Check.** Gate widths of 0.2 to about 5 µs (p. 5) against a pulse in Fig. 4 whose fall takes of order 0.1 ms or more and recovery milliseconds: the ratio is well above 20. The directly modulated high-µ acquisitions have no stated width, but nothing suggests they differ by that factor.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4 time scales far exceed the gate widths.

### A-03: Per-dataset template gives consistent results

**Claim (verbatim).** "The resulting peak positions, energy calibration, and energy-resolution values were consistent with those obtained using the common template within the corresponding statistical uncertainties." (p. 6)

**Internal evidence.** No values, figure or table are given.

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** A small table of ΔE and spacing with both templates (P-8).

**Strongest reading.** The check is reported but cannot be examined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.2, p. 6
- **Would settle it:** The two sets of values side by side.
- **Summary:** A robustness check is asserted with no numbers.

### A-04: Processing pipeline

**Check.** Each named step is described in §2.2 with Eq. (1) and Fig. 4. Rejection thresholds, the "densest region" used for drift correction and event counts are not given (P-7, P-13), which limits repetition but not the statement that these steps were applied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The steps named are described in the methods.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
