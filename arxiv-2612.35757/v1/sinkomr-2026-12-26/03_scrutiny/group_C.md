# Phase 3: Group C

### C-01: simulation consistent with interface electrons

**Claim (verbatim).** "Numerical simulations are consistent with a significant fraction of the charge jumps arising from trapping of individual electrons at the top semiconductor-to-oxide interface."

**Internal evidence.** Fig. 4b: the model curve ends near 0.25 e, lies below the data between about 0.05 and 0.075 e, above it by about a factor of 2 to 3 around 0.1–0.2 e (read from the log axis), and lacks the peak near 0.057 e and the tail to 0.5 e. The model is rescaled to the experimental counts and sign ratio. Even so, a sizeable share of the normalised model (about 40%, read from the plot) lies under the data in the bins where it overshoots. No simulated distribution for the dislocation network, quantum well or buffer is shown, so the data are not shown to prefer the top interface. Simulation geometry, voltages and screening are not given.

**Literature.** Interface traps are well documented: [22], [25], [39], [38] [C-007, C-008, C-003, C-004].

**Alternatives.** Traps at other depths, or a mixture; nothing in the paper excludes them.

**Standard practice.** P-4, P-8: comparing several depths with a stated goodness of fit would be needed to prefer one depth, which the claim does not assert.

**Strongest reading.** As written: single electrons at the top interface can produce jumps of the observed size and can account for a significant fraction of them. The paper states the undercount and overcount itself. The comparison does not select this depth over others. Sec. V ("The majority of these events are due to single electrons trapping very close to the dots") goes further than this comparison shows.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** To select a depth: simulated distributions for at least two others, compared quantitatively.
- **Summary:** The hedged consistency statement holds; the single-depth comparison does not show that this depth is preferred.

### C-02: 94% within distribution

**Claim (verbatim).** "we observe that 94% of experimental jumps for all dot combination measurements fit within this distribution, which has no tunable parameters and is solely based on electrostatics."

**Internal evidence.** The black curve cuts off near 0.25 e; 6% of jumps are larger. Jumps below 0.029 e are excluded. The shapes differ (C-01). 'No tunable parameters' holds for the shape only; normalisation and sign ratio come from data.

**Literature.** None.

**Alternatives.** Any depth whose maximum is at least 0.25 e would score similarly.

**Standard practice.** P-3, P-20.

**Strongest reading.** 94% of the retained jumps are no larger than the largest single-electron interface jump simulated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** State the definition and give a distribution-distance statistic.
- **Summary:** This is the fraction of jumps below the model's maximum, not a goodness of fit.

### C-03: sign fractions

**Claim (verbatim).** "during the 1 s illumination period, 0.85 ± 0.045 of events are ΔQ0 > 0 jumps, while during the 10 s dark period 0.55 ± 0.059 of events are ΔQ0 > 0 jumps."

**Internal evidence.** Fig. 3 counts: light 1807/2136 = 0.846; dark 337/560 = 0.602±0.021. Unweighted mean ± population s.d. of the six per-sensor fractions: light 0.844±0.048, dark 0.557±0.058, close to the printed values. The method and the meaning of ± are not stated. PS alone: 188/279 = 0.67 dark. Fig. 2b (P1 and PS together): 105/152 = 0.69 dark.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** P-3, P-15.

**Strongest reading.** About 0.85 positive in the light and 0.53–0.69 in the dark, depending on dot and data set.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3
- **Would settle it:** State how the fractions and uncertainties are formed.
- **Summary:** Light value reproduces; the dark value is an unweighted mean over sensors, below the pooled 0.60.

### C-04: no sign bias in the dark

**Claim (verbatim).** "The bias in the sign of the trapped charge is not present for jumps that occurred in the dark, which is suggestive that these events are not due to charge carriers traveling through the substrate"

**Internal evidence.** 337/560 = 0.60, which is 4.8σ from 0.5 by binomial counting. The bias is carried by PS (188/279, 0.67) and in Fig. 2b both P1 (77/112, 0.69) and PS (28/40, 0.70) show it; the five top-row sites of Fig. 3 pooled give 149/281 = 0.53±0.03. The bias is weaker than in the light, but present.

**Literature.** None.

**Alternatives.** The dark jumps may include late-arriving carriers from the pulse (Fig. 4c tail), which would carry the illumination bias.

**Standard practice.** P-19.

**Strongest reading.** The sign bias is weaker in the dark than in the light, and is not seen in the pooled top-row sites of Fig. 3. The inference that dark jumps involve no substrate carriers does not follow.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 3
- **Would settle it:** Sign fraction against time after the pulse, per sensor.
- **Summary:** The paper's own dark counts are biased positive (337 of 560).

### C-05: 0.9 s time constant

**Check.** The dashed curve falls from about 33 counts per bin to a floor near 7 with a scale near 1 s. No uncertainty or fit range rationale is given (P-3); later bins scatter above the floor.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted exponential follows the histogram.

### C-06: at least 20% from rearrangement

**Claim (verbatim).** "We assume that these rearrangement events also occur while the laser is on, and attribute at least 20% of ΔQ0 < 0 jumps measured while the laser is on due to charge rearrangement."

**Internal evidence.** Carrying the steady dark rate into the pulse gives about 223 negative jumps/10 s = 22 per s of 329 negative light jumps, about 7%. Using the rate just after switch-off (about 40 per 0.2 s, about 200 s^-1, with about 40% negative) gives about 25%. The first is the natural floor; the second includes whatever follows the pulse.

**Literature.** None.

**Alternatives.** The decaying tail may be carriers still arriving rather than rearrangement.

**Standard practice.** P-4, P-15: give the arithmetic.

**Strongest reading.** Some negative light jumps have the same origin as dark jumps; between roughly 7% and 25% on these assumptions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Show the derivation.
- **Summary:** No calculation is given, and the figure does not make 20% a lower bound.

### C-07: vast majority during illumination

**Claim (verbatim).** "the vast majority of events are during the period that free charge carriers are actively being generated in the substrate by the laser."

**Internal evidence.** Fig. 3: 2136 of 2696 (79%); Fig. 2b: 1043 of 1195 (87%). The dark total in the Fig. 4c histogram (about 560) matches Fig. 3, but its five laser-on bins sum to about 390 (read at 1600 dpi), against 2136. On Fig. 4c the laser-on share would be about 40%. The paper does not explain the difference.

**Literature.** None.

**Alternatives.** The inset on-bins may be scaled or a subset; not stated.

**Standard practice.** P-14, P-16.

**Strongest reading.** Per unit time, jumps are far more frequent with the laser on.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4c
- **Would settle it:** Say what the laser-on bins of Fig. 4c count.
- **Summary:** Figs. 2b and 3 agree (about 80–87%), but Fig. 4c's inset shows far fewer laser-on events.

### C-08: peak not an algorithm artefact

**Claim (verbatim).** "It is also unlikely that this peak is caused by some selection bias from our jump fitting algorithm, as it is not duplicated on the other side of the distribution."

**Internal evidence.** The bump near 0.057 e is clear for P0 and B1, weaker for P1, B2, P2 where the bin near 0.025 e is as high or higher. Positive and negative populations differ fivefold, so absence on the negative side is weak evidence. No injected-step test is shown.

**Literature.** None.

**Alternatives.** Feedback step response, DBSCAN radius, binning.

**Standard practice.** P-24: inject synthetic steps.

**Strongest reading.** The bump is unexplained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 5
- **Would settle it:** Run injected steps of random size through the detector.
- **Summary:** An algorithm or calibration artefact need not be symmetric in sign.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
