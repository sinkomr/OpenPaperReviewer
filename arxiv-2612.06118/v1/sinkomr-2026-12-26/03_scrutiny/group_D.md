# Group D: Conditional mean trajectories

### D-01: Selection of near-zero velocity

**Claim (verbatim).** "We extract experimental trajectories with velocities close to 0 by conditioning v(0) < 0.1∆v." (Sec. III)

**Internal evidence.** As written the condition admits every negative velocity; Fig. 3 agrees with a calculation for |v(0)| near 0, so |v(0)| is presumably meant. Δv is never defined and the number of selected events is not given.

**Literature.** The source study used a 1 % of standard deviation window [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Window, stencil and counts are needed to repeat the analysis (P-9).

**Strongest reading.** Events with small |v(0)| were selected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III; C-001
- **Would settle it:** Define Δv, write the absolute value, and give the number of events per record.
- **Summary:** Δv is undefined, the condition is one-sided as written, and counts are not given.

### D-02: Conditional mean trajectories agree with theory

**Claim (verbatim).** "Indeed, when such trajectories are isolated from experimental data, we do see mean trajectories." (Sec. III, Fig. 3)

**Internal evidence.** From about 5 to 60 µs the points lie on the curve with error bars small against the signal (about 72 pm at 10.5 µs). The black curve was reproduced independently (2.6 pm at 0.75 µs, 384 pm near 150 µs) using sphere density 4200 kg/m³ and acetone viscosity 0.32 mPa s taken from [41]. Beyond about 150 µs errors reach ±100 to ±250 pm and points are correlated.

**Literature.** The parameters come from the equilibrium fit of [C-001], not from the conditioned data.

**Alternatives.** See D-04.

**Standard practice.** The uncertainty is the spread of 6 records (D-03). The first points fall below the curve (D-05).

**Strongest reading.** As written, with quantitative agreement mainly between about 3 and 100 µs.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** A nonzero mean of the predicted size and sign is visible far above its error bars.

### D-03: Uncertainty from six records

**Claim (verbatim).** "The six average trajectories from the six time series are taken as independent measurements of the conditional trajectory." (Sec. III)

**Internal evidence.** Six records are separated only by the digitizer dead time, which is not quantified; with a trap time of about 0.26 ms and 84 ms records (lengths from [41]) they are nearly independent. The text says the variance sets the error bars, without saying whether bars are standard deviation or standard error. Discarding record ends limits edge effects but is not what makes records independent.

**Literature.** [C-001] gives six traces of 111,848 samples.

**Alternatives.** Not applicable.

**Standard practice.** State the statistic; long-lag points are strongly correlated.

**Strongest reading.** Six nearly independent estimates give an honest indication of scatter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 3
- **Would settle it:** State the bar definition and record separation.
- **Summary:** Independence is plausible, but the error statistic is named only as "variance".

### D-04: Double conditioning reaches nontrivial bath states

**Claim (verbatim).** "the double conditioning does indeed provide access to nontrivial states of the fluid" (Sec. III)

**Internal evidence.** With v(0) near 0 and the starting position removed, a particle without memory would show no mean motion for ideal velocities. The signal reverses with the sign of v(-6 µs).

**Literature.** Consistent with [C-002] for another system.

**Alternatives.** (1) Leakage from finite-difference velocities with a memoryless trapped sphere: this review computed it for an eighth-order central stencil and the same selection; it is -0.3 to -7 pm, opposite in sign and at least 14 times smaller than the data (more than 30 times from 10 to 150 µs). (2) Detector filtering or noise: it would not be expected to follow the hydrodynamic curve over two decades. (3) Trap position: removed, and small.

**Standard practice.** An empty-trap or shuffled-label null would be a useful optional control.

**Strongest reading.** As written; the bath state is inferred through the particle.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Sign-reversing signal matches memory theory; a memoryless model with derivative leakage cannot produce it.

### D-05: Cause of the short-time deviation

**Claim (verbatim).** "We attribute this to a necessary artifact of the conditioning process." (Sec. III, Fig. 3)

**Internal evidence.** At 0.75, 1.5 and 2.25 µs the data are 0.55, 4.8 and 9.8 pm against 2.6, 6.7 and 11.5 pm predicted. The text names one implicit condition, on x(0.75 µs). The source study used an eighth-order difference [C-001]; if central, v(0) involves samples out to ±3 µs and v(-6 µs) samples from -9 to -3 µs. A model of that estimator (this review) gives 0.2, 2.4 and 5.5 pm: the right sign, but a larger deficit than observed, and it stays low at 10 µs (53 against about 72 pm), so the actual processing differs from that model.

**Literature.** [C-001] also notes the first point is set by the conditioned velocity and laser noise.

**Alternatives.** Detector noise (12 dB in [41]) and filtering.

**Standard practice.** Apply the same estimator to the theory (P-24).

**Strongest reading.** The short-time deficit is plausibly an estimator effect.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001
- **Would settle it:** Compute the theory curve with the actual stencil and filtering applied to the model correlations.
- **Summary:** Finite differencing gives a deficit of the observed sign, but the stated single-neighbour mechanism is incomplete and untested.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
