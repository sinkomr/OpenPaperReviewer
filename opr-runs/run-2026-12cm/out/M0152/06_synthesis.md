# Review of "Anisotropic wetting on uniaxial wrinkled surfaces: drop deformation scaling with roughness and intrinsic fluid wettability"

| | |
|---|---|
| Paper | arXiv:2612.25408, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the footprint elongation αR of many liquids on wrinkled PDMS and claims a simple scaling, αRΠ = rΠ + δ, with Π = γ(1 − cos θY), roughness r and a modest deviation δ (up to about 10%). The measured trends hold: flat surfaces give round footprints, and elongation grows with roughness and with better wetting. The scaling does not hold. With δ defined as (αR − r)Π the equation is an identity, and the apparent collapse comes from multiplying both axes by the same Π. In the paper's own data αR reaches about 2.2 where r = 1.14, about 90% above the claimed baseline. The printed map equation, SI footprint sizes, Bond numbers and quoted sliding speeds are also wrong in ways that can be checked from the figures.

**In plain language.** Drops on finely grooved rubber stretch along the grooves, and they stretch more when the liquid wets the rubber well. The paper shows that. It also offers a formula said to predict the stretching, but the formula needs the answer as an input and its graph looks good mainly because of how it is drawn. A few runs suggest drops slide faster on the grooved surface.

## 2. What the paper establishes

- Planar replicas give round footprints; on wrinkled ones αR depends on r and θY (B-01, B-04, B-05, B-06), from about 1 to 2.4.
- Trends at small and large A and Π (D-01, D-02, D-03).
- A linear relation between γ(1 − cos θY) and γ for these liquids on PDMS (A-05).
- Silwet drops on a vertical plate: ordering of speeds with wettability, and only the most wetting 2 µL drop slides (E-02, E-05).
- The roughness formula is correct for a sinusoid (A-01).

The use of many liquids on one substrate family, a flat control for both wetting and sliding, and a paired flat/wrinkled sliding design are sound choices.

## 3. Main problems

### 3.1 Critical

#### I-1: The scaling relation is an identity and its collapse does not test it (C-04, C-05, C-13)

δ is computed from each data point as (αR − r)Π, so αRΠ = rΠ + δ holds for any data. Dividing by Π gives αR = r + δ/Π. Fig. 3 multiplies both axes by Π, which runs from below 1 to about 110 mN/m. A point with θY ≈ 12°, γ = 20 mN/m, αR = 2.2 and r = 1.14 lands at (0.50, 0.96) mN/m, visually on the line. The text notes that isotropic data would follow lines y = x/r (Sec. II D), but draws none; for r ≤ 1.19 they lie within 16% of the diagonal. Replacing r by 1 would move points by at most about 20 mN/m on a 150 mN/m axis. *Resolution:* plot αR (or αR − r) against θY with uncertainties, and compare with a model that does not use r.

#### I-2: The stated size and limits of the deviation contradict the data (C-07, C-06, C-09, C-10, C-12)

The abstract gives up to ∼10% at moderate roughness and low γ or θY; the body gives ≈20% at r = 1.14. Fig. 2(g) shows αR up to 2.2 at r = 1.14, so αR/r − 1 ≈ 0.9. The statement that αR → r at both ends is wrong at the low end: δ → 0 does not make δ/Π → 0. The parabola gives αR → r(1 + AL) ≈ 1.5 as rΠ → 0, while the data are near 2.2. The excess αR − r does grow with roughness and wetting; δ itself, as fitted, falls to zero at low Π, and its peaks are not monotonic in r (7.0, 7.5, 6.5, 10.2, 10.9 ± 4.8 mN/m). *Resolution:* state the deviation in αR, by regime.

### 3.2 Major

#### I-3: The rough-surface energy is not the Wenzel one (C-02, C-03)

Wenzel's relation is cos θW = r cos θY [C-001]. The corresponding cost per projected area of covering the rough solid is γ(1 − r cos θY), not rγ(1 − cos θY): r should not multiply the liquid–air term (reviewer's derivation). No calculation supports αRΠ as the energy of an elongated drop.

#### I-4: The map is only approximate, and its printed equation is wrong (D-06, D-05)

The fitted map (RMSE 0.11) follows the broad trend and its three regimes survive. It gives αR ≈ 1.15 on a flat surface, where the data give 1, and about 1.9 where data reach 2.2. Eq. 3 as printed, with the listed parameters, gives 3.35 at A = 0, Π = 0 and diverges at Π = Πc; the form αR = αmin + (αmax − αmin)/(1 + exp[−(Πc − Π)/W]) reproduces the plotted isolines (a minor correction). *Resolution:* print the fitted function, constrain αR = 1 at A = 0, and show residuals and a validity range.

#### I-5: Sliding and prediction claims go further than the runs (E-01, E-04, E-08, F-02)

Sliding compares flat and A ≈ 4 µm surfaces, Silwet only, apparently one run each. αR was not measured on the sliding drops; the static values for these liquids (Figs. 2, 4a) change together with Π, which also sets mobility, and the flat surface shows the same ordering with Π. So a link between αR and sliding propensity, or classes of behaviour set by αR, is not isolated. What stands: in these runs the wrinkled surface gave equal or greater motion along the ridges. No part of the framework predicts sliding. *Resolution:* repeated runs over several amplitudes, onset volume against measured αR.

## 4. Minor and cosmetic points

- A-11: the SI states footprint radii of 3–7 mm and Figs. S6–S8 plot diameters of 8–41 mm, whereas a 2 µL cap at 12–111° is 1.6–4.6 mm across and the micrographs of Figs. 2(a) and S5 agree with that. αR, a ratio, is unaffected; the calibration and volumes should be stated.
- A-10: no read-off time or steadiness criterion is given; for silicone oil, R⊥ and αR are still rising at 25 s in Fig. S8 ("initial spreading stage").
- A-08: Bo = 0.3–1.1 is what the diameter would give; with the radius, 2 µL gives about 0.08–0.29. Figs. 1(g), 2(d), 5(g) need checking.
- E-03: traces in Fig. 5(b–e) give about twice the quoted speeds or more (e.g. about 1.1 and 0.8 cm/s against 0.6 and 0.4); the flat/wrinkled order is unchanged.
- E-06: speed is not monotonic in Bo in Fig. 5(g).
- E-07: the text says R⊥ is larger, then smaller, for the elongated footprint.
- B-02: 0.5 v/v% Silwet should be near 22, not 35 mN/m (Fig. S2).
- B-03: the gravity explanation is confounded with θY.
- C-01: Π is minus the spreading coefficient. C-08: the large-Π collapse cannot resolve r. C-11: the Fig. S10 caption gives the wrong δ. C-14: the r = 1.19 scatter is not diagnosed.
- A-02, A-03, A-04, A-06, A-07, A-09, F-03: ranges, reading time, "Zisman plot" naming, calibration-curve form, evaporation labels.
- D-04, F-01: fluid-independence untested; novelty should be stated against [3] and [9].
- A-12: origin of ±0.1 not given (Cannot Evaluate).

## 6. References

[9] and [3] could be read only as abstracts [C-003, C-002]; both report anisotropy on wrinkled surfaces against wettability or geometry. Neither the relation vs ∝ 1/R⊥ nor the roughness formula could be checked in them. The Wenzel relation was checked in an open source [C-001]. Other references were not read.

## 7. Methods

Sound: flat controls, common substrate material, correct sinusoid roughness. Gaps: image scale and volume, steadiness criterion, uncertainties, surface table, liquid table, null test of the scaling, the fit function as used, sliding repeats, data deposit.

## 8. What would settle the open questions

Smallest set for the Critical findings: the first two.

1. Plot αR − r against θY for every surface with replicate spread.
2. Fit a model that predicts αR from independent inputs (A, d, θY, volume) and test it on held-out liquids.
3. Publish image calibration, volumes and time traces for all liquids.
4. Publish the fitted map function and data.
5. Repeat sliding runs with several amplitudes and a surfactant-free liquid.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: αR falls with γ and θY | established |
| B-06: flat isotropic; rough depends on r and θY | established |
| C-04: scaling αRΠ = rΠ + δ | not established |
| C-05: scaling collapses all data | not established |
| C-06: δ grows with r and wetting | established in part |
| C-07: deviation up to ∼10% | contradicted |
| D-06: map of αR(Π, A) | established in part |
| E-01: αR raises sliding propensity | established in part |
| E-04: wrinkles speed sliding | established in part |
| F-02: framework estimates footprint and sliding | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sinusoidal wrinkles and Eq. 1 | 1 | Supported | none | High |
| A-02 | Geometry range and r values | 1 | Partially Supported | Minor | High |
| A-03 | Liquid surface-tension range | 1 | Partially Supported | Cosmetic | High |
| A-04 | Surfactant surface tension at 100 s | 1 | Partially Supported | Minor | Medium |
| A-05 | Linear Π–γ relation | 1 | Supported | none | Medium |
| A-06 | Zisman plot and critical surface tension | 1 | Partially Supported | Minor | Medium |
| A-07 | Contact-angle calibration curve | 1 | Partially Supported | Minor | High |
| A-08 | Bond numbers of the 2 µL drops | 1 | Contradicted | Minor | High |
| A-09 | Evaporation over 100 s | 1 | Partially Supported | Cosmetic | High |
| A-10 | Anisotropy read at steady R⊥ | 1 | Unsupported | Minor | Medium |
| A-11 | Droplet footprint size | 1 | Contradicted | Minor | High |
| A-12 | Replicates and ±0.1 uncertainty | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Water footprint stays circular | 1 | Supported | none | High |
| B-02 | Silwet capsule at 0.5 v/v% | 1 | Partially Supported | Minor | High |
| B-03 | Bond number drives anisotropy | 2 | Unsupported | Minor | High |
| B-04 | Roughness amplifies αR at fixed Bo | 1 | Supported | none | High |
| B-05 | Anisotropy falls with γ and θY | 1 | Supported | none | High |
| B-06 | Planar isotropic; rough depends on r and θY | 1 | Supported | none | High |
| C-01 | Π as a spreading cost | 1 | Partially Supported | Minor | High |
| C-02 | rΠ as the rough-surface energy | 2 | Contradicted | Major | High |
| C-03 | αRΠ as the deformation energy | 2 | Unsupported | Major | High |
| C-04 | The scaling relation | 2 | Unsupported | Critical | High |
| C-05 | The collapse of all data | 2 | Unsupported | Critical | High |
| C-06 | Trends of δ with r and wettability | 2 | Partially Supported | Major | High |
| C-07 | Deviation stays near 10% | 2 | Contradicted | Critical | High |
| C-08 | Collapse at large rΠ | 1 | Partially Supported | Minor | High |
| C-09 | Return to baseline at strong wetting | 2 | Contradicted | Major | High |
| C-10 | Monotonic peak height | 2 | Contradicted | Minor | High |
| C-11 | Definition of δ | 1 | Contradicted | Cosmetic | High |
| C-12 | Maximum deviation of 20% | 2 | Contradicted | Major | High |
| C-13 | Generality across fluid types | 2 | Unsupported | Major | High |
| C-14 | Scatter at r = 1.19 | 2 | Unsupported | Minor | Medium |
| D-01 | Isotropy at small amplitude | 1 | Supported | none | Medium |
| D-02 | Elongation at low Π | 1 | Supported | none | High |
| D-03 | Near circular at high Π | 1 | Supported | none | High |
| D-04 | Π and A govern anisotropy | 2 | Partially Supported | Minor | Medium |
| D-05 | The fitted map equation | 2 | Contradicted | Minor | High |
| D-06 | The anisotropy map | 2 | Partially Supported | Major | High |
| E-01 | Anisotropy promotes sliding | 2 | Partially Supported | Major | High |
| E-02 | Slowing with Π̃ on wrinkles | 1 | Supported | none | High |
| E-03 | Quoted sliding speeds | 1 | Contradicted | Minor | High |
| E-04 | Wrinkles speed up sliding | 2 | Partially Supported | Major | High |
| E-05 | Small drops slide only at lowest Π̃ | 1 | Supported | none | High |
| E-06 | Bond-number threshold | 2 | Contradicted | Minor | High |
| E-07 | R⊥ explains faster sliding | 2 | Unsupported | Minor | Medium |
| E-08 | Sliding classes from anisotropy | 2 | Unsupported | Major | High |
| F-01 | Gap in the literature | 2 | Partially Supported | Minor | Medium |
| F-02 | Estimation framework | 2 | Partially Supported | Major | High |
| F-03 | Scope of the experiments | 1 | Partially Supported | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | X. Xu, arXiv:1609.07628 | full_text | confirmed |
| C-002 | Chung et al., Soft Matter 3, 1163 (2007) | abstract | corrected |
| C-003 | Lama et al., Soft Matter 21, 7125 (2025) | abstract | corrected |

## Appendix C: Limits of this review

- Every cited source was opened, but [3] and [9] as abstracts only; [9]'s publisher refused the download and the hosts with copies of [3] are blocked here. Other references were not read.
- Raw data are not available; values were read from figures, with limited precision.
- The reconstruction of Eq. 3 is the reviewer's inference from the plotted map.
- Checklist item P-14 rests on unverified judgement.
- No human has checked this review.
