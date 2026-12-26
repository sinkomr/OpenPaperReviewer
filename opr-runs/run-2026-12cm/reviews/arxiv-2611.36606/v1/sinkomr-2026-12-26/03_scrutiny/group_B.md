# Group B: Exponents and friction

### B-01: Deviation at large rolling friction

**Check.** Fig. 2b shows the high-mu_r points rising only from about 2 to 4 while low-mu_r points reach 10. As an observation this stands; what the deviation measures is taken up in B-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The high-friction curves plainly leave the squared-exponential form.

### B-02: Crossover of the exponent with rolling friction

**Claim (verbatim).** "the data reveal a clear crossover from α = 2 at low µr to α ≲ 1 at high µr (Fig. 2(c))." (Results, p. 3; Fig. 2c; Supplement S1)

**Internal evidence.** Supplement S1 states that at large mu and mu_r arches form at flow onset, so <s> counts the particles already below the arch, <s> ~ (w/d)^2, and that the fitted alpha values there are unreliable. Recomputed: <s> = C (w/d)^2 with no clogging statistics at all, over w/d = 3.2 to 7.7, gives a log-log slope of ln(<s>+1) against ln(w/d) of 0.6 to 0.7 for C = 0.6 to 1 and reproduces the range 2 to 4 of Fig. 2b. The plotted plateau (about 0.75) is therefore not an exponent of equation (1). The decline from 2 to about 1.4 at intermediate mu_r, where avalanches are longer, is not affected in the same way.

**Literature.** The constant-probability method requires that there be no start-up transients [C-001].

**Alternatives.** Transient discharge (stated by the paper) accounts for the plateau; nothing excludes it.

**Standard practice.** P-18: avalanches dominated by the initial condition should be excluded or the system restarted differently.

**Authors' best reply.** The text (p. 3) and Supplement S1 already flag the bias. The same passage still states a crossover to α ≲ 1, and Figs. 2c and 5 use the plateau, so the flag does not cover the conclusion.

**Strongest reading.** alpha falls below 2 as rolling friction rises; a value at or below 1 is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Supplement S1, Fig. S1c; Fig. 2b,c; C-001
- **Would settle it:** Steady-state avalanche statistics at high mu_r (much larger w/d, or a preparation that removes the initial population), or the distribution of s showing an exponential form.
- **Summary:** The high-friction plateau is what a start-up transient alone would give, as the supplement says.

### B-03: Exponents for non-circular particles

**Claim (verbatim).** "yielding values ranging from α = 2.1 ± 0.3 for three-lobed gears to α = 1.1 ± 0.1 for experimental crosses." (Results, p. 3; Fig. 2c margin)

**Internal evidence.** alpha is the log-log slope of ln(<s>+1) against w/d, which equals the exponent only if <s>+1 = exp[b (w/d)^alpha] with no prefactor. Refits of the six experimental cross points: unweighted slope 1.55 (jackknife 0.36); weighted by the plotted bars 1.2 (0.13). With a free additive constant in ln(<s>+1), alpha = 1.1 gives chi-square about 3.5 and alpha = 2 about 5.8 (using the plotted bars, themselves uncertain, A-03) for four degrees of freedom, so both are acceptable. For three-lobed gears alpha = 1 and 2 fit equally well with an intercept (A-05); the unweighted log-log slope is 2.4.

**Literature.** Forms with and without prefactors are in use; [21] normalises to <s> = 0 at w/d = 1 [C-004].

**Alternatives.** A prefactor different from one, or a few poorly sampled points, changes the fitted slope.

**Standard practice.** P-3, P-19: fit with a free prefactor and state range and weighting.

**Authors' best reply.** The slope is the exponent of equation (1) as written (p. 1), and a weighted refit within that convention gives 1.2, close to 1.1. The shape effect does not rest on the experimental value: simulated crosses and six-lobed gears stay sublinear with a free constant (A-05), and Fig. 1e shows crosses far below disks.

**Strongest reading.** Under the convention of equation (1), crosses have a lower log-log slope than three-lobed gears; the quoted values and errors do not include the choice of convention or weighting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; Methods; Fig. 2c
- **Would settle it:** Refits with a free prefactor over a wider w/d range with more clogs per point.
- **Summary:** Exponents assume no additive constant and depend on fit weighting.

### B-04: Equivalence of sliding and rolling friction

**Claim (verbatim).** "all data collapse onto a single curve, demonstrating that the ability of particles to both slide and roll dictates the scaling of the clogging probability with the ratio w/d." (Results, p. 5-6; Fig. 5)

**Internal evidence.** The mapping mu_r = 2 mu follows from equating the torque thresholds (recomputed: R mu Fn = (R/2) mu_r Fn). In Fig. 5 the two series agree within bars through the crossover (2 mu or mu_r of 0.02 to 0.5). The plateau points share the transient of B-02. The Methods say the rolling pseudo-force does not enter the force balance while sliding friction does, so equal thresholds do not make the two cases mechanically identical.

**Literature.** Not applicable.

**Alternatives.** Agreement in the plateau can come from both series being transient-dominated.

**Standard practice.** P-8: the crossover region carries the test.

**Strongest reading.** In the crossover region the two friction limits give similar alpha under mu_r = 2 mu.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Methods
- **Would settle it:** Collapse of steady-state data only.
- **Summary:** Collapse holds through the crossover; the plateau and the mechanics of equivalence are weaker.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04
- Registry changes made in this phase: none
