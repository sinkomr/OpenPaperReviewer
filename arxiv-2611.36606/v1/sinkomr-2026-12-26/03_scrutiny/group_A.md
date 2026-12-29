# Group A: Experiments, simulations and the shape effect

### A-01: Disks compatible with squared scaling

**Check.** Refitting the four read points gives a residual of about 0.1 about a line in (w/d)^2 (slope 0.72, intercept 1.1), well inside the bars. The span, (w/d)^2 = 2.4 to 5, is too narrow to discriminate exponents, which the claim ("compatible") does not assert. The points lie far above the literature circular-particle line.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Four points with large bars are compatible with a line, though they barely test it.

### A-02: Weaker size-ratio dependence for crosses

**Check.** Six experimental cross points rise from 0.8 to 5.4 over (w/d)^2 = 4.5 to 40.5 (about 0.12 per unit), against 0.38 per unit for the literature circular line and about 0.7 for the measured disks. The size of d for a cross is a convention, but it rescales the axis by a constant and cannot by itself close a factor of three. The cited simulation abstract [C-005] reports shape-dependent clogging, not this comparison.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Measured crosses rise far more slowly than disks in the same plot.

### A-03: Number of clogs behind the experimental points

**Claim (verbatim).** "To ensure the statistical convergence of the average avalanche size, approximately 30 clogs are recorded for each particle shape and constriction width." (Methods, p. 8; Fig. 1 caption)

**Internal evidence.** The caption says the bars are the standard error of a binomial proportion with p = 1/(<s>+1). For K clogs that gives a relative error on p, hence an error on ln(<s>+1), of sqrt((1-p)/K), at most 0.18 for K = 30. Read half-bars are about 0.46, 0.8, 1.4 and 1.2 for the four disk points, which imply K of roughly 4, 1.5, 0.5 and 0.7, and 0.47 for the smallest cross point, K of about 3. The other cross points (bars about 0.2 to 0.36) imply K of about 1 to 23, the largest (w/d)^2 the fewest. The caption does not say what the number of binomial trials is. If it is the number of clogs (30), the error on ln(<s>+1) would be sqrt(<s>/30): 0.7, 1.0, 1.5 and 1.8 for the disks, not far from the bars, but about 2.7 for the largest cross point, where the bar is about 0.35. Neither reading reproduces all the bars with 30 clogs.

**Literature.** No outside source is needed; this is the arithmetic of the stated estimator.

**Alternatives.** The bars may have been computed by a different estimator than the caption states, or "about 30" may be a pooled number. Nothing in the paper says which.

**Standard practice.** P-13, P-15: the number of clogs and particles per plotted point is needed.

**Strongest reading.** The bars, the stated count and a binomial estimator cannot be reconciled from what is given; which of them is off cannot be told, so the count itself is not contradicted. The conclusions drawn from Fig. 1e on disks against crosses survive: at (w/d)^2 of 4 to 5 the disks lie near 4.3 to 4.6 and the cross near 0.85, more than the plotted bars.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1 caption and Fig. 1e error bars
- **Would settle it:** A table of clogs and discharged particles per experimental point, and the error formula used.
- **Summary:** Plotted errors cannot be reproduced from about 30 clogs; count and formula need stating.

### A-04: Listed particle sizes

**Claim (verbatim).** "We focus on circular particles with diameter 270 ≤ d ≤ 379 µm, and crosses with arm length a ∈ {100, 200} µm (arm width a/2)." (Methods, p. 8)

**Internal evidence.** With d = sqrt(2) a and w = 600 or 900 um, a = 100 or 200 um can give only (w/d)^2 = 4.5, 10.1, 18 and 40.5. Fig. 1e has cross points also near 7 and 24. Video S1 shows disks of d = 257 um, below the stated 270 um, and Video S2 crosses with a = 120 um. The frames viewed agree in scale with these captions.

**Literature.** Not applicable.

**Alternatives.** The video particles may be demonstrations not included in the statistics; that does not account for the points near 7 and 24.

**Standard practice.** P-12: the list of samples should cover every plotted point.

**Strongest reading.** The stated sizes describe part of the experimental data set.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supplementary Videos S1, S2 captions; Fig. 1e
- **Would settle it:** A table of (particle size, w, clogs) for every point in Fig. 1e.
- **Summary:** Videos and plotted points use sizes outside the listed set.

### A-05: Simulated shape dependence

**Claim (verbatim).** "ln(⟨s⟩ + 1) scaling linearly with (w/d)2 for three-lobed gears, and sublinearly for crosses and six-lobed gears." (Results, p. 2; Fig. 1e)

**Internal evidence.** Refits of read points: for simulated crosses and six-lobed gears a line in w/d (with intercept) has residual 0.10 to 0.11, against 0.23 to 0.25 for a line in (w/d)^2, so sublinearity in (w/d)^2 holds with a free prefactor. For three-lobed gears the two forms fit equally well (residuals 0.05 and 0.06) over (w/d)^2 = 3.4 to 7.7.

**Literature.** Not applicable.

**Alternatives.** Over a factor 1.5 in w/d, curvature from alpha = 1 versus 2 is within a prefactor change.

**Standard practice.** P-19: a wider range for three-lobed gears.

**Strongest reading.** Crosses and six-lobed gears are sublinear in (w/d)^2; three-lobed gears are compatible with linear.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e
- **Would settle it:** Three-lobed gear data to (w/d)^2 of 20 or more.
- **Summary:** Sublinearity of crosses and six-lobed gears holds; three-lobed linearity is not discriminated.

### A-06: Shape-dependent deviation

**Check.** The experimental crosses, simulated crosses and six-lobed gears all flatten relative to the circular line, with simulation crosses favouring a sublinear form with free prefactor (A-05). The experimental evidence alone is weaker (B-03), but the difference from disks is clear.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Curves for different shapes differ clearly in experiment and simulation.

### A-07: Cited breakdown for polygons and rods

**Claim (verbatim).** "polygonal and rod-like particles reveal a breakdown of the scaling, with ⟨s⟩ increasing more slowly than predicted by equation (1) [28, 29]." (Introduction, p. 1)

**Internal evidence.** Fig. 1e replots polygon data attributed to [28] that do rise more slowly than the circular line, which supports the polygon half as replotted. Nothing in the paper shows rod data.

**Literature.** The abstract of [28] reports shape and restart-protocol dependence [C-005]; that of [29] reports higher clogging probability for elongated grains in 3D hoppers [C-006]. Neither abstract states a slower-than-equation-(1) growth; full texts were not reached.

**Alternatives.** Higher clogging probability is not the same as a lower exponent.

**Standard practice.** Reading the two papers.

**Strongest reading.** Polygons, as replotted in Fig. 1e, deviate.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-005; C-006
- **Would settle it:** The full texts of [28] and [29].
- **Summary:** Only abstracts of the two sources were reached, and neither states this.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
