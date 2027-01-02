# Review of "Free-lunch probabilities under linear and minimum-work protocols in an optical trap"

| | |
|---|---|
| Paper | arXiv:2612.15839v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures how often the work on a trapped bead falls below ΔF, for linear and minimum-work stiffness ramps in compression and expansion. The central observations stand: compression free lunches reach about 60% and are the majority at small amplitude, expansion ones stay below about a third, and swapping the linear ramp for the optimal one changes the probability by only a few points. These recompute from the deposited data and agree with an independent simulation written for this review. Two statements are wider than the evidence. "Only weakly by the protocol shape" rests on two related shapes, while the paper's own quench limits imply that a step protocol of the same duration differs by more than 10 points. The stated agreement with simulation "except in expansion at large amplitude" leaves out compression runs of the amplitude scan that sit 2–4 points high.

**In plain language.** Now and then a single push on a tiny bead costs less energy than the textbook minimum average. The experiment counts how often, and the counts hold up. It compares only two ways of pushing, so it cannot say that the way of pushing hardly matters in general.

## 2. What the paper establishes

- The bounds and limits used as reference are correct (A-01 to A-07): the quench formulas, the Crooks bound and the sign argument for the work weights.
- The measured probabilities and their trends with duration and amplitude (C-02 to C-06, E-01, F-06), with all 136 runs and analysis code deposited (B-05).
- The protocol effect between the two ramps is small and changes sign with direction (D-02, D-04, D-05), and the optimal ramp measurably reduces the skewness (D-07).
- The deficit in expansion at large amplitude is consistent with a position-calibration error (C-10): one work-scale factor per run removes nearly all of it.
- Methods done well: exact-propagation simulation with common random numbers, bootstrap errors for skewness, a threshold-calibration term in the error bars.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Protocol-shape conclusion is wider than the comparison (D-03)

Only a linear ramp and the mean-work optimum (time-reversed for expansion) were compared. A jump of the stiffness at t = 0 followed by a hold for τP is also a protocol with the same ends and duration; its work is fixed by the initial position, so its probability is Eq. (6) or (7) at any τP. At r = 11.96 and τP = 2 τR the model gives 0.37 against 0.49 for the linear compression ramp (measured 0.48), and 0.10 against 0.24–0.29 in expansion (measured 0.16–0.18, lowered by the calibration deficit). Duration also moves P by about 10 points at r = 12. The data support: between the linear and mean-work ramps at these settings, shape changes P by a few points.

*Calculation (this review):* Eqs. (6)–(7) at r = 11.96 and a Langevin simulation of the ramps with exact Ornstein–Uhlenbeck steps.

#### I-2: Agreement with simulation is not limited to the exception stated (C-09)

In Fig. 4(b) the compression points recorded only for the amplitude scan lie above the simulation curves: by 3.4–3.8 points at r = 3.2 and 1.9–3.7 points at r = 5.4–10.9, with error bars of 0.7–1.2 points (recomputed from the deposit). Their mean work is 8–16% below the model, although the 7% figure quoted for compression (C-01) holds only for the Fig. 3 runs. The text of Sec. IV C mentions only the expansion deficit. Using the per-run stiffness ratios reduces the excess to 0.7–2.2 points; a single work-scale factor per run removes it. The excess does not grow with amplitude (the main-set points at r = 3.89 and 11.96 agree within 2.1 points), so its origin is open. Ref. [48] reports that the position calibration also matters in compression. The finding does not change which direction has the majority at small amplitude or the trend with r.

## 4. Minor and cosmetic points

- D-01: in expansion the "minimum-work" protocol is the time reversal of the compression optimum. The true expansion optimum changes P by at most 0.002 in this review's simulation, so this is wording only.
- B-01: T = 293 K is stated; the deposit records 23.4–23.6 °C and the analysis uses about 296.5 K. A Faxén drag correction is applied and not mentioned. No probability changes.
- B-03: the ratios used (e.g. 11.96) exceed the per-run calibrations (11.24); their origin is not given in the paper.
- D-08: the sign reversal is attributed to skewness; higher cumulants are not separated.
- F-04: the suggestion that large changes need shaping near ΔF is not established by a cross-system comparison.
- F-01: agreement with Liao et al. could not be checked beyond their abstract.
- F-05 (cosmetic): Crooks does not require the observed asymmetry, only that both directions are not majorities.
- E-03: the r ≈ 3.2 outlier has no stated cause.

## 6. References

Refs. [21], [27], [36], [40], [48], [49], [50] and [57] support their use (read as preprints or arXiv versions). [41] supports the compression protocol; the expansion protocol used is not its optimum. [37] was read only as an abstract.

## 7. Methods

Calibration is the main gap: one amplification factor is applied over a stiffness range where radiation pressure changes it, and the error bars do not cover this. The stiffness ratios need a stated source. The simulations, statistics and data release are sound. The 20 ms wait leaves at most a small model-estimated variance deficit.

## 8. What would settle the open questions

1. Calibrate the position signal against laser power and reprocess all runs, and find why the scan-only compression runs differ (I-2, C-10).
2. State how r was obtained; report results for the per-run ratios (B-03).
3. Measure or simulate a markedly different shape, such as quench-and-hold, or narrow the protocol statement (I-1).
4. Label the expansion protocol as time-reversed (D-01).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: Crooks forbids a majority in both directions | established |
| C-03: majority in compression at r ≈ 2 | established |
| C-06: expansion always a minority | established |
| C-09: agreement with simulation except expansion at large amplitude | established in part |
| C-10: expansion deficit from calibration error | established |
| D-02: protocol choice changes P by a few points | established |
| D-03: probability depends only weakly on protocol shape | established in part |
| D-04: optimal gives fewer free lunches in compression | established |
| E-01: free lunches rarer at larger amplitude | established |
| F-06: up to about 60% and 30% | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Jarzynski requires free lunches | 1 | Supported |  | High |
| A-02 | Quench-limit formulas | 1 | Supported |  | High |
| A-03 | Gaussian quasi-static limit | 1 | Supported |  | High |
| A-04 | Crooks bound | 1 | Supported |  | High |
| A-05 | Signs of the work weights | 1 | Supported |  | High |
| A-06 | Median below mean | 1 | Supported |  | High |
| A-07 | Optimal protocol formula | 1 | Supported |  | High |
| B-01 | Bath temperature | 1 | Contradicted | Minor | High |
| B-02 | Thermalization | 1 | Supported |  | Medium |
| B-03 | Parameter-free simulation | 1 | Partially Supported | Minor | High |
| B-04 | Error budget | 1 | Supported |  | High |
| B-05 | Data and code availability | 1 | Supported |  | High |
| C-01 | Mean work and Jarzynski in compression | 1 | Supported |  | High |
| C-02 | Shortest-duration values | 1 | Supported |  | High |
| C-03 | Majority at small amplitude | 2 | Supported |  | High |
| C-04 | Duration trend depends on amplitude | 1 | Supported |  | High |
| C-05 | Beyond the measured range | 2 | Supported |  | High |
| C-06 | Expansion minority and Crooks sum | 2 | Supported |  | High |
| C-07 | Text on agreement, main sets | 1 | Supported |  | High |
| C-08 | Jarzynski in expansion | 1 | Supported |  | High |
| C-09 | Overall agreement with simulation | 2 | Partially Supported | Major | High |
| C-10 | Calibration as cause | 2 | Supported |  | Medium |
| D-01 | Minimum-work protocol in both directions | 1 | Partially Supported | Minor | High |
| D-02 | Protocol effect size | 2 | Supported |  | High |
| D-03 | Weak dependence on protocol shape | 2 | Partially Supported | Major | High |
| D-04 | Sign of the protocol effect in compression | 2 | Supported |  | Medium |
| D-05 | Expansion differences | 1 | Supported |  | High |
| D-06 | Gaussian expectation | 1 | Supported |  | High |
| D-07 | Measured skewness reduction | 2 | Supported |  | High |
| D-08 | Attribution to skewness | 2 | Partially Supported | Minor | Medium |
| E-01 | Amplitude dependence | 1 | Supported |  | High |
| E-02 | Scan expansion deficit | 1 | Supported |  | High |
| E-03 | Outlier run | 1 | Supported |  | High |
| F-01 | Liao et al. quantitative comparison | 1 | Cannot Evaluate | Minor | Low |
| F-02 | Lahiri et al. prior result | 1 | Supported |  | High |
| F-03 | Protocols for probabilistic extraction | 1 | Supported |  | High |
| F-04 | Shaping near ΔF suggestion | 2 | Unsupported | Minor | Medium |
| F-05 | Crooks asymmetry wording | 1 | Partially Supported | Cosmetic | High |
| F-06 | Range of measured probabilities | 2 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y.-H. Liao et al. / doi:10.1103/PhysRevE.111.L022103 | abstract | confirmed |
| C-002 | T. T. Martins et al. / doi:10.1140/epjp/s13360-025-07181-4 | full_text | confirmed |
| C-003 | T. Schmiedl and U. Seifert / doi:10.1103/PhysRevLett.98.108301 | full_text | confirmed |
| C-004 | S. Lahiri et al. / arXiv:1709.04733 | full_text | confirmed |
| C-005 | N. Barros et al. / doi:10.1103/PhysRevLett.133.057101 | full_text | confirmed |
| C-006 | O. Maillet et al. / doi:10.1103/PhysRevLett.122.150604 | full_text | confirmed |
| C-007 | P. Chvosta et al. / doi:10.1088/1751-8121/ab95c2 | full_text | confirmed |
| C-008 | T. Speck / doi:10.1088/1751-8113/44/30/305001 | full_text | confirmed |
| C-009 | A. Hertz et al. / https://zenodo.org/records/24961934 | full_text | confirmed |
| C-010 | C. Jarzynski / doi:10.1103/PhysRevE.73.046105 | full_text | confirmed |
| C-011 | T. T. Martins et al. / doi:10.1103/2tp5-1qx4 | full_text | confirmed |

## Appendix C: Limits of this review

- Ref. [37] read as abstract only; several sources, including Ref. [48], read only as arXiv versions.
- The position time series are not deposited, so the calibration, equipartition and initial variance could not be checked directly.
- The deposited notebooks were read and their results recomputed with independent code, not re-executed.
- The work-scale test fits one factor per run to the model mean; it shows consistency, not cause.
- The alternative-shape argument (I-1) is a calculation; no such protocol was measured.
