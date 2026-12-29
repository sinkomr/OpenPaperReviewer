# Group E: Conditional fluctuations

### E-01: Fluctuation theory matches the data (1 vs 3 and 2 vs 4 velocities)

**Claim (verbatim).** "Circles are from experimental results and the solid black line is from theory." (Figs. 4-5)

**Internal evidence.** The theory lines were reproduced independently. Data follow them closely from about 10 to 100 µs. At 1.5 µs the ratio data/line is 0.57 (Fig. 4) and 0.6 (Fig. 5); at 5.25 µs 0.6 and 0.52, with error bars far smaller than the gaps. There is no point at 0.75 µs, and none is reported missing. Error bars reach the axis floor beyond about 200 µs (Fig. 4) and 130 µs (Fig. 5). Theory curves carry no band: ±0.1 µm in radius or ±200 kg/m³ in sphere density moves them by up to about 10 %.

**Literature.** Blocking is the cited method [68], not opened.

**Alternatives.** A model of eighth-order differenced velocities (this review) predicts a negative difference at 0.75 and 1.5 µs and about half the ideal value near 10 µs; it does not reproduce the data exactly, but shows the estimator matters at short lags.

**Standard practice.** Pass the estimator through the theory; plot signed values on an axis that can show them.

**Strongest reading.** The measured variance reduction has the predicted size and shape from about 2 to 100 µs, within a factor of 2 at the shortest lags.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4; paper: Fig. 5
- **Would settle it:** Theory with the measurement estimator, linear-scale residuals including the 0.75 µs point.
- **Summary:** Good from about 10 to 100 µs; factor-2 misses at some short lags and no constraint at long lags.

### E-02: More velocities model the fluid better

**Claim (verbatim).** "by conditioning on more than one velocity, we can model the fluid environment more effectively" (Sec. III)

**Internal evidence.** Positive differences with small errors from 1.5 to about 100 µs. The size, which the paper calls small, is at most about 8 % of the variance given x(0) and v(0) and about 1 % at 150 µs (this review's calculation).

**Literature.** Expected for a Gaussian process with memory.

**Alternatives.** Correlated instrument noise could also be reduced by past values, but the agreement in size with hydrodynamic theory argues against it dominating. The 3 µs spacing is no longer than an eighth-order stencil, so at lags below about 3 µs the conditioning velocities and the predicted samples share data.

**Standard practice.** Report the fractional reduction.

**Strongest reading.** As written, for lags of a few to about 100 µs.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; paper: Fig. 5
- **Summary:** The variance reduction is positive and resolved at short and intermediate lags.

### E-03: Velocity prediction

**Check.** Figs. 4 and 5 and the procedure of Eq. 29 concern Var(x). No velocity variance is plotted or quoted. The reduction is probably real for velocity too, but is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4-5
- **Would settle it:** The same difference computed for v(t), or "position" in place of "velocity".
- **Summary:** Only position variance is shown; no velocity fluctuation is measured.

### E-04: Diminishing returns

**Check.** Fig. 5 lies below Fig. 4 by a factor of 2 to 7 at resolved lags, in theory and data. This compares two particular sets of 3 µs-spaced times.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: Fig. 5
- **Summary:** The 2-to-4 gain is below the 1-to-3 gain at all resolved lags.

### E-05: Correlated noise near 10 µs

**Claim (verbatim).** "there appears to be such a correlated noise source around 10µs in Fig. 4 and 5" (Sec. III)

**Internal evidence.** The visible misses are at 1.5 µs and 5.25 to 8 µs. No noise spectrum or empty-trap analysis is shown.

**Literature.** [C-001] shows an empty-trap record, not this analysis.

**Alternatives.** Finite differencing, filter inversion, or the velocity scaling.

**Standard practice.** Run the same pipeline on an empty-trap record.

**Strongest reading.** Some short-lag points are unexplained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4-5
- **Would settle it:** Same analysis on empty-trap data added to simulated trajectories.
- **Summary:** No measurement isolates a noise source; the worst points are at 1.5 and 5 to 8 µs.

### E-06: Limit on reducing fluctuations

**Claim (verbatim).** "Our inability to reduce the fluctuations indefinitely is a sign of our inability to access the truly microscopic fluctuations." (Sec. III)

**Internal evidence.** Asserted.

**Literature.** Gaussian process theory: conditioning on the past cannot remove the part of the future force that is uncorrelated with it, however fine the past is known.

**Alternatives.** Future thermal noise; finite number and spacing of past samples.

**Standard practice.** Compare with the theoretical limit of conditioning on the full past.

**Strongest reading.** A finite set of past velocities removes only a small share of the variance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** Compute the variance given the complete velocity history and compare.
- **Summary:** Too vague to test; the simpler reason is that the future force is largely independent of the past.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
