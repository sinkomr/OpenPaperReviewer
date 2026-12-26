# Review of "Observation of Conditional Hydrodynamic Brownian Motion"

| | |
|---|---|
| Paper | arXiv:2612.06118, v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper conditions a long equilibrium record of an optically trapped microsphere in acetone on the particle's velocity at several past times, and compares the subsequent mean motion and spread with linear Gaussian theory that includes hydrodynamic memory. The central experimental result holds: with v(0) near zero, the sign of v(-6 µs) produces a mean motion of up to a few hundred picometres that follows the theory, and using more past velocities lowers the spread of the position by a small, resolved amount. This review reproduced the theory curves independently and found that a memoryless particle with finite-difference velocity error would give a much smaller signal of the opposite sign. No Critical or Major problem was found. There are errors in printed formulas and units (Eqs. 25, 30, B12, C6, Fig. 2) that do not appear to affect the data curves, and an unmodelled finite-difference effect at the shortest lags. The information measure is written out only for the force at one time and is not evaluated for the data.

**In plain language.** A tiny glass bead jiggling in liquid drags some of the liquid with it, and the liquid "remembers" how the bead moved a few millionths of a second ago. By picking out moments with a particular recent history, the paper shows that this memory changes what the bead does next, as theory predicts. The effect is real but small, and a few formulas and labels need correcting.

## 2. What the paper establishes

- The Gaussian theory of conditioning on several past velocities (A-01, A-02, A-03) is correct, and it supplies what is needed to compute mutual information with future statistics (A-04).
- The hydrodynamic expressions Eqs. 23-28 are correct for ideal velocities (C-01).
- A conditional mean trajectory of the predicted size and sign is measured (D-02), and it shows the influence of the conditioned fluid memory (D-04, F-01). Both signs of the second velocity are shown, a good internal check.
- More past velocities reduce the position variance by a resolved amount (E-02, E-04, F-06), at most about 8 % by this review's calculation.
- The exponential-kernel example agrees with simulation (B-01), and the paper states plainly that the second moments already imply these correlations (F-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- Note on A-04 (Supported): Eq. 19 is written for the force at one time and is singular for the hydrodynamic force; writing out the information for a future position, and evaluating it for the data, would make the abstract's statement concrete.
- B-02: Fig. 2 plots mutual information in nats (0.345 at t = 0.005) while Eqs. 18-19 use log base 2 (0.498 bit).
- B-03: Eq. B12 prints the explained variance in place of the conditional variance; "N = 5T" should be Nδt = 5T; Eq. B2 has a stray "a".
- B-04 (cosmetic): Fig. 2 axis says v(-1) ≈ 0.5; caption and App. B say -0.5.
- C-02: Eq. 25 (and 29) has a γB term of the opposite sign to Eq. C2 and to [41] [C-001]; as printed it does not give the correct propagator; in the root convention that makes B the Green function, the +γ√τf D term of Eqs. 25, C2 and [41] also has the wrong sign; Eq. C6 misses a square root.
- C-03: Eq. 30 lacks the convolution with B(t) and has units of force.
- D-01: Δv is undefined, the condition is one-sided as written, event counts are absent.
- D-03: the Fig. 3 error bars are described only as set by "the variance" of six records.
- D-05: the short-lag deficit is plausibly from finite differencing, but the single-neighbour explanation is incomplete and was not tested.
- E-01: theory and data agree well from about 10 to 100 µs; some points at 1.5 and 5 µs are low by about a factor of 2 with error bars far smaller; no 0.75 µs point is shown; long lags are unconstrained.
- E-03: the text speaks of velocity fluctuations; only position variance is shown.
- E-05: the "correlated noise source around 10 µs" is not demonstrated.
- E-06: the explanation for the limited reduction is too vague to test.
- F-03: "validate the work in [42]" should read "is consistent with" [C-002].
- F-04: [42] does not discuss the equivalence of the two Langevin representations [C-002].
- F-07: the data deposit could not be opened in this run.
- Wording: "Marokivan", "course-grained", "aide", "Fig. D" for Fig. 7, stray comma in Eq. 13; [41] is cited without an identifier and with a slightly different title.

## 6. References

[41] supplies the data, calibration and method, and differs from Eq. 25 in one sign (γB); they share the D sign questioned under C-02. [42] (read as preprint) supports the statements about repeated measurements but not the link to the two GLE forms. The Clercx-Schram paper [71] could not be read; the theory was checked by independent calculation. A preprint of Huang et al. reports fitting it to trapped-particle data [C-003] but does not print its formulas. [43] (read as preprint) is an information-theoretic treatment of non-Markovian history dependence [C-004].

## 7. Methods

Theory curves are reproducible from the stated radius and stiffness plus fluid and particle properties found in [41]. The sign-reversal comparison is a sound check. Gaps: the velocity estimator is not applied to the theory; calibration uncertainty (about ±10 % on the fluctuation curves) is not shown; stencil, window and counts are missing; no code.

## 8. What would settle the open questions

1. Theory curves computed with the actual velocity estimator and filtering, and residuals on a signed scale including 0.75 µs.
2. Corrected Eqs. 25, 29, 30, B12, C2, C6 and Fig. 2, with code.
3. A null analysis on empty-trap or sign-shuffled data.
4. Theory uncertainty bands, event counts and error-bar definitions.
5. The information about a future position, evaluated on the data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: two-velocity conditioning gives a net force | established |
| A-03: conditional covariance | established |
| A-04: mutual information between history and future | established |
| D-02: conditional mean trajectories measured and match theory | established |
| D-04: double conditioning reaches nontrivial fluid states | established |
| E-02: more velocities model the fluid better | established |
| F-01: relaxation of particle and bath observed | established |
| F-02: formalism applied to data | established |
| F-06: knowledge of the past improves predictions | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Thermal-velocity function | 1 | Supported | none | High |
| A-02 | Two-velocity conditioning gives a net force | 2 | Supported | none | High |
| A-03 | Conditional covariance | 2 | Supported | none | High |
| A-04 | Mutual information between history and future | 2 | Supported | none | Medium |
| B-01 | Exponential-kernel curves and simulation | 1 | Supported | none | High |
| B-02 | Mutual information curve | 1 | Partially Supported | Minor | High |
| B-03 | Printed variance of the simulated force | 1 | Contradicted | Minor | High |
| B-04 | Axis label of Fig. 2 | 1 | Contradicted | Cosmetic | High |
| C-01 | Hydrodynamic thermal-velocity function and conditional mean | 2 | Supported | none | High |
| C-02 | Position-conditioned mean trajectory | 1 | Contradicted | Minor | High |
| C-03 | Subtracted prediction for the fluctuation analysis | 2 | Contradicted | Minor | High |
| C-04 | Convergence of numerical integration | 1 | Supported | none | Medium |
| D-01 | Selection of near-zero velocity | 1 | Partially Supported | Minor | High |
| D-02 | Conditional mean trajectories agree with theory | 2 | Supported | none | High |
| D-03 | Uncertainty from six records | 1 | Partially Supported | Minor | Medium |
| D-04 | Double conditioning reaches nontrivial bath states | 2 | Supported | none | High |
| D-05 | Cause of the short-time deviation | 1 | Partially Supported | Minor | Medium |
| E-01 | Fluctuation theory matches the data (1 vs 3 and 2 vs 4 velocities) | 2 | Partially Supported | Minor | High |
| E-02 | More velocities model the fluid better | 2 | Supported | none | High |
| E-03 | Velocity prediction | 1 | Unsupported | Minor | High |
| E-04 | Diminishing returns | 1 | Supported | none | Medium |
| E-05 | Correlated noise near 10 µs | 1 | Unsupported | Minor | Medium |
| E-06 | Limit on reducing fluctuations | 1 | Unsupported | Minor | Medium |
| F-01 | Observation of particle and bath relaxation | 2 | Supported | none | Medium |
| F-02 | Formalism applied to data | 1 | Supported | none | High |
| F-03 | Validation of Muruga et al. | 1 | Partially Supported | Minor | High |
| F-04 | What [42] is cited for | 1 | Partially Supported | Minor | High |
| F-05 | Second moments suffice | 1 | Supported | none | High |
| F-06 | Better predictions from the past | 1 | Supported | none | High |
| F-07 | Data availability | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Boynewicz et al., arXiv:2508.05031 | full_text | confirmed |
| C-002 | Muruga et al., doi:10.1038/s41567-026-03442-w (preprint read) | full_text | confirmed |
| C-003 | Huang et al., arXiv:1003.1980 | full_text | corrected |
| C-004 | Leighton and Lynn, arXiv:2512.13933 | full_text | confirmed |
| C-005 | Clercx and Schram, doi:10.1103/PhysRevA.46.1942 | metadata | unverified |

## Appendix C: Limits of this review

- The raw data were not analysed; the Dryad host is blocked in this environment.
- The recalculations use fluid and particle properties from [41] and, for the estimator model, an assumed central eighth-order stencil with no detector noise or filtering. They test the curves and alternatives, not the authors' pipeline.
- Values read from figures carry about ±10 % reading uncertainty on log axes.
- [71] was not read; Kubo [6], London [56] and Flyvbjerg-Petersen [68] were not opened. No finding rests on them.
- [42] was read as a preprint.
