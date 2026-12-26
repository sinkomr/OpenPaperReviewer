# Review of "Single-Shot Fidelity Reveals Hard and Soft Limits: A Universal Yardstick for Photon-Number-Resolving Detectors"

| | |
|---|---|
| Paper | arXiv:2609.02503v1 |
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

The paper multiplies a measured detector matrix by a Gaussian resolution matrix, calls the diagonal a single-shot fidelity, adds a tunable reject region, and compares a TES with two SNSPD designs. The construction, the point that a lost photon leaves no trace in the pulse, and the reject option as a way to trade yield for accuracy hold. The fidelity is the probability of reporting k when k photons arrive, not the probability that a herald of k is correct, which the abstract claims. The improvement plotted in Fig. 7 and called independently confirmed mixes rejection with a switch from measured matrices to an ideal eta^k; at low photon numbers the switch is the larger part. The first of these matters most.

**In plain language.** The paper proposes a score for detectors that count photons. The score answers "if k photons go in, how often does the detector say k?". A user needs the reverse question, "the detector said k, how often was it right?", and that also depends on the light source. A chart meant to show how much rejecting doubtful events helps also changes a second thing, so for small photon numbers it overstates the gain.

## 2. What the paper establishes

- Per-event classification error is set by peak overlap and does not shrink with more data, while correctly modelled population weights do (A-01, A-02).
- Under a loss-then-response model, a lost photon cannot be recovered from the pulse (B-01, D-01), and the loss-only diagonal is eta^k (C-01).
- Rejecting ambiguous events lowers assignment error at a cost in yield (D-02). This is an established idea applied clearly.
- At equal targets, 16 photons demand more of efficiency and resolution than 4 (E-03).
- The tomography values quoted from the multiplexed-SNSPD source match it (F-05), and the SNSPD one-photon rejection figures match theirs (F-09).

## 3. Main problems

### 3.1 Critical

#### I-1: The metric is not the heralding probability (B-03, B-04, D-05)

Eq. (7) sets F_k = Pss(k|k). A herald's correctness is P(k incident | report k) = Pss(k|k) p(k) / sum_j Pss(k|j) p(j). The paper states a source distribution (Eq. 14) and does not use it. For loss alone with a two-mode squeezed source p(j) = (1-x)x^j the posterior is [1-(1-eta)x]^(k+1): 0.918 at eta = 0.99, k = 16, x = 0.5, against F_k = 0.851. With any upward misassignment the posterior tends to zero as x tends to zero. Provaznik et al. [C-001], cited for equality, define the conditioned-state fidelity, which depends on squeezing; Humphreys et al. [C-004] apply Bayes' theorem for this purpose. The same substitution appears in calling C_n the quality an application receives (p. 13). Resolution: compute posteriors for a stated source, or restate F_k as a detection probability.

### 3.2 Major

#### I-2: Fig. 7 mixes the rejection gain with a change of baseline (F-10)

The open markers are eta^k times a conditional accuracy; the solid ones use measured matrices. For the SNSPD the open values follow from Table IV of [C-002]: 0.910, 0.823, 0.733. With the source's model on both sides the gain is 0.13 points at k = 1 and 2.1 at k = 2, against 3.9 and 7.5 plotted. For the TES the k = 1 gap is 4.7 points for 1.5 points of resolution error removed; at k = 16 the 7.9-point gap is close to the calculated gain, at 68.3 % yield loss. Both open sets are calculations, so neither independently confirms the effect by measurement. What stands is that model calculations for both detectors show rejection lowering assignment error at a cost in yield. Resolution: apply the same loss treatment to both curves, condition on acceptance, and report yields.

#### I-3: The composed matrix is not efficiency-only times resolution (B-02)

With eta = 0.99 and a 1.61 % resolution error, F1 would be about 0.974; the paper gets 0.942. The measured Pexp therefore carries about 3 points of other error at k = 1, about twice the resolution term, and Fig. 7 has F1 below F2. This undercuts the separation of the two error sources. Show Pexp against the binomial matrix.

#### I-4: The TES results cannot be checked (F-01)

No calibration data, fit parameters, acquisition conditions, matrices or uncertainties are given. The source gives eta = 99.0 ± 0.60 % [C-008, abstract]; that uncertainty alone moves the eta^16 ceiling from 0.773 to 0.938, wider than the 9-point resolution share derived from it.

#### I-5: Cross-detector conclusions do not match the figure (F-13, F-06, F-08)

Fig. 7 has the TES highest at every k from 2 to 16, so preference does not switch between the DV range (n = 0-4) and the CV range; the multiplexed SNSPD leads only at k = 1. Its failure at k = 16 follows from 32 pixels (0.75 % calculated), not from the efficiency ceiling (72.4 %), although even that ceiling lies below the TES value. For the rising-edge SNSPD nothing beyond k = 3 is shown, and the source misses 48.85 % of events at n = 3 in its optimised regions [C-002].

#### I-6: Gap and priority claims against earlier work (A-03, G-01)

Humphreys et al. (2015) already modelled TES output as loss-weighted Gaussian elements, estimated system efficiency, plotted a confidence for a TES and a time-multiplexed detector, and applied post-selection [C-004]. Morais et al. report TES confusion matrices with diagonal fidelities [C-005]; Jonsson and Bjork define a related figure of merit [C-006]. The paper cites Morais et al. as prior single-shot work, but no example of the loss-only convention it criticises.

## 4. Minor and cosmetic points

- C-02: The fitted centres and widths are not given or plotted.
- C-03: True for poor resolution in the plotted range; negligible at 0.2 eV.
- C-04: Fig. 3b shows resolution-only fidelity above 95 % up to k = 16 at 0.4 eV or better, so the 90 % cap holds only for poorer resolution.
- D-03: A finite largest tau follows from the broader n+1 peak, not from the narrower n-1 peak as written; the bound itself stands.
- D-04: As worded, a boundary event passes against the far neighbour and is kept.
- D-06: Eq. (13) omits the probability that the source delivers n photons (about 0.015 for n = 16 in the cited source [C-007]); no quoted result uses it.
- D-07: The in-figure legend calls the stars a knee, and the 0.6 eV curve is still rising at its end.
- E-01: At 99.8 % the contour allows about 0.38 eV; 0.4 eV needs about 99.85 %.
- E-02: 0.999^16 = 0.984, below 0.99; eta of at least 99.94 % is needed.
- F-02: No uncertainties are given to show the dip lies within scatter.
- F-03: The number matches the model estimate but has no uncertainty and rests on an eta known to ±0.6 %.
- F-04: The source gives 98 % in its title but 93.7 % at 1550 nm (97.5 % at 1555 nm).
- F-07: The source's underestimate concerns Gaussian fits, not counting events in regions.
- F-11: The fit parameters needed to reproduce the values are not given.
- F-12: Values match, but are built differently, at stated efficiencies that differ in meaning, with no uncertainties.
- G-02: The diagonal of a confusion matrix is general; the composition was carried out only for the TES.
- G-03: True for collisions; the cited device reads an analogue amplitude with noise that can be thresholded.
- Fig. 3 caption lists eta = 1.0 where the plot shows 0.999, and says "overlaying" for side-by-side panels.
- The arXiv listing abstract and the PDF abstract are worded differently.

## 6. References

[31] and [33] support the numbers taken from them, with the efficiency wavelength of [31] noted. [7] does not support the claimed numerical identity. [37] supports 99 % (abstract only) and gives an uncertainty the paper drops. [6], [13], [15], [19] support their use; [17] supports it in part. Two uncited works bear on priority. References not on the reading list were not checked.

## 7. Methods

The construction from Gaussian response to confusion matrix is clear and easy to reproduce given the fit parameters, and calculated values in Fig. 7 are labelled as calculated. Gaps: no data, fits or uncertainties; a measured matrix that is not efficiency-only; a forward probability used for heralding; unlike constructions compared across detectors.

## 8. What would settle the open questions

Item 1 resolves the Critical finding; item 2 the Fig. 7 comparison.

1. Compute P(k incident | report k) and the report rate for a stated source, at tau = 1 and tau*.
2. Redraw Fig. 7 with one loss treatment for solid and open markers, conditional on acceptance, with yields.
3. Publish TES histograms, fitted mu_n and sigma_n, Pexp, and compare Pexp with the binomial matrix.
4. Give uncertainties for every F_k, ceiling and accept-region value, including those from the efficiency and the fits.
5. Correct the eta threshold for n = 16, the neighbour that limits tau, and the accept rule.
6. Set the metric against the earlier TES tomography work.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Population estimates hide single-shot error | established |
| A-03: Conventional fidelity ignores resolution | established in part |
| B-02: Composition keeps the two error sources separate | established in part |
| B-03: F_k as heralding probability | contradicted |
| D-01: Loss leaves no trace | established |
| D-02: Resolution errors convertible to erasures | established |
| F-01: TES fidelities | not established |
| F-08: SNSPD limit is recoverable | established in part |
| F-10: Independent confirmation of the improvement | established in part |
| F-13: Preference switches between DV and CV | established in part |
| G-01: TES put on equal footing for the first time | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Population estimates hide single-shot error | 1 | Supported | none | Medium |
| A-02 | Single-shot error bounded by overlap | 1 | Supported | none | High |
| A-03 | Conventional fidelity ignores resolution | 2 | Partially Supported | Major | High |
| B-01 | Loss-then-response factorisation | 1 | Supported | none | Medium |
| B-02 | Composition keeps the two error sources separate | 2 | Partially Supported | Major | High |
| B-03 | F_k as heralding probability | 2 | Contradicted | Critical | High |
| B-04 | Equality with conditional-state fidelity | 2 | Contradicted | Major | High |
| C-01 | Loss-only fidelity eta^k | 1 | Supported | none | High |
| C-02 | Resolution element falls with k | 1 | Cannot Evaluate | Minor | High |
| C-03 | Resolution comparable with efficiency | 2 | Partially Supported | Minor | High |
| C-04 | Resolution always caps fidelity near 90 % | 2 | Contradicted | Minor | High |
| D-01 | Loss leaves no trace | 1 | Supported | none | High |
| D-02 | Resolution errors convertible to erasures | 1 | Supported | none | Medium |
| D-03 | Which neighbour bounds tau | 1 | Contradicted | Minor | High |
| D-04 | Stated rejection rule | 1 | Contradicted | Minor | High |
| D-05 | C_n as delivered output quality | 2 | Contradicted | Major | High |
| D-06 | Confident generation rate | 1 | Contradicted | Minor | High |
| D-07 | Curves end at an optimum | 1 | Unsupported | Minor | Medium |
| E-01 | Requirement at n = 4 | 2 | Partially Supported | Minor | Medium |
| E-02 | Requirement at n = 16 | 2 | Contradicted | Minor | High |
| E-03 | CV more demanding than DV | 1 | Supported | none | Medium |
| F-01 | TES fidelities | 2 | Cannot Evaluate | Major | High |
| F-02 | Dip at k = 15 is scatter | 1 | Unsupported | Minor | High |
| F-03 | Share of resolution at k = 16 | 2 | Partially Supported | Minor | Medium |
| F-04 | MSPD efficiency and pixel number | 1 | Partially Supported | Minor | High |
| F-05 | MSPD tomography values | 1 | Supported | none | High |
| F-06 | Ceiling explains MSPD failure | 2 | Contradicted | Major | High |
| F-07 | Criticism of the SNSPD POVM | 2 | Contradicted | Minor | High |
| F-08 | SNSPD limit is recoverable | 2 | Partially Supported | Major | High |
| F-09 | One-photon improvement in SNSPD | 1 | Supported | none | High |
| F-10 | Independent confirmation of the improvement | 2 | Partially Supported | Major | High |
| F-11 | TES accept-region numbers | 1 | Cannot Evaluate | Minor | High |
| F-12 | Ranking at k = 1 and k = 16 | 2 | Partially Supported | Minor | Medium |
| F-13 | Preference switches between DV and CV | 2 | Partially Supported | Major | High |
| G-01 | TES put on equal footing for the first time | 3 | Partially Supported | Major | High |
| G-02 | Applies to any graded output | 2 | Partially Supported | Minor | Medium |
| G-03 | No rejection for multiplexed detectors | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Provazník | full_text | confirmed |
| C-002 | T. Schapeler | full_text | confirmed |
| C-003 | C. Ding | full_text | confirmed |
| C-004 | P. C. Humphreys | full_text | confirmed |
| C-005 | L. A. Morais | full_text | confirmed |
| C-006 | M. Jönsson | full_text | confirmed |
| C-007 | K. Takase | full_text | confirmed |
| C-008 | T. Jodoi | abstract | confirmed |
| C-009 | Y. Wu | full_text | confirmed |
| C-010 | S. D. Barrett | full_text | confirmed |
| C-011 | S. Bartolucci | full_text | confirmed |

## Appendix C: Limits of this review

- The published full text of [37] was not opened (publisher returned 403); only its abstract was read. Whether it contains the TES calibration data used here is unknown.
- Other sources were read as arXiv versions, not the published versions.
- The TES calibration data and analysis code are not available, so TES values were not reproduced.
- The SNSPD source tabulates no three-photon misidentification for unnarrowed regions in the text read, so no like-for-like gain at k = 3 was computed.
- Values read from plots carry reading errors of about ±0.005 in fidelity.
- References outside the reading list were not checked.
- No human has checked this review.
