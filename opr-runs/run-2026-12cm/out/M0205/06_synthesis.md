# Review of "Two-dimensional confinement governs the size evolution of in-vitro biomolecular droplets"

| | |
|---|---|
| Paper | arXiv:2612.19589, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that DNA-nanostar droplets (and, in three runs, protamine/citrate droplets) settled on a passivated surface coarsen with exponents near -0.6 (number) and 0.2 (radius) instead of -1 and 1/3, with a narrow size distribution, and explains this by droplets that move in two dimensions while keeping three-dimensional volume. The core result holds. A check made for this review, integrating the paper's own rate equation with its own measured diffusion coefficients and no fitted timescale, reproduces the final droplet number within about 11% for eight of ten runs (the two densest miss by 22 to 26%). Two things need correction. The claimed contrast of a nearly symmetric distribution with a "strongly positively skewed" 3D one does not appear in the paper's own curves: its two Smoluchowski curves have equal skewness, and the difference is width. The extension to the published slow-coarsening literature is not shown. A smaller point: the printed logarithmic term lacks a factor 1/2, which bears on the inferred diffusion exponent of 2 and on the extra physics proposed to explain it.

**In plain language.** Small droplets that sink to a glass surface can only wander sideways, so they meet and merge less often, and the average droplet grows more slowly. The paper shows this convincingly for its own samples. It overstates how different the spread of droplet sizes looks, and it has not shown that other laboratories' slow growth has the same cause.

## 2. What the paper establishes

- Ten runs over a sevenfold range of dense-phase fraction coarsen far more slowly than the 3D laws: from the plotted data, mu = 0.49 to 0.68 and nu = 0.14 to 0.20 (B-01, B-03).
- The droplets move freely (linear mean-square displacements), and settling times match Stokes estimates (A-01, A-02).
- Lateral diffusion falls faster with radius than Stokes-Einstein, and a wall-drag calculation follows the data (E-01, E-04).
- Size distributions collapse onto one curve, with the width of the 2D-3D theory and not of the 3D one (C-01, C-05).
- The 2D diffusion, 3D volume model accounts for these data quantitatively (D-01, D-02). The integration with measured D(R) is a check of this review, not of the paper, and it strengthens the conclusion.
- Slow growth does not by itself require anomalous mechanisms (F-02).

Sound practice: a wide range of conditions, two gap widths, additional dilute samples for D(R), direct diffusion measurements independent of the size statistics, and stated limits from drift in the densest runs.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The difference from 3D is in width, not symmetry (C-03, C-04)

In R/<R>, the paper's Fig. 3C Smoluchowski curves have coefficient of variation 0.34 and skewness +0.26 (3D-3D) and 0.23 and +0.27 (2D-3D). A Monte Carlo made for this review agrees (0.34 and about 0.27; 0.22 and 0.2 to 0.3 at gamma = 2.2). The paper's simulation curves do differ (+0.16 for 3D, +0.04 for 2D), but both values are small. The measured distributions (Fig. 3A data) have skewness -0.15 to -0.73, so they are not closer to symmetric than the 3D prediction. What the data do show is a distribution about 1.5 times narrower, in agreement with the 2D-3D model. Resolution: report the moments and reword.

#### I-2: Explanation of the published discrepancy (F-01)

The experiments show the effect in the authors' two systems. The studies cited for slow growth, as read here, are mostly not sedimented-droplet coalescence: solution light scattering (Hochmair et al. [C-002]), living cells (Muñoz-Gil et al. [C-003]), human cell nuclei (abstract of Banerjee et al. [C-008]), free-flowing holography (von Hofe et al. [C-006]) and bulk X-ray scattering (preprint of Sundararajan et al. [C-007], which finds 1/3 without enzyme activity). The exception is a study of DNA droplets sedimented in a coated capillary (preprint of Wilken et al. [C-004]), which reports a plateau or delayed, slow growth depending on the quench; the paper does not fit its model to it. Berry et al. report 1/3 for droplets described as coalescing on a surface [C-001]. The supported statement is that confinement suffices to explain slow coarsening of settled, liquid, mobile droplets like those studied. Resolution: apply the model to at least one published slow data set.

## 4. Minor and cosmetic points

- A-03: phi_v drifts down during runs, by about 5 to 15% in Fig. S1A.
- A-04: the two PEG runs also use H-shaped particles, so the coating comparison is confounded; one of them has the steepest exponent of all runs.
- A-05: counting noise is small, but run-to-run spread is not; one run per condition.
- B-02: nu is 0.14 to 0.20; "up to two decades" holds only for the 30 um cells; no per-run table.
- B-04: the Fig. S3 window fit gives exponents up to about twice the log-log slope (mu 1.28 against 0.57 for run 0.053,127 near 200 min).
- B-05: the 127 um coacervate run has a number exponent of -0.75, not -0.6.
- C-02: Fig. 3C shows t = 900 min only, not all times.
- C-06: the gamma = 2.2 optimum is shallow and has no interval.
- C-07: Fig. 3A radii are 1.515 times those of Fig. 2A (1/0.66 um per pixel): the axis is in pixels.
- C-08: the printed scaling function lacks a cube and, even with it, is not the plotted black curve.
- C-09: the priority claim could not be assessed.
- D-04: the logarithm in the kernel is ln[r_cut/(2<R>)], but SI Eq. S11 writes beta without the factor 1/2 this requires. With it restored, the unit-slope test of Fig. 4 favours gamma about 1.5 rather than 2 (a weak preference next to the run-to-run scatter). Which expression was computed cannot be told from the paper.
- D-05: the logarithm is not negligible in the measured window: with gamma = 2 the local exponent is about 0.54 to 0.57 with Eq. S11 as printed and 0.40 to 0.56 corrected, not 0.60. The asymptote holds only at long times.
- D-03: Fig. 4 uses a fitted timescale per run, and the densest runs deviate.
- D-06: simulations do not state gamma in Fig. S6 and stop at 15% coverage.
- E-02: per-run diffusion exponents are 1.2 to 2.5 (median 1.6).
- E-03: the mismatch between gamma = 2 and wall drag, attributed to possible internal flow, attraction or shape, is not established. The measured D(R) of the concentrated runs (median 1.6) lies within the 1.35 to 1.75 of the plotted wall-drag curve; the dilute samples are steeper (2.0 to 2.7, over narrow ranges). Resolution: recompute Fig. 4 with the corrected term and gamma free.
- F-03: one study cited as in vitro is in living cells.
- F-04: theory for 3D droplets coalescing on a plane predates this work, as the paper partly says.
- Not a claim: the text's "below 100 nm for R ≳ 5 um" holds from about 6 um (z_c = 161 nm at 5 um).

## 6. References

Deep-dive files are in `04_references/`. [3] supports its use. [7], [8], [9] (preprint) and [15] (preprint) support only part of the grouping they are cited in; [12] supports slow growth but in free-flowing droplets. [46] (value of the density difference), [52], [53] (formula) and [62] could not be checked.

## 7. Methods

Droplet sizing is described and internally consistent apart from the Fig. 3A axis. Exponents are better taken as direct slopes than from the SI window fit. D(R) lacks localization-error and drift corrections. The kernel derivation is right apart from beta. There is no 3D control on the same droplets, no replicate runs, and no data or code statement.

## 8. What would settle the open questions

1. Moments (width, skewness) of data and both models (I-1).
2. Fig. 4 and tau0 with the corrected logarithm and gamma free, or N(t) predicted from measured D(R) (D-04, E-03).
3. The model applied to a published slow-coarsening data set with sedimented droplets (I-2), for example [9].
4. A density-matched or bulk measurement of the same droplets.
5. Data and code deposit; replicate runs.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: exponents about -0.6 and 0.2 | established |
| C-01: time- and mass-independent scaling function | established |
| C-03: nearly symmetric, unlike skewed 3D | established in part |
| D-01: dimensional mismatch changes the dynamics | established |
| D-02: theory reproduces the trends quantitatively | established |
| F-01: confinement explains the longstanding discrepancy | established in part |
| F-02: slow growth need not mean anomalous mechanisms | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | mobile, non-wetting droplets | 1 | Supported | none | High |
| A-02 | sedimentation times | 1 | Supported | none | High |
| A-03 | dense-phase volume conserved | 1 | Partially Supported | Minor | High |
| A-04 | no effect of surface treatment | 1 | Partially Supported | Minor | High |
| A-05 | statistical uncertainty negligible | 1 | Partially Supported | Minor | High |
| B-01 | exponents about -0.6 and 0.2 | 2 | Supported | none | High |
| B-02 | all runs share nu = 0.2 for two decades | 1 | Partially Supported | Minor | High |
| B-03 | spacing grows with lambda 0.3 and coverage falls | 1 | Supported | none | High |
| B-04 | window-fit exponents agree with theory | 1 | Partially Supported | Minor | High |
| B-05 | coacervates give the same exponents | 2 | Contradicted | Minor | High |
| C-01 | time- and mass-independent scaling function | 2 | Supported | none | Medium |
| C-02 | collapse across all times for all conditions | 1 | Partially Supported | Minor | High |
| C-03 | near-symmetric, unlike positively skewed 3D | 2 | Partially Supported | Major | High |
| C-04 | 3D strongly skewed, 2D-3D low skew | 2 | Contradicted | Major | High |
| C-05 | 2D-3D agrees better than 3D-3D | 2 | Supported | none | High |
| C-06 | best-fit gamma of 2.2 | 1 | Partially Supported | Minor | High |
| C-07 | radius axis of Fig. 3A | 1 | Contradicted | Minor | High |
| C-08 | printed scaling function | 1 | Contradicted | Minor | High |
| C-09 | first demonstration of collapse across volume fractions | 2 | Cannot Evaluate | Minor | Low |
| D-01 | dimensional mismatch changes the dynamics | 2 | Supported | none | High |
| D-02 | theory reproduces the trends quantitatively | 2 | Supported | none | High |
| D-03 | Fig. 4 collapse | 2 | Partially Supported | Minor | High |
| D-04 | closed-form solution and beta | 1 | Partially Supported | Minor | High |
| D-05 | log factor negligible | 1 | Partially Supported | Minor | High |
| D-06 | simulations reproduce Fig. 2 | 1 | Partially Supported | Minor | High |
| E-01 | D falls faster than Stokes-Einstein | 2 | Supported | none | High |
| E-02 | measured D agrees roughly with gamma = 2 | 2 | Partially Supported | Minor | High |
| E-03 | extra physics invoked for gamma mismatch | 2 | Unsupported | Minor | Medium |
| E-04 | wall drag captures D(R) | 2 | Supported | none | High |
| F-01 | confinement explains the longstanding discrepancy | 2 | Partially Supported | Major | Medium |
| F-02 | slow growth need not mean anomalous mechanisms | 2 | Supported | none | Medium |
| F-03 | literature on classical and slowed growth | 1 | Partially Supported | Minor | Medium |
| F-04 | geometric constraint not yet explained | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Berry | full_text | confirmed |
| C-002 | Hochmair et al. | full_text | confirmed |
| C-003 | Muñoz-Gil et al. | full_text | confirmed |
| C-004 | S. Wilken | full_text | corrected |
| C-005 | F. Chen | abstract | confirmed |
| C-006 | J. von Hofe et al. | full_text | confirmed |
| C-007 | T. Sundararajan et al. | full_text | confirmed |
| C-008 | Banerjee et al. | abstract | confirmed |
| C-009 | A. Steyer | abstract | confirmed |
| C-010 | M. Tateno | abstract | confirmed |
| C-011 | B.-j. Jeon et al. | abstract | unverified |
| C-012 | D. S. Sholl | metadata | unverified |
| C-013 | White et al. | full_text | unverified |
| C-014 | T. Savin | abstract | confirmed |
| C-015 | S. Agarwal | abstract | unverified |
| C-016 | P. Meakin | metadata | unverified |
| C-017 | A. J. Goldman et al. | metadata | unverified |

## Appendix C: Limits of this review

- Data were read from the vector paths of the PDF, not from the authors' files. Raw images and Supplementary Movies were not available.
- The calculations made for this review (slopes, moments, rate-equation integration, Monte Carlo) use approximations: <R>^3 for <R^3>, a polydispersity factor of 1.08 taken from the paper, a single power law for D(R) per run. The skewness of the experimental data depends on binning and on the detection threshold.
- [46], [52], [53] (equations), [60] and [62] were not verified; [9] and [15] were read as preprints; several others only as abstracts.
- Prior work was searched briefly, not systematically.
