# Review of "Nanoscale two-component structural relaxation in the fragile metallic glass Pd42.5Ni7.5Cu30P20 revealed by five-dimensional scanning transmission electron microscopy"

| | |
|---|---|
| Paper | arXiv:2611.35661v1 |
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

The paper maps local relaxation in one Pd-Ni-Cu-P glass with 5D-STEM and reports that at 558 K, 61% of probe positions need two stretched exponentials rather than one, that this fraction falls to 2% at 578 K, and that the fitted weights correlate weakly with local speckle contrast. The counts and correlations are reported clearly, with useful controls. They do not yet show two distinct processes coexisting in a nanometer volume: each curve averages a 50-60 nm column over up to 1100 s, and time variation, projection, drift and beam effects are not separated from coexistence. The one- and two-component fits also differ in baseline freedom, which affects an unmeasured part of the count.

**In plain language.** The authors watched how fast atoms rearrange at thousands of spots in a heated metallic glass. At many spots the signal fades in a way that one simple curve does not fit. That is a real feature of the data as analyzed, but it has several possible explanations, and two separate processes living side by side is only one of them.

## 2. What the paper establishes

- Under the stated fitting procedure, the fraction of positions preferring two components is 0.61 at 558 K (B-01) and falls monotonically to 0.02 at 578 K (D-01).
- That preference is robust to dropping early points, halving the record at 558 K and using an F-test (B-04), and is far above the false-positive rate for stationary one-component curves with noise (B-02, in narrowed form).
- The probe size is right for the optics stated (A-05) and the carbon coating contributes little at the analyzed spatial frequency (A-06).
- Observed times are far slower than the cited beta relaxation (D-06).
- A weak negative correlation between fitted fast fraction and speckle contrast is reported with surrogate and multiple-testing control (E-01), with its significance limits for the fast time stated (E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: A preference for two fitted curves is read as two local processes (C-01, C-03)

Each curve integrates a column 50-60 nm long and up to 1100 s. The synthetic null has no rate that changes in time, although the paper finds that the structure changes within the record (correlation time 346 s at 558 K, SM III). The paper states that the two states may alternate in time or be stacked along the beam, but the abstract and conclusion do not carry this. The 533 K thickness test, which the paper calls supporting evidence only, cannot exclude stacking of regions much thinner than 15 nm. The fluence, about 6e5 e/A^2 per position over 600 frames (our estimate), is not discussed; beam-driven decay is known in metallic glasses (C-003, abstract only; room temperature, 300 kV), where the dose rate changed decay times but not the stretching exponent.

The fits also differ in baseline freedom: the one-component fit has |B| <= 0.1, while the two-component slow term may reach 1e7 s and act as a constant. Fig. 3(e) indicates that this can concern only a minority (roughly 16% of plotted slow times exceed 3000 s, our reading), but its effect on the 61% was not tested. Fig. S3 also shows many fits stopped at the exponent bounds.

What survives: at 558 K most columns have time-averaged decays that one KWW with a near-zero baseline describes significantly worse than two. What would resolve it: fits in short time segments on a drift-corrected series, at two dose rates, with a free constant in both models.

#### I-2: The loss of two components on heating is not separated from loss of detectability (D-02)

At 578 K the one-component time is 4.1 s, about two frames, and extrapolating the fast time gives about 5 s. Two stretched exponentials are hard to identify from so few decaying points. The argument is weaker at 563-568 K, where the fast time is still about 12-27 frames, but detection power was not tested at any of these temperatures. Truncating the record answers the frame-count objection (D-03) but not this one. Sec. IV of the paper says a one-component position may still hold a second component; the conclusion that the relaxation changes to one-component does not carry that. An injection test (558 K parameters compressed in time to each temperature, sampled at 1.9 s with measured noise) would decide.

#### I-3: The structure link rests on estimates from the same frames (E-02, E-03, E-05)

The association is small (|rho| <= 0.21), concerns fitted weights rather than whether a position has two components, and uses f and speckle contrast V from the same data. V sets the amplitude of the correlation signal, so a fit bias that depends on V is not excluded. The paper reads the loss of correlation between time halves as f following the structure in time; its bound assumes independent errors in f and V. Synthetic data with fixed f and V-dependent noise, and interleaved-frame estimates, would test it.

## 4. Minor and cosmetic points

- A-02: ref. [9] measured stress relaxation, not XPCS (C-001, read as arXiv version). A-01 carries the same attribution.
- B-03: the two-component mean residual in Fig. 2(b) is not flat; it reaches about -0.009 and +0.004.
- B-02, B-05: the null covers noise of the simulated kind; "about 30%" on the fast time covers one systematic. SM II gives 0.62 for all points against 0.61 in the main analysis.
- B-04: the F-test is called nested in the main text and the models not nested in SM II.
- B-01: the count holds under the stated procedure; "conservative" refers to the autocorrelation correction, not to the baseline choice.
- C-02: drift is not mentioned; fluctuation maps argue against large drift, but the sub-nanometer lateral scale needs a drift measurement.
- C-04: the maps are non-random, but split-half f maps are uncorrelated (0.01-0.03) and overlapping probes correlate neighbors, so the f pattern is not shown to be reproducible.
- D-03: record length is excluded; temperature order and hold times are not stated.
- C-05: independence of weight and speed is not tested.
- C-06, C-09: fits at bounds are not reported; many retained slow times exceed the window.
- D-04, D-05: no uncertainty on mean f; activation energies carry fit scatter only.
- D-07: the split-alpha analogy could not be checked.
- E-06: the lower-bound argument assumes independent errors.
- F-02: averaged measurements can show two steps; they cannot locate them.
- No data or code statement.

## 6. References

[17], [18] and [29] support their use. [9] does not support the XPCS attribution. [12] could not be read. [24] was reached only as an abstract, so its 50% error statement is unchecked. [16] was reached only as an abstract, which does not say how the data were fitted; a 2022 publisher correction is recorded against it and was not read.

## 7. Methods

Sound: two-time correlation analysis, serial-correlation correction in the BIC, a synthetic null, a truncation test, surrogate tests with multiplicity control, and open statement of several limitations. Gaps: unequal baseline freedom, no drift or dose information, no equilibration statement, no detection-power test, overlap and projection, shared-frame estimates, no data or code.

## 8. What would settle the open questions

1. Fits in short time segments on a drift-aligned series (smallest set for I-1, with items 2 and 3).
2. Dose-rate repeat.
3. Refit both models with a free constant.
4. Injection-recovery at each temperature, including time-varying single-process data.
5. Interleaved-frame f and V; synthetic fit-bias test against V.
6. A second specimen or field.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: 61% require two components at 558 K | established (as a count under the stated fitting procedure) |
| C-01: two distinct processes within nanometer volumes | established in part |
| D-01: fraction decreases with temperature | established |
| D-02: relaxation changes from two- to one-component | established in part |
| E-02: order goes with larger slow contribution | established in part |
| E-03: two-component relaxation linked to structure | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Prior multi-component evidence by XPCS | 1 | Partially Supported | Minor | Medium |
| A-02 | XPCS two-step decay on cooling | 1 | Contradicted | Minor | High |
| A-03 | Prior local studies used one component | 1 | Supported | none | Medium |
| A-04 | Fragility and Tg of the alloy | 1 | Supported | none | Medium |
| A-05 | Probe size and depth of focus | 1 | Supported | none | High |
| A-06 | Carbon layer does not affect analysis | 1 | Supported | none | Medium |
| B-01 | 61% of positions require two components | 2 | Supported | none | Medium |
| B-02 | False-positive rate excludes noise | 2 | Partially Supported | Minor | Medium |
| B-03 | Two-component residual is flat | 1 | Contradicted | Minor | High |
| B-04 | F-test agrees | 1 | Supported | none | High |
| B-05 | Early points do not matter; tau_fast to 30% | 1 | Partially Supported | Minor | Medium |
| C-01 | Two distinct processes within nanometer volumes | 3 | Partially Supported | Major | Medium |
| C-02 | Lateral locality below 1 nm | 2 | Partially Supported | Minor | Medium |
| C-03 | Not a result of stacking along the beam | 2 | Unsupported | Major | Medium |
| C-04 | Spatial heterogeneity of two-component relaxation | 2 | Partially Supported | Minor | Medium |
| C-05 | Fast and slow weights vary independently | 1 | Unsupported | Minor | Medium |
| C-06 | Stretching exponents vary widely | 1 | Partially Supported | Minor | High |
| C-07 | One-component decays strongly stretched | 1 | Supported | none | Medium |
| C-08 | Fast component well resolved | 1 | Supported | none | Medium |
| C-09 | Unresolved slow component handled by exclusion | 1 | Partially Supported | Minor | High |
| D-01 | Fraction decreases monotonically | 2 | Supported | none | High |
| D-02 | Relaxation changes from two- to one-component | 2 | Partially Supported | Major | Medium |
| D-03 | Decrease caused by temperature, not acquisition time | 2 | Partially Supported | Minor | Medium |
| D-04 | Fast component dominates where two remain | 1 | Partially Supported | Minor | Medium |
| D-05 | Activation energies | 1 | Partially Supported | Minor | High |
| D-06 | Neither component is beta relaxation | 2 | Supported | none | Medium |
| D-07 | Relation to a split alpha relaxation | 2 | Cannot Evaluate | Minor | Low |
| E-01 | f correlates negatively with fluctuation | 2 | Supported | none | Medium |
| E-02 | Higher order goes with larger slow contribution | 2 | Partially Supported | Major | Medium |
| E-03 | Two-component relaxation linked to local structure | 2 | Partially Supported | Major | Medium |
| E-04 | Longer fast time where more ordered | 1 | Supported | none | Medium |
| E-05 | f follows the structure of the same time interval | 2 | Unsupported | Major | Medium |
| E-06 | Observed correlations are lower bounds | 2 | Partially Supported | Minor | Medium |
| F-01 | Stretched decay may hide two components | 1 | Supported | none | Medium |
| F-02 | Averaged measurements cannot see this | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Luo et al. (doi:10.1103/PhysRevLett.118.225901) | full_text | confirmed |
| C-002 | P. Zhang et al. (doi:10.1038/s41467-018-03604-2) | full_text | confirmed |
| C-003 | Vaerst et al. (doi:10.1093/micmic/ozad110) | abstract | confirmed |
| C-004 | Z. Evenson et al. (doi:10.1103/PhysRevLett.115.175701) | abstract | confirmed |
| C-005 | K. Nakazawa et al. (doi:10.1038/s41427-024-00577-1) | full_text | confirmed |
| C-006 | J. Qiao et al. (doi:10.1021/jp4121782) | abstract | confirmed |
| C-007 | H. Okumura et al. (doi:10.1016/s0022-3093(05)80020-1) | metadata | unverified |
| C-008 | K. Nakazawa et al. (doi:10.1093/jmicro/dfaf048) | abstract | confirmed |
| C-010 | K. Spangenberg et al. (doi:10.1002/adfm.202103742) | abstract | unverified |

## Appendix C: Limits of this review

No raw data or code were available, so none of the proposed tests was run. Read only as arXiv versions: [9], [17], [18]. Abstract only: [11], [16], [24], [29], Vaerst et al. 2023. Not read: [12] (after OpenAlex search) and the remaining background references. Values from figures were read from renderings, by eye except the Fig. 3(e) fractions, which were roughly digitized. The fluence, overlap, slow-time and extrapolation numbers are this review's estimates.
