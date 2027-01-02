# Group C: Boundary geometry and grain size

### C-01: velocity distributions

**Check.** Fig. 6a means exceed medians in all three (about 0.029/0.023, 0.036/0.027, 0.062/0.046 nm/s). The Ni mean is about twice the Fig. 5 level (about 0.015); weighting by track instead of by time may explain it, but the paper does not say. The Al-200 mean (0.062) is likewise below its Fig. 5 level (0.076).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3, Fig. 6a
- **Summary:** Means exceed medians and spreads are wide on a log axis.

### C-02: coarser Al is faster

**Claim (verbatim).** "GBs in the coarser-grained Al film exhibit higher migration velocities" (Abstract; Sec. 3.3, Figs. 5d–f, 6a)

**Internal evidence.** Fig. 6a means give a ratio of 1.7; the common-rate averages 0.076/0.033 give 2.3.

**Literature.** No outside source needed.

**Alternatives.** Calibration, Δt and film thickness differ or are unreported (A-10, C-06); the claim is only about the two films.

**Standard practice.** One specimen of each (P-13); calibration per specimen (P-4).

**Strongest reading.** The measured velocities are higher in the Al-200 film than in the Al-100 film.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. 3.3, Figs. 5d–f, 6a
- **Summary:** Al-200 is 1.7 to 2.3 times faster than Al-100 in these data.

### C-03: curvature falls with length

**Claim (verbatim).** "The projected GB curvature generally decreases with increasing segment length in all three specimens" (Sec. 3.3, Fig. 6b)

**Internal evidence.** Fig. 6b shows the trend. S3 sets the smoothing window to one fifth of segment length, so short segments get short windows and more pixel noise in κ.

**Literature.** No outside source needed.

**Alternatives.** Processing alone could produce part of the anticorrelation.

**Standard practice.** A fixed physical window, or a test on synthetic boundaries of known curvature (P-9).

**Strongest reading.** Measured projected curvature falls with length; how much is physical is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b, SI S3
- **Would settle it:** Recompute κ with a fixed window in nm.
- **Summary:** Trend is plotted, but the curvature window scales with length.

### C-04: segments and grain size

**Check.** Mean segment lengths are about 20, 25 and 42 nm for grain sizes 16, 55 and 93 nm: ordered as stated, though far from proportional.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3, Fig. 6b
- **Summary:** Marginal distributions shift as described.

### C-05: weak geometry correlation

**Claim (verbatim).** "migration velocity correlates weakly with local GB curvature and segment length within individual specimens" (Abstract; Sec. 3.3, Fig. 6c,d)

**Internal evidence.** Fig. 6c,d: velocities span more than a decade at fixed κ or L, far more than the fitted lines change. No correlation coefficient or slope uncertainty is given (P-3).

**Literature.** [34] found velocity and curvature uncorrelated in annealed coarse Ni [C-003].

**Alternatives.** Noise in velocity, κ and L would also weaken correlations, so weakness is not evidence against curvature driving.

**Standard practice.** Coefficients with intervals.

**Strongest reading.** Within the measured data, the correlation is weak.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c,d; C-003
- **Summary:** Broad clouds around modest fitted trends; no coefficients given.

### C-06: grain-size trend

**Claim (verbatim).** "Both GB migration velocity and migration distance increase with grain size across nc Al." (Conclusion 3)

**Internal evidence.** Al-100 and Al-200 differ in thickness (100 vs 200 nm) as well as grain size, with estimated stresses 400 and 430 MPa. No Al-100 versus Al-200 distance plot is shown; distance follows from velocity.

**Literature.** Ref. [19] concerns a single thickness [C-002].

**Alternatives.** Free-surface drag and grain-boundary grooving scale with thickness relative to grain size and could give the same ordering; so could stress or batch differences.

**Standard practice.** Vary grain size at fixed thickness, with replicates (P-7, P-13).

**Strongest reading.** The thicker, coarser Al film had faster boundaries than the thinner, finer one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.1, Sec. 4
- **Would settle it:** Al films of equal thickness with different grain sizes, more than one each.
- **Summary:** Two films, one each, with grain size tied to film thickness.

### C-07: higher mobility

**Claim (verbatim).** "suggesting that individual GBs become increasingly mobile with increasing grain size" (Sec. 4)

**Internal evidence.** Velocity is mobility times driving force; neither local stress nor driving force is measured, and the thickness confound of C-06 applies.

**Literature.** [37] reports size-dependent mobility in simulated Ni, by its abstract [C-009]; that does not test these films.

**Alternatives.** A larger driving force, or less surface drag in the thicker film.

**Standard practice.** Separate driving force from mobility.

**Authors' reply from the paper.** "Mobile" is used for "moving" elsewhere (Sec. 3.1), and the last paragraph of Sec. 4 names separating driving forces from GB mobility as further work. The conclusions claim velocity and distance, not mobility. The grain-size attribution is judged under C-06.

**Strongest reading.** Boundaries moved faster in the coarser film; intrinsic mobility is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4
- **Would settle it:** Local stress or strain mapping with the velocity measurement.
- **Summary:** Faster motion is shown; mobility is not separated from driving force.

### C-08: Ni curvature literature

**Check.** Bhattacharya et al. report uncorrelated velocity and curvature in Ni annealed at 800 °C, read as the accepted manuscript [C-003]. Ref. [35], cited alongside for simulated Al, could not be read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** The source reports exactly this.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06
- Registry changes made in this phase: none
