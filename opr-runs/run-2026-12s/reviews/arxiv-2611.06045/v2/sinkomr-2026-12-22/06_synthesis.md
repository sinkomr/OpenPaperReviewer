# Review of "Single-crystal X-ray diffraction of BC8 carbon near terapascal pressures"

| | |
|---|---|
| Paper | arXiv:2611.06045v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports the first direct crystallographic identification of BC8 carbon, as a single crystal grown from the melt in laser-shocked diamond. The shots produce discrete diffraction spots, and one three-spot group (G5, shot 366) fits a cubic-like lattice near 3.5 Å well. The identification is not established. The most important reason: the paper states that BC8 has space group Ia-3, which forbids (310) and (130), yet it indexes four spots with those indices, including one of its two three-spot groups, and lists {310} as supporting family. Its own orientation fits also require several orientations within each shot, against the single-crystal wording. The supplement was not available. The claim may still be true.

**In plain language.** The authors say they saw a long-predicted dense form of carbon by firing lasers at diamond and taking an X-ray snapshot. Some of the X-ray spots they use as its fingerprint are ones that this crystal structure cannot produce. A few spots do fit, which makes this an interesting candidate that needs further testing rather than a confirmed discovery.

## 2. What the paper establishes

- Discrete spots appear in the driven-shot records beside Ta and diamond features (A-03), with a configuration and calibration that look sound at figure level (A-01, A-02).
- Angles between scattering vectors are a stronger test than radial matching (A-04).
- The G5 triplet (002), (-1-2-1), (-2-20) is geometrically consistent; this review reproduced RMS about 0.5° from Fig. 2D (C-03, C-06). In a random-azimuth Monte Carlo, one triplet matches that well with probability about 1e-4.
- The quoted densities follow arithmetically from the assigned indices (part of D-03).
- The background statements on BC8 theory and earlier experiments are supported (E-05 to E-09).

## 3. Main problems

### 3.1 Critical

#### I-1: The BC8 identification is not established (E-01, E-02, E-04, D-01, C-02, C-01)

Ia-3 requires hk0 reflections to have even h and k. (310), (130) and their sign variants therefore have zero structure factor (checked by direct summation over the 16 sites). Fig. 2 assigns four spots to them (one in G1, two in G4, one in G6), and p.3–4 counts {310} among compatible families. Without (130), G1 is a pair. Pairs are weak: a random pair matches within 2° with probability about 0.12–0.2 for allowed families. The paper calls G1 a candidate and the pairs tentative (p.3), but its abstract and Discussion do not. Indices were assumed BC8 before fitting; no competing phase, unframed spot, chance rate or null shot is treated. The best case is G5: allowed indices, a good fit, rarely matched by chance among seven spots, and the densities do not change without the forbidden spots. It remains one triplet from an unreported pool with no competing phase tested. Ref. 27 called structural confirmation open, and ref. 26 reports diamond to 1 TPa [C-001, C-007]. Resolution: blind indexing of all spots with allowed reflections only, computed intensities, a chance test and null shots.

#### I-2: Formation from the melt is inferred, not observed (B-04, E-03)

One exposure per shot, no temperature, and no liquid-to-crystal sequence. The path is a mapping onto a literature Hugoniot. Resolution: time-resolved diffraction showing liquid then crystal, with temperature.

#### I-3: "Single crystal" conflicts with the fitted orientations (C-05)

Shot 242 has four groups with separate matrices, and two (-200) spots 64° apart, so one lattice cannot account for them; in shot 366 the (200) spot of G6 is about 130° from the (002) of G5, where one crystal requires 90°. The paper's mention of "individual crystalline domains" (p.3) does not rescue "a single BC8 crystal lattice" (p.2). At most, several crystalline domains are indicated, and only if the phase is established. Resolution: one matrix indexing all assigned spots, or drop the wording.

### 3.2 Major

#### I-4: Spacing and density checks are not independent (D-02, D-03, D-04, D-08)

Cubic reference lines are computed at the density fitted to the same spots; the two densities come from the same selection and index procedure; the 8% spread in {200} spacings is absorbed by free cell edges and attributed to distortion without a model. Resolution: a density or index set fixed independently.

#### I-5: The pressure history cannot be checked (B-01)

The supplied material has no VISAR record or conversion (the supplement, not available, may). Text (1.2 to 0.8 TPa) and caption (820–1200 GPa) agree to rounding, but the path plotted in Fig. 1B runs from about 1155 to 770 GPa. Resolution: publish the traces and conversion, and reconcile the figure.

## 4. Minor and cosmetic points

- B-02, B-03: mapping is model-dependent; no data for shot 366 drive.
- C-04: leave-one-out is not out of sample.
- C-07: diamond-forbidden reflections do not single out BC8.
- D-05, D-06: density exceeds liquid trends only by about 2σ.
- D-07: the 6.95 g/cm³ anchor has ±0.50 in ref. 27, omitted here.
- D-09: the 830–1000 GPa window is from ref. 27, not ref. 25.
- Fig. 1C labels (020) and (121), which Fig. 2B does not label (they may be among its unlabelled lattice-fit frames).
- Caption of Fig. 3C places "(27)" beside this work's density; "Funding: Examples:" remains on p.9.
- The paper does not mention that ref. 26 disputes an earlier BC8 report.

## 6. References

Refs. 15 and 26 support their use. Refs. 27 and 5 support it in part (dropped uncertainty; only abstract of ref. 5 read). Ref. 25 does not give the window it is cited for. Refs. 3 and 17 match their abstract or text. Ref. 3 carries a figure correction that does not affect the use. Ref. 28 also carries a correction; it is background only.

## 7. Methods

Calibration looks adequate at figure level. The main gaps are the indexing procedure (no allowed-reflection filter, selection rule or chance test), no null shot, no VISAR record, no disclosed density uncertainty model, and no supplement or raw data.

## 8. What would settle the open questions

Smallest set for the Critical findings:

1. A table of every detected spot (2θ, φ, intensity) for both shots, indexed with only allowed reflections against BC8, diamond, Ta, Au and other carbon candidates, with a chance-match test.
2. Undriven and diamond-free target shots.
3. Time-delayed shots with temperature, to see liquid then crystal.

Then: VISAR records; computed intensities; more shots; an XFEL probe.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: first direct identification of BC8 | not established |
| B-04: formed from molten carbon | not established |
| C-05: formed as a single crystal | contradicted |
| C-01: common orientation within each group | established in part |
| E-02: resolves the post-diamond quest | not established |
| E-03: establishes a high-temperature route | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Drive and probe configuration | 1 | Supported | none | Medium |
| A-02 | Angular calibration | 1 | Supported | none | Medium |
| A-03 | Discrete spots | 1 | Supported | none | High |
| A-04 | Constraint beyond radial matching | 1 | Supported | none | High |
| B-01 | Pressure during the exposure | 2 | Cannot Evaluate | Major | High |
| B-02 | Sampled conditions cross the BC8 melting region | 2 | Partially Supported | Minor | Medium |
| B-03 | Shot 366 conditions | 1 | Cannot Evaluate | Minor | High |
| B-04 | BC8 formed from molten carbon | 3 | Unsupported | Critical | Medium |
| C-01 | Common orientation within each indexed group | 2 | Partially Supported | Major | High |
| C-02 | G1 orientation association | 2 | Partially Supported | Major | High |
| C-03 | G5 orientation association | 2 | Supported | none | High |
| C-04 | Leave-one-out prediction | 2 | Partially Supported | Minor | Medium |
| C-05 | Single crystal | 3 | Contradicted | Critical | High |
| C-06 | Stronger support in shot 366 | 1 | Supported | none | Medium |
| C-07 | Reflections forbidden for diamond | 2 | Partially Supported | Minor | High |
| D-01 | Spacing families include {310} | 2 | Contradicted | Major | High |
| D-02 | Family centres match cubic BC8 | 2 | Unsupported | Major | High |
| D-03 | Lattice densities | 2 | Partially Supported | Major | Medium |
| D-04 | Agreement of two densities | 2 | Unsupported | Major | High |
| D-05 | Density above liquid trends | 2 | Partially Supported | Minor | Medium |
| D-06 | Positive melting slope | 1 | Partially Supported | Minor | Medium |
| D-07 | Trend-anchored density | 2 | Partially Supported | Minor | High |
| D-08 | Departures from cubic spacings | 2 | Unsupported | Major | Medium |
| D-09 | Pressure window | 1 | Partially Supported | Minor | High |
| E-01 | First direct identification of BC8 | 3 | Unsupported | Critical | Medium |
| E-02 | Resolves the post-diamond question | 3 | Unsupported | Critical | Medium |
| E-03 | High-temperature route established | 3 | Unsupported | Critical | Medium |
| E-04 | Benchmark for models | 2 | Unsupported | Major | Medium |
| E-05 | Prediction of BC8 | 1 | Supported | none | High |
| E-06 | Structure searches find BC8 | 1 | Supported | none | High |
| E-07 | Diamond persists to 2 TPa | 1 | Supported | none | Medium |
| E-08 | Prior shock XRD found no BC8 | 1 | Supported | none | Medium |
| E-09 | Previous study proposed a BC8 region | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sun et al. 2026 (ref. 27) | full_text | confirmed |
| C-002 | Knudson et al. 2008 (ref. 5) | abstract | confirmed |
| C-003 | Correa et al. 2006 (ref. 15) | full_text | confirmed |
| C-004 | González-Cataldo et al. 2021 (ref. 25) | full_text | confirmed |
| C-005 | Nguyen-Cong et al. 2024 (ref. 23) | full_text | confirmed |
| C-006 | Oganov and Glass 2006 (ref. 17) | full_text | confirmed |
| C-007 | Millot et al. 2026 (ref. 26) | abstract | confirmed |
| C-008 | Lazicki et al. 2021 (ref. 3) | abstract | confirmed |
| C-009 | Rygg et al. 2020 (ref. 28) | abstract | confirmed |

## Appendix C: Limits of this review

- Materials and Methods, Supplementary Text, Figs. S1–S6 and Tables S1–S5 were not available. They may contain tests that would change the Medium-confidence verdicts; they cannot make (310) allowed in Ia-3.
- Spot positions were read from Fig. 2 (about ±0.5° in 2θ, ±2° in azimuth); raw images were not available.
- The chance-match estimates assume uniform random azimuths, the observed 2θ values, and only the families tried; real backgrounds are not uniform, and the number of spots available to choose from is unknown.
- Ref. 5 was read as abstract only; ref. 26 not in full.
