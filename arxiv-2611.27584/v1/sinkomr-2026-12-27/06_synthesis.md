# Review of "Bayesian Quantum Thermometry of Ultracold Gases with Non-Equilibrium Single-Atom Probes"

| | |
|---|---|
| Paper | arXiv:2611.27584v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Bayesian thermometry of an 87Rb gas near 1 uK using single 133Cs atoms whose spin populations change through collisions with the gas, and compares a uniform scan of settings with an optimised fixed setting and a greedy adaptive one. The thermometer works as a laboratory demonstration, the speed-up figures follow from the deposited data, and the explanation of why some settings carry little information is well supported. The main reservation concerns accuracy: the adaptive protocol, which carries the headline speed-up, reads 14 % high on average against time-of-flight, two of its eleven estimates sit at the upper limit of the prior (1500 nK), and the cause of the bias is not established. The error shown to reach the Cramér-Rao bound is the width of the model's own posterior, so it does not measure accuracy. The authors' deposited data were used for these checks [C-008].

**In plain language.** The authors use single atoms as tiny thermometers for a very cold gas and update their temperature estimate after each measurement. The idea works, and choosing the settings cleverly helps. It does reach a given stated precision with fewer measurements, but how accurate the cleverest version is remains open. Each measurement as done here also removes the gas being measured.

## 2. What the paper establishes

- Spin populations of the probes depend clearly on bath temperature (A-01), and a rate model with calculated cross sections follows the data (A-02).
- Bayesian updating on counted atoms was carried out with three protocols (C-01); posterior widths shrink as 1/k (C-06).
- Both optimised protocols reach a 1 % posterior width in fewer measurements on average than a uniform 0-1200 ms scan (C-02). The adaptive factor of 2.5 is reproduced from Fig. 7, 313/125 (C-03). Caveats: it is approximate (ratios of per-run means are 2.0-2.3), carries no uncertainty, and is small for hot baths, where Sec. III C says unoptimised numbers are comparable.
- Under the paper's definition of estimation error, all three protocols reach the model's Cramér-Rao bound to about 10 % (E-01). This is a consistency check of the model, not a test of accuracy.
- Intersecting population trajectories explain settings with little information and give a bimodal posterior, shown by a dedicated measurement (B-02, B-03).
- In laboratory time the fixed optimised setting is fastest (C-07).
- The reverse collision is strongly suppressed at 460 mG (A-05), and independent atoms in a Poisson model give linear Fisher scaling (E-05).
- Figure data are public, which allowed independent recomputation.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Accuracy of the adaptive protocol, and what that does to the practical claim (D-01, D-03, F-01)
Against time-of-flight the mean offsets are 14, 43 and 134 nK for the unoptimised, a priori and adaptive protocols. The paper states the adaptive bias, 136(12) nK, but calls the overall bias small; it is about 14 %, against posterior widths near 1 %. At 1345(8) and 1421(25) nK the adaptive estimates are 1499.9 and 1500.0 nK, the edge of the flat prior [C-008]; these are limits, not measurements, and the text does not flag them. The attribution of the bias to the slower repetition rate has no measurement behind it, so the statement that it does not reflect on the adaptive strategy is not shown. The abstract's "practical approach" holds as a demonstration. *Resolution:* interleaved a priori and adaptive runs, a prior extending above 1500 nK, and a slow-rate control.

#### I-2: The Bernstein-von Mises agreement is tight only for the optimised protocols (E-03)
Recomputed from Fig. 8(b), inverse posterior variance over model Fisher information is 0.97-1.03 for the optimised protocols but 0.77-1.40 for the unoptimised one, so "tightly" does not hold for all three. The x-axis for the unoptimised runs is a mesh average (Eq. 29), which may explain the spread; this was not checked. Both sides also come from the same likelihood, so agreement cannot show that estimates scatter about the true temperature as stated; a normal posterior also arises for a wrong model [C-007, abstract only]. *Resolution:* realised settings on the x-axis, and repeated runs at one temperature.

#### I-3: The likelihood is not tested (A-07)
The plots are rescaled for three-body loss; the text does not say how loss enters the Poisson mean used for inference. The paper says the model describes the statistics successfully but shows no test. The one deposited count histogram (30 shots, variance over mean 0.64) shows no over-dispersion but is too small to settle it [C-008]. Posterior widths, and so the 1 % threshold, depend on the model. *Resolution:* raw counts at several settings, a dispersion test and the loss term.

#### I-4: "Minimally destructive" is not shown (F-02)
Each shot ends by pushing the whole Rb bath out of the trap with resonant light (Sec. V A), and the model is calibrated with time-of-flight images. The weak back-action of one probe atom is a principle; this readout destroys the sample.

## 4. Minor and cosmetic points
- A-03: the deposited Fig. 2 errors are 1.7-8 times the Poisson standard error the caption implies (3.67 against 1.28 atoms at the first point).
- A-04: intermediate-state maxima are about 0.13-0.28, not 0.2-0.3.
- A-06: the density range varies by 2.9, the stated T^-3/2 law gives 5.2; the Fig. 9 cloud widths (52 and 77 um) should be reconciled with the stated in-trap sizes.
- B-01: the text says |+3> gives the largest computed gain, but Fig. 3(a) and its data show |-3> higher (0.0875 against 0.0812). The measured speed comparison is unaffected. The same data give K = 0.008 for |2> at tau = 0, where it should vanish.
- B-04: no comparison of prior shapes is shown.
- B-03 note: the text gives 670 nK for the lower posterior peak; the deposited posterior peaks at 644 nK.
- C-04: the adaptive mean of 106 includes the two prior-limited runs (123 without them; the ranking stands), and the a priori mean computes to 175(91), not 173(88).
- C-05: the cold-bath unoptimised cost is about 3 times the hot-bath unoptimised value; "five" fits only against the optimised mean (496/106 = 4.7).
- D-02: the adaptive offsets scatter more than the TOF errors allow with all points (chi-square 25 for 10 degrees of freedom), but not without the two prior limits (13.7 for 8).
- D-04: offsets scatter by 44 nK, so calibration would not remove the adaptive bias to the 1 % level.
- D-05: Bayesian and chi-square results differ by up to 96 nK.
- E-02: the unoptimised error settles about 8 % below the bound rather than approaching from above.
- E-04: the role of the probe number was not tested; Fig. 2 runs hold fewer than 30 atoms, not about 40.

## 6. References
Bouton et al. 2020, Rubio et al. 2021, Schmidt et al. 2019 and Glatthard et al. 2022 support their uses; Mehboudi et al. 2022 supports a general bound, in a different probe setting. All were read as arXiv versions. No notices were found on linked DOIs.

## 7. Methods
Sound: parameter-free rate model, measured initial populations, dedicated test of the bad setting, laboratory-time accounting, public figure data. Gaps: density calculation unstated; likelihood and loss untested; dataset selection differs between figures without a rule; boundary-limited posteriors not flagged; TOF systematic uncertainty not given; no code or per-shot data.

## 8. What would settle the open questions
1. Interleaved a priori and adaptive runs with TOF, prior beyond 1500 nK (I-1).
2. Repeated independent runs at fixed temperature, and realised settings in Fig. 8(b) (I-2).
3. Per-shot counts, dispersion test, loss term (I-3).
4. A readout that keeps the bath, or a claim limited to the principle (I-4).
5. A dataset table with inclusion rules and a speed-up with its uncertainty.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: Bayesian thermometry implemented with spin probes | established |
| A-01: collisions map temperature onto spin populations | established |
| B-02: trajectory intersections cause ambiguity | established |
| C-02: both optimised protocols accelerate convergence | established |
| C-03: adaptive needs 2.5 times fewer measurements | established |
| D-01: all protocols agree with TOF up to a small bias | established in part |
| E-01: error saturates the expected Cramér-Rao bound | established |
| E-03: posterior width follows Bernstein-von Mises for all three | established in part |
| F-01: a practical approach for ultracold gases | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Spin populations carry temperature | 1 | Supported | none | High |
| A-02 | Rate model reproduces the dynamics | 1 | Supported | none | Medium |
| A-03 | Error bars in Fig. 2 | 1 | Contradicted | Minor | Medium |
| A-04 | Intermediate-state populations | 1 | Partially Supported | Cosmetic | High |
| A-05 | Reverse process suppressed | 1 | Supported | none | High |
| A-06 | Bath density range | 1 | Partially Supported | Minor | Medium |
| A-07 | Likelihood describes the statistics | 2 | Unsupported | Major | Medium |
| B-01 | Which state gives most information | 1 | Contradicted | Minor | High |
| B-02 | Intersections explain poor settings | 2 | Supported | none | High |
| B-03 | Bimodal posterior at bad settings | 1 | Supported | none | High |
| B-04 | Prior choice hardly matters | 1 | Unsupported | Minor | High |
| C-01 | Bayesian spin thermometry implemented | 2 | Supported | none | High |
| C-02 | Both optimised protocols converge faster | 2 | Supported | none | Medium |
| C-03 | Factor 2.5 speed-up | 2 | Supported | none | Medium |
| C-04 | Mean threshold numbers | 2 | Partially Supported | Minor | High |
| C-05 | Unoptimised cost at cold baths | 1 | Partially Supported | Minor | Medium |
| C-06 | Inverse scaling with k | 1 | Supported | none | High |
| C-07 | Laboratory time favours a priori | 1 | Supported | none | High |
| D-01 | Agreement with TOF | 2 | Partially Supported | Major | High |
| D-02 | Parallel offset lines | 1 | Partially Supported | Minor | Medium |
| D-03 | Cause of the adaptive bias | 2 | Unsupported | Major | Medium |
| D-04 | Bias removable by calibration | 1 | Unsupported | Minor | Medium |
| D-05 | Bayesian and chi-square agree | 1 | Partially Supported | Minor | High |
| E-01 | Error saturates the ECRB | 2 | Supported | none | Medium |
| E-02 | Unoptimised approaches bound from above | 1 | Contradicted | Minor | High |
| E-03 | Bernstein-von Mises for all strategies | 2 | Partially Supported | Major | High |
| E-04 | Early onset from probe number | 1 | Partially Supported | Minor | Medium |
| E-05 | Probe at the standard quantum limit | 1 | Supported | none | High |
| F-01 | Practical approach | 2 | Partially Supported | Major | Medium |
| F-02 | Minimally destructive route | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Q. Bouton et al., doi:10.1103/PhysRevX.10.011018 | full_text | confirmed |
| C-002 | J. Rubio et al., doi:10.1103/PhysRevLett.127.190402 | full_text | confirmed |
| C-003 | F. Schmidt et al., doi:10.1103/PhysRevLett.122.013401 | full_text | confirmed |
| C-004 | M. Mehboudi et al., doi:10.1103/PhysRevLett.128.130502 | full_text | confirmed |
| C-005 | J. Glatthard et al., doi:10.1103/PRXQuantum.3.040330 | full_text | confirmed |
| C-006 | W. Ketterle et al., arXiv:cond-mat/9904034 | full_text | confirmed |
| C-007 | B. J. K. Kleijn et al., doi:10.1214/12-EJS675 | abstract | confirmed |
| C-008 | J. Feß et al., doi:10.5281/zenodo.24390998 | full_text | confirmed |

## Appendix C: Limits of this review
- Only figure-level data are deposited; per-shot counts, code, trap frequencies and most TOF images are not available, so the likelihood and the density could not be re-derived.
- The rate-model check used the rates deposited for one figure inset, whose atom number is not stated.
- References were read as arXiv versions; [C-007] as an abstract only (publisher and repository hosts refused by the network policy).
- Which nine adaptive datasets enter Fig. 7 is not stated in the deposit.
- Titles of most background references were not compared with their records.
- No person has checked this review.
