# Phase 3: Group D, Gas front and traversal-time scaling

### D-01: Precursor is unimportant to contamination

**Claim (verbatim).** "Because this precursor carries very little mass, however, the subsequent motion of the bulk front governs the transport of contamination through the cavity." (p. 5)

**Internal evidence.** The inset shows x_f reaching about 1.37 m, past the last iris, near 1.2 ms for L_A = 0.5 and then retreating to about 0.87 m. It therefore meets the paper's own threshold definition at the exit an order of magnitude before t_trav (12 ms). No particle or species transport is simulated.

**Literature.** The group's review notes that a vacuum break can carry dust and other particles [C-007].

**Alternatives.** Particulates are carried by gas velocity and drag, not by mass fraction; a fast low-density stream could move fine particles early. A continuum model is also doubtful for the rarefied precursor. The authors could answer that drag in so thin a gas is weak; the paper does not estimate it.

**Standard practice.** P-9: the rule that discards the precursor when extracting t_trav is not stated.

**Strongest reading.** The precursor carries little mass; bulk condensable gas arrives on the longer time.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b inset, p. 5
- **Would settle it:** A statement of the precursor-exclusion rule and an estimate of particle transport in the precursor.
- **Summary:** Little mass does not show that particle contamination waits for the bulk front.

### D-02: Staircase-like front

**Claim (verbatim).** "In contrast to the smooth deceleration observed in a uniform tube, the bulk front advances in a pronounced staircase-like manner." (p. 5)

**Internal evidence.** Fig. 4b shows plateaus separated by jumps spaced about one cell (0.115 m) for L_A = 0.05 and 0.1, and weaker ones at higher L_A. The uniform-tube curve of Fig. 1d is smooth.

**Literature.** None needed.

**Alternatives.** A threshold on a sawtooth ṁ(x) (Fig. 4a) with downstream-most crossing tends to produce jumps; the plateaus are long compared with that, so the geometry explanation is the plainer one.

**Standard practice.** P-9: no other threshold is shown.

**Strongest reading.** The simulated front, as defined, advances cell by cell.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** Plateaus spaced by one cell are plainly visible.

### D-03: Cause of the retardation

**Claim (verbatim).** "We find that the repeated cell geometry produces staircase-like gas-front propagation, as impingement, recirculation and localized cryopumping strongly retard the bulk flow within each cell." (Abstract)

**Internal evidence.** Impingement and recirculation appear in Fig. 3b and deposition in Fig. 3c. The fall of ṁ along the cavity (Fig. 4a) shows that condensation removes much of the inflow, and the smooth uniform-tube curve (Fig. 1d) points to the geometry for the steps. No run switches off condensation, and none compares a smooth tube of equal volume or surface.

**Literature.** Condensation slowing in uniform tubes is well documented [C-002, C-003].

**Alternatives.** Filling a volume that alternates between wide and narrow sections would give a stepwise front even in a warm vessel; the share due to cryopumping against volume filling is not measured.

**Standard practice.** P-6 not met for the mechanism.

**Strongest reading.** Cell geometry produces a stepwise front in a simulation where condensation strongly depletes the flow; which of the listed causes sets the plateaus is not separated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4b
- **Would settle it:** The same cavity run with a non-condensing wall, comparing plateau durations.
- **Summary:** No control separates cryopumping from plain volume filling.

### D-04: Power-law fit

**Claim (verbatim).** "Over the simulated range, the dependence is described remarkably well by ttrav = (5.4 ms) · LA−1.19 , with R2 > 0.999." (p. 5, Fig. 4c)

**Internal evidence.** Points read from Fig. 4c: 192.9, 86.8, 36.2, 20.7, 15.4, 12.2 ms. The printed law gives 190.8, 83.6, 36.7, 22.6, 16.1, 12.3 ms, within −4 to +9 percent, and linear-scale R² = 0.9992. A log-space fit of the same points gives b = −1.22, a = 5.0 ms; dropping any one point gives −1.21 to −1.23. Local exponents range from 1.03 to 1.38. The linear-scale R² is dominated by the 193 ms point. No uncertainty on a or b.

**Literature.** None needed.

**Alternatives.** None for a description of the six points.

**Standard practice.** P-15: the fitting space is not stated.

**Strongest reading.** The printed law describes the six simulated values.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** Recomputed: fits the six points, R2 0.999, exponent about -1.2.

### D-05: Robust scaling over a broad range

**Claim (verbatim).** "Across a broad range of breach sizes, the cavity traversal time follows a robust power-law scaling with leakage area" (Abstract)

**Internal evidence.** The range is one decade, L_A = 0.05-0.5, six runs, one cavity, one stagnation state (100 kPa, 300 K). Nothing varies h, the frost density, the mesh or the front threshold for t_trav. The threshold is a fixed 0.001 kg/s, which by the review's estimate is 2.3 percent of the inflow at L_A = 0.05 and 0.23 percent at 0.5, so it is not the same criterion across the sweep. In Fig. 4a at 5 ms a threshold near 0.007 kg/s would place the front about one cell upstream of the 0.001 kg/s value.

**Literature.** Freeze-range work by the group finds power laws in mass flux for tubes [C-006]; it does not test this one.

**Alternatives.** Part of the departure of the exponent from −1 could come from the threshold.

**Standard practice.** P-9, P-17, P-18 not met.

**Strongest reading.** For this model and these settings, t_trav falls with L_A roughly as L_A^-1.2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a-c, p. 5
- **Would settle it:** The exponent for two other thresholds (including one proportional to inflow), the fine mesh, another h and another P0.
- **Summary:** Holds for six runs of one model; robustness to model and threshold choices is untested.

### D-06: Physical argument for the exponent

**Claim (verbatim).** "The simulated exponent of −1.19 is close to this prediction, with the modest deviation likely reflecting the nonlinear evolution of cryocondensation and wall heating." (p. 6)

**Internal evidence.** With inflow ∝ L_A, the mass supplied by t_trav (0.177 kg/s × L_A/0.2 × t) is 8.5, 7.7, 6.4, 5.5, 5.4, 5.4 g across the sweep: it falls by a third, so the premise that removal varies weakly holds only roughly. The argument for −1 is sound as a leading order. The cause of the excess is not tested.

**Literature.** None needed.

**Alternatives.** Threshold choice (D-05), longer exposure of cold walls at small L_A, or heat-transfer regime changes.

**Standard practice.** 'Likely' marks it as a suggestion.

**Strongest reading.** Leading-order t ∝ 1/L_A, with a steeper simulated dependence of unestablished origin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, p. 6
- **Would settle it:** Deposited mass and gas inventory at t_trav for each run.
- **Summary:** Leading order is sound; the cause of the deviation is not shown.

### D-07: Quantitative guidance for protection systems

**Claim (verbatim).** "providing quantitative guidance for the response time of beamline isolation and protection systems." (Abstract)

**Internal evidence.** The numbers are for a single nine-cell cavity with a 0.3 m warm-to-cold inlet tube, a breach on the axis at one end, a 0 Pa outlet, nitrogen, 100 kPa and 300 K. A cryomodule string, air, other breach shapes and the precursor are not covered. To use the law one needs S_tube, written with D_i (25.4 mm for the test tube, p. 3); the nine-cell inflow in Fig. 4a implies the 70 mm bore. The paper does not state that these are limits of the guidance.

**Literature.** Measured speeds in full cryomodules are a few m/s [C-007]; the paper does not compare its values with them.

**Alternatives.** Not applicable.

**Standard practice.** P-17 not met (B-05, A-02).

**Strongest reading.** Order-of-magnitude times, tens of milliseconds, for one cavity under one idealised breach.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 4c; C-007
- **Would settle it:** A multi-cavity run and a comparison with a cryomodule vacuum-loss measurement.
- **Summary:** Single cavity, one breach condition, unvalidated regime.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05
- Registry changes made in this phase: none
