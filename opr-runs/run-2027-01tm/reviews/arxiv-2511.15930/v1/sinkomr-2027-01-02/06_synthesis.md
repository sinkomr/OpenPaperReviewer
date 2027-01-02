# Review of "Nonlocal Transport in Cr-doped (Bi,Sb)2Te3: Absence of Nonchiral Edge States"

| | |
|---|---|
| Paper | arXiv:2511.15930v1 |
| Notices on the paper | none found (arXiv listing, 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures Hall, longitudinal and nonlocal resistances of one 6 quintuple-layer Cr-doped (Bi,Sb)2Te3 Hall bar at 2 K in nine configurations and two magnetisations, and compares them with a bulk Ohm's-law model, a chiral plus non-chiral edge model, and their combination. The central result survives: an edge-only model fails badly, a two-parameter bulk model reproduces the main pattern, and adding a non-chiral channel does not help. The wording needs narrowing. The bulk model misses the data by about 15 times the paper's own stated uncertainty, the 15 "independent" values carry only 8 independent linear quantities, and the null result limits a non-chiral coupling k, by the reviewer's estimate, to about 0.02 at most within these models rather than showing absence. No finding is Critical. Several analytic expressions and Fig. 3 contain errors that do not change the fits.

**In plain language.** The authors ask whether unwanted conducting channels along the sides of a special material spoil a very precise electrical standard. Their data show no sign of such channels, and a simpler picture of current spreading through the whole film explains most of what they see. It does not explain it as precisely as their instruments measure, so a weak side channel cannot be ruled out completely.

## 2. What the paper establishes

- A configuration-based nonlocal data set with both magnetisations and field sweeps (B-01), and the correct symmetry group and reciprocity relation for the ideal device (C-01, C-02).
- The chiral plus non-chiral edge model alone cannot describe the data, by a factor of about ten in error (E-05); the reviewer reproduced this.
- Adding a non-chiral channel to the bulk model gives no significant improvement (E-03, E-12, E-13), also under the geometry variations the reviewer tried.
- Non-chiral edge states would degrade Hall quantization strongly without phase breaking, and less with it (D-05, D-06).
- The device is far from quantization at 2 K, consistent with the literature on activation scales (F-03, F-07).
- Using measurement configuration as the variable constrains transport models (F-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The bulk model misses the data far beyond the stated uncertainty (E-01, F-02)

Table I's weighted error is 64.8 ohm. With the paper's dR = 0.003R + 1.7 ohm and its weights, the weighted-RMS uncertainty is 4.2 ohm, so reduced chi-square is about 280 (calculation, from Table I, Eq. 12 and the Fig. 2 values). The reviewer's own finite-element model reproduces the size of the error (61 ohm at the Table I parameters, 56 ohm refitted) with residuals up to about 28 dR; one configuration reads 0.0031 RK against 0.0050 modelled. A weighted least-squares projection shows that the data's own exact identities can be satisfied with corrections of about 7 ohm, so the misfit is mainly the model. In the reviewer's model, reasonable changes of the assumed geometry move the error between 39 and 75 ohm. "Well-described" holds at the level of a few percent of RK, not at the level of the measurement, and "all of the microscopic physics" is not shown to be captured. Resolution: linear-scale residuals, reduced chi-square, and a fit with the lithographic geometry.

![Residuals of the two-parameter model](figures/ohm_residuals.png)

*What to look at: points outside the grey band of the stated uncertainty. Reviewer's redrawing from the data of Fig. 2 of Ortiz Jimenez et al., arXiv:2511.15930v1, with the reviewer's own model; geometry estimated from Fig. 4.*

#### I-2: The 15 measurements are not 15 independent data (C-05)

Linearity, reciprocity and the device symmetry relate the values exactly, for example R(45;85)- = R(81;21)- - R(85;24)- + R(15;24). The 15 span 8 linearly independent quantities (calculation, methods Topic 2), of the 16 that the symmetry allows (the paper says 17; C-04). The other seven are consistency checks, which the paper does not use and which are violated by up to about six times their combined dR (B-08). The model comparison still has more data than parameters, and F = 0.11 stays far from significance, so the conclusion does not reverse.

#### I-3: "Absence" is stronger than a null result supports (F-01)

The evidence is that an extra parameter is not needed, in one device, at one gate voltage and temperature, with a model that misses the data (I-1). The fitted k = 0.0016 +- 0.0017 has an understated error (E-04): the reviewer estimates about 0.008 from the misfit and a spread of -0.017 to +0.010 from geometry. The defensible statement is no detectable non-chiral conduction, with k of order 0.02 or less within this model class (estimate; it depends on a geometry read from Fig. 4). The abstract's "not strong evidence" is appropriately worded (E-13). An observation that would falsify the absence reading: a refit with the true geometry that needs a positive k well above its uncertainty.

## 4. Minor and cosmetic points

- A-02: "generically expected" is too broad; ref [19] reports gapped side surfaces in thick trilayers.
- A-03: "quantum Hall devices" should be "quantum anomalous Hall devices".
- A-06: refs [16, 17] attribute dissipation mainly, not "solely", to the bulk.
- B-02: "Sb62", "Sb54" should evidently be Sb0.62, Sb0.54; "AlO2" is presumably aluminium oxide.
- B-03, B-04, B-05: the DC versus lock-in statements are not backed by data.
- B-06: Eq. 1 is inverted.
- B-08: dR agrees with the three self-equivalent pairs but not with all identities or with sweep-to-sweep differences.
- C-03: the worked example is wrong; C2 maps (2,8;1,3) to (6,4;5,7).
- C-04: 16 independent measurements, not 17.
- D-01: sign of Eq. 6/7.
- D-02: Eq. 8 first branch needs r^(k-i).
- D-03: Eq. 9 is V_H/V_app, correct to order r^(N/4).
- D-04: Fig. 3 matches the two-terminal, not the Hall, deviation and understates the latter by about 100 at N = 8, k = 0.1.
- D-08: the "lower bound" argument for the combined model is not shown.
- E-02: Table I parameter uncertainties are several times too small.
- E-06: the 613.4 ohm edge-model error was not reproduced (756 ohm with the stated settings; no variant tried below about 650 ohm).
- E-08: R(-M) = RK/(1+k)^2.
- E-09: -0.071, not -0.077.
- E-10: equal offsets do not by themselves bound a channel coexisting with bulk conduction; that limit comes from the combined fit (Table I).
- E-11: the threshold is 4.75, not 4.54; Eq. 13 also has nA - nB for nB - nA.
- F-04: the Curie temperature sources give about 15 K for Cr doping.
- Section IV.1 cites "Fig. 3b and c" where Fig. 6 is evidently meant (no claim attached).

## 6. References

Thirteen cited works were read as arXiv versions. [11], [13], [14], [15], [17], [18], [19], [24] and [26] support their use. [16] supports "mainly bulk" rather than "solely" (A-06). [22] and [23] support the Curie temperature only approximately (F-04). [7] reports activation below 1 K. Bibliographic records of the DOI-bearing references match; [12] carries an erratum that affects no claim here. The other references were not read.

## 7. Methods

Sound: DC measurement with current reversal and direct current reading, both field sweeps, use of symmetry to organise the data, three competing models, and a nested-model test. Gaps: no linearity check, no data table or code, residuals not compared with uncertainties, covariance without weights, wrong F degrees of freedom, redundancy among data not recognised, and no positive control for a null result.

## 8. What would settle the open questions

Smallest set for the Major points (first three):

1. Publish the 15 (or 18) values with uncertainties, the geometry and the fitting code.
2. Refit with the lithographic geometry; report reduced chi-square, linear residuals and an upper limit on k that includes geometry uncertainty.
3. State the rank of the data and test all linear identities; add configurations that cover the other 8 dimensions.
4. Check linearity at two or three currents.
5. Apply the same analysis to a thicker device or a temperature series where a non-chiral channel is expected.
6. Correct Eqs. 1, 6-9, Fig. 3, the symmetry example and the count.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-05: 15 independent transport measurements | established in part |
| E-01: well described by a continuum Ohm's law model | established in part |
| E-13: no strong evidence for non-chiral edge states | established |
| F-01: absence of non-chiral edge states | established in part |
| F-07: unlikely to reach metrological quantization at 2 K | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Platform maturity | 1 | Supported | none | Medium |
| A-02 | Non-chiral states generically expected | 2 | Partially Supported | Minor | Medium |
| A-03 | Earlier transport evidence in thick devices | 1 | Supported | none | High |
| A-04 | 4 QL non-chiral transport | 2 | Supported | none | High |
| A-05 | Thick films, no non-chiral states | 1 | Supported | none | High |
| A-06 | Deviations attributed to bulk | 2 | Partially Supported | Minor | High |
| B-01 | Measurements performed | 1 | Supported | none | High |
| B-02 | Device composition | 1 | Partially Supported | Cosmetic | High |
| B-03 | DC versus lock-in accuracy | 1 | Unsupported | Minor | Medium |
| B-04 | Lock-in data violate symmetry | 1 | Cannot Evaluate | Minor | Low |
| B-05 | Origin of the lock-in discrepancy | 2 | Unsupported | Minor | Medium |
| B-06 | Definition of resistance | 1 | Contradicted | Cosmetic | High |
| B-07 | Uncertainty relation | 1 | Supported | none | Medium |
| B-08 | dR taken as total uncertainty | 2 | Partially Supported | Minor | High |
| C-01 | Device symmetry group | 1 | Supported | none | High |
| C-02 | Reciprocity relation | 1 | Supported | none | High |
| C-03 | Worked example of equivalence | 1 | Contradicted | Minor | High |
| C-04 | Seventeen independent measurements | 2 | Contradicted | Minor | High |
| C-05 | Fifteen independent measurements | 1 | Partially Supported | Major | High |
| D-01 | Matrix form of the LB equations | 1 | Contradicted | Cosmetic | High |
| D-02 | General potential solution | 2 | Contradicted | Minor | High |
| D-03 | Central Hall resistance formula | 2 | Partially Supported | Minor | High |
| D-04 | Figure 3 values | 2 | Contradicted | Minor | High |
| D-05 | Reduction is significant | 1 | Supported | none | High |
| D-06 | Scattering mitigates | 2 | Supported | none | High |
| D-07 | Large Hall angle limit | 2 | Supported | none | High |
| D-08 | Combined model as a bound | 2 | Unsupported | Minor | Medium |
| D-09 | Lead-spacing correction | 1 | Supported | none | Medium |
| E-01 | Ohm model describes the data | 2 | Partially Supported | Major | High |
| E-02 | Fitted conductivities | 1 | Partially Supported | Minor | Medium |
| E-03 | Near-equal model errors | 1 | Supported | none | High |
| E-04 | Non-chiral coupling value | 2 | Partially Supported | Minor | Medium |
| E-05 | Chiral model fits worst | 1 | Supported | none | High |
| E-06 | Chiral+non-chiral fit numbers | 1 | Partially Supported | Minor | Medium |
| E-07 | +M signature | 1 | Supported | none | High |
| E-08 | -M signature | 2 | Contradicted | Minor | High |
| E-09 | Measured offsets | 1 | Contradicted | Minor | High |
| E-10 | Offset argument | 2 | Partially Supported | Minor | High |
| E-11 | F-test threshold | 1 | Contradicted | Minor | High |
| E-12 | F value | 1 | Supported | none | Medium |
| E-13 | No strong evidence for non-chiral states | 2 | Supported | none | Medium |
| F-01 | Absence of non-chiral edge states | 2 | Partially Supported | Major | High |
| F-02 | Two parameters capture all physics | 2 | Partially Supported | Major | High |
| F-03 | Activation energy near 1 K | 1 | Supported | none | Medium |
| F-04 | Curie temperature | 1 | Partially Supported | Cosmetic | High |
| F-05 | Gap inhomogeneity | 2 | Supported | none | High |
| F-06 | Earlier nonlocal results at higher T | 2 | Supported | none | High |
| F-07 | Metrology outlook | 2 | Supported | none | Medium |
| F-08 | Configuration as a parameter | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [11] J. Wang et al. (2013) | full_text (arXiv) | confirmed |
| C-002 | [15] C.-Z. Chang et al. (2015) | full_text (arXiv) | confirmed |
| C-003 | [13] X. Kou et al. (2014) | full_text (arXiv) | confirmed |
| C-004 | [14] S.-W. Wang et al. (2020) | full_text (arXiv) | confirmed |
| C-005 | [19] Y.-F. Zhao et al. (2024) | full_text (arXiv) | confirmed |
| C-006 | [26] K. M. Fijalkowski et al. (2021) | full_text (arXiv) | confirmed |
| C-007 | [17] I. T. Rosen et al. (2022) | full_text (arXiv) | confirmed |
| C-008 | [24] Y. X. Chong et al. (2020) | full_text (arXiv) | confirmed |
| C-009 | [22] C.-Z. Chang et al. (2013) | full_text (arXiv) | confirmed |
| C-010 | [23] C.-Z. Chang et al. (2015) | full_text (arXiv) | confirmed |
| C-011 | [16] L. K. Rodenbach et al. (2021) | full_text (arXiv) | confirmed |
| C-012 | [18] G. M. Ferguson et al. (2023) | full_text (arXiv) | confirmed |
| C-013 | [7] E. J. Fox et al. (2018) | full_text (arXiv) | confirmed |

## Appendix C: Limits of this review

- All sources were read as arXiv versions, not the published ones, and only the passages relevant to the cited statement.
- References [1]-[6], [8]-[10], [12], [20], [21] and [25] were not read; statements of the paper that rest on them were not checked against them. Citation verification "all" refers to the sources this review relies on. F-03 relies on other sources for the scale of activation energies.
- The NIST statistics handbook was refused by the network settings; checklist items on fitting practice rest on direct calculation and unverified judgement.
- Data values were read from the vector graphics of Fig. 2; the paper provides no table.
- The reviewer's finite-element geometry is estimated from Fig. 4 and is not the device's. Numbers that depend on it (refitted parameters, k range) are indicative. The rank result and the identities do not depend on it.
- No search for uncited related work was made.
