# Review of "Fabrication-free assessment of microwave losses in germanium-based dielectrics and superconductors"

| | |
|---|---|
| Paper | arXiv:2608.28463v2 |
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

The paper places unpatterned chips over a superconducting resonator array to measure their microwave loss, and applies this to Ge wafers, a Ge/SiGe heterostructure and PtSiGe films with and without a Nb overlayer. The main measurements stand: the sensor responds clearly to unpatterned targets, the quoted loss medians reproduce from the public data, PtSiGe is far lossier than Nb, and a Nb overlayer lowers that loss about twelvefold. Three headline statements need narrowing. The on-chip cross-check is one resonator on a chip with a different surface history. The similarity of the buried buffer layers to bulk Ge is bounded only to about a factor of two. The temperature sweeps are of aged chips (one resonator for PtSiGe), and the quoted RF critical temperatures (not an abstract claim) follow from a preset quasiparticle amplitude that exceeds what Mattis-Bardeen theory allows.

**In plain language.** The authors built a way to test how much microwave energy a material absorbs without making a device on it. It works and shows that one candidate superconductor is very lossy and that a niobium coating helps a lot. Some of the finer conclusions rest on very few measurements or on weak sensitivity.

## 2. What the paper establishes

- A lithography-free flip-chip measurement of effective loss on chip targets, with matching vacuum and Nb-on-Si references (A-01, A-05, A-06, D-02).
- Effective, surface-inclusive loss tangents near 2e-4 for the Ge wafer and etched stack, lower after HF (B-01, B-10).
- PtSiGe films are much lossier than Nb; a Nb overlayer reduces the loss about twelvefold and raises Tc about threefold (D-01, D-06, C-06).
- Oxide dielectric loss cannot explain the film loss (D-09).
- Structure and surface observations from STEM-EELS and XPS (C-01, C-03, C-04, C-07), and an NbN kinetic-inductance check (E-04).
- The data and plotting notebook are public, and the loss values in Figs. 2 and 4 reproduce from them.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The on-chip cross-check is one resonator on a differently treated surface (B-05)

The on-chip value, 208±19e-6, is the median and scatter of seven drive powers of a single 6.94 GHz resonator (public table CPS_QW_etched.csv [C-008]). After the participation correction it is 222, which is 13 % above the flip-chip 197, not 10 %. The resonator chip had a 15 s buffered oxide etch and a chlorine plasma etch; the flip-chip "QW etched" chip had neither, and the paper shows that HF treatment changes this loss by about a factor of two. Agreement and the absence of "large additional fabrication-associated loss" could therefore hide offsetting effects. A single resonator can be far from typical [C-007]. To resolve: several resonators, and a flip-chip chip given the same etches.

#### I-2: "Comparable to bulk Ge" is weakly constrained (B-03)

The buried heterostructure holds only about 17 to 18 % of the target field energy. From 199±40 and 197±29, the layer-minus-substrate difference is -12±290e-6 (±130 using standard errors), so a layer with roughly 1.6 to 2.4 times the Ge value would be missed at one standard deviation. "At the present sensitivity" is stated once, and then dropped in Sec. I and IV. To resolve: matched-surface chips with varied layer thickness or two pillar heights.

#### I-3: Temperature sweeps and the RF critical temperatures (E-01, E-02)

Fig. 4(b) uses 1/A_QP = 10. For a Mattis-Bardeen surface impedance with hf well below the gap, 1/A_QP cannot exceed 4α/π, where α ≤ 1 is the kinetic-inductance fraction. At these frequencies numerical integration allows up to about 1.5 times more, still at least about five times below 10; with α near 0.18 estimated from Fig. 5 the expected value is a few tenths. With the paper's backgrounds, the 53 and 58 mK points then give Tc of 0.17-0.18 K (PtSiGe) and 0.20-0.22 K (Nb-PtSiGe), not 0.30 and 0.33 K; α = 1 gives at most about 0.24 and 0.27 K, and free fits of all five points give 0.13-0.22 K. The source of the model reports that Tc and this amplitude are not separable with limited high-temperature data [C-001], and the released notebook sets them as constants. The sweeps are of aged chips [C-008], which the paper does not say; PtSiGe has one resonator, while Nb-PtSiGe sweeps of further resonators in the deposit rise alike. The qualitative result, loss activated well below the DC gap, survives for these aged films; the Tc values and the extension to the films as prepared do not follow. To resolve: fit Qi(T) and frequency shift with α fixed, on as-grown films, with a Nb/Si control sweep.

#### I-4: Aging comparison rests on one aged PtSiGe resonator (D-04, D-07)

736±112e-6 is the mean of two drive-power points (847, 625) of one resonator, with ±112 half their difference [C-008]. It is compared with a six-resonator median of 158±141 whose largest member is 488. The loss likely rose (the high-power value is several times the as-grown median), but by how much, and how this compares with the 1.1 to 1.7 times rise of the coated film, is not determined. To resolve: matched resonators before and after on the same chip.

## 4. Minor and cosmetic points

- A-04: the 20e-6 floor is about one baseline standard deviation; the upper limit 1000e-6 disagrees with App. F (about 3800e-6).
- A-07: a weighted average does not bound the loss of a low-weight layer.
- B-02: the 1e-8 silicon value in [36] is for Czochralski, not float-zone, material [C-002].
- B-04: ±19 is drive-power scatter of one resonator.
- B-06: the 25e-6 excess is within uncertainty.
- B-07: "confirming" no large fabrication loss is too strong for the same single-resonator comparison.
- B-08: 678 is a median; the mean is 904e-6.
- B-09: Hall-bar conductance data are not given.
- B-10: App. B 5 names the virtual-layer substrate as the HF-treated one, against the text.
- B-11: the factor of two for the stack compares with the etched sample; against as-grown it is much larger.
- B-12, B-13: carrier and TLS explanations are untested.
- B-14: no other stack type was measured, and the paper's values are not below those it tabulates for [12] [C-005]; Sec. IV defers a consistent comparison, so the corroboration should be dropped.
- C-02: roughness method not stated. C-05: argon map not shown. C-06 note: the two Tc labels use different criteria.
- D-03: invokes the metal-substrate interface that Sec. III C says is not probed.
- D-05: BOE and as-grown sets overlap (p = 0.11).
- D-08: Sec. III C and App. G 2 differ on the role of surface oxide.
- D-07 note: three aged Nb-PtSiGe scans are left out as duplicates although their frequencies and losses differ from those kept [C-008].
- D-10: normal-metal inclusions not separated from low-gap quasiparticles.
- D-11: the announced sheet-resistance estimate is not in App. G 2.
- D-12: non-detection of a resonance shown without data.
- D-13: one PtSiGe recipe does not limit a class of materials.
- E-03: flip-chip kinetic inductances (3.8, 3.0 pH/sq) are 38 and 46 % below App. E's transport estimates (6.1, 5.6), far beyond ±0.2; App. E calls those estimates rough, but the difference is not discussed.

## 6. References

[26], [14] support their use. [34] supports the model form but warns against the parameter extraction. [36] supports the number for Czochralski rather than float-zone silicon. [12] supports usable resonators on forward-graded stacks, not a comparison with this stack. [17], read as a preprint under a different title and sharing two authors with this paper, reports much lower loss for its best resonator, with a wide spread across resonators. [45] supports slow Nb oxide regrowth. Other references of the paper were not opened.

## 7. Methods

Flip-chip sensing with vacuum and Nb references is sound; participation uncertainty is not propagated. Most conditions use three to nine resonators with all points shown; two key values use one. Quoted central values are medians although described as averages. The temperature fit has the gaps in I-3; kinetic-inductance uncertainties omit systematics. Data deposit is a strength.

## 8. What would settle the open questions

No finding is Critical. In order of value:

1. Temperature fits with α fixed, frequency-shift data and a control sweep on as-grown films (I-3).
2. Several on-chip resonators and a flip-chip chip with matched etching (I-1).
3. Two pillar heights or varied buffer thickness with matched surfaces (I-2).
4. Before-and-after data on several PtSiGe resonators (I-4).
5. Independent kinetic-inductance measurement of the Pt films (E-03).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: fabrication-free sensing | established |
| B-01: loss tangents of Ge and etched stack | established (as effective, surface-inclusive values) |
| B-03: buffer and interfaces like bulk Ge | established in part |
| B-05: on-chip and flip-chip agree | established in part |
| C-06: Tc raised about threefold | established |
| D-01: PtSiGe films are lossy | established |
| D-06: Nb coating lowers loss | established |
| E-02: temperature dependence and gap inhomogeneity | established in part |
| F-01: constraints, guidance, method | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fabrication-free sensing scheme | 2 | Supported |  | High |
| A-02 | Prior fabrication-free work | 1 | Supported |  | Low |
| A-03 | Pillar stability | 1 | Supported |  | Medium |
| A-04 | Detectable loss-tangent range | 1 | Partially Supported | Minor | High |
| A-05 | Depth weighting | 1 | Supported |  | High |
| A-06 | Vacuum baseline | 1 | Supported |  | High |
| A-07 | Effective loss as an upper bound | 2 | Partially Supported | Minor | High |
| B-01 | Loss tangents of Ge and etched stack | 2 | Supported |  | High |
| B-02 | Comparison with bulk silicon | 1 | Partially Supported | Minor | High |
| B-03 | Buffer and interfaces against bulk Ge | 2 | Partially Supported | Major | High |
| B-04 | On-chip total loss and material value | 1 | Partially Supported | Minor | High |
| B-05 | On-chip and flip-chip agreement | 2 | Partially Supported | Major | High |
| B-06 | Extra on-chip loss from fabrication | 2 | Unsupported | Minor | High |
| B-07 | No large fabrication loss | 2 | Partially Supported | Minor | Medium |
| B-08 | As-grown heterostructure loss | 1 | Partially Supported | Minor | High |
| B-09 | HF suppresses conduction | 1 | Partially Supported | Minor | Medium |
| B-10 | HF-treated stack comparable to Ge | 2 | Supported |  | Medium |
| B-11 | Factor of two from HF | 1 | Partially Supported | Minor | High |
| B-12 | Power-independent losses from carriers | 2 | Partially Supported | Minor | Medium |
| B-13 | TLS concentration and power dependence | 2 | Unsupported | Minor | Medium |
| B-14 | Corroboration of the grading advantage | 2 | Unsupported | Minor | High |
| C-01 | QW consumed by silicide | 1 | Supported |  | Medium |
| C-02 | Roughness reduction | 1 | Partially Supported | Minor | Medium |
| C-03 | Segregation of silicide and germanide | 1 | Supported |  | Medium |
| C-04 | Oxygen location | 1 | Supported |  | Medium |
| C-05 | Argon bubbles | 1 | Cannot Evaluate | Minor | High |
| C-06 | Critical temperature enhancement | 1 | Supported |  | High |
| C-07 | XPS shows partial oxide removal | 1 | Supported |  | Medium |
| D-01 | High loss of PtSiGe | 2 | Supported |  | High |
| D-02 | Nb on Ge loss | 1 | Supported |  | High |
| D-03 | Origin of Nb-on-Ge excess | 1 | Unsupported | Minor | High |
| D-04 | Aging of bare PtSiGe | 2 | Partially Supported | Major | High |
| D-05 | Oxide etch lowers PtSiGe loss | 1 | Partially Supported | Minor | Medium |
| D-06 | Nb coating lowers loss | 1 | Supported |  | High |
| D-07 | Reduced sensitivity to aging | 2 | Partially Supported | Major | Medium |
| D-08 | Loss as conductor plus surface oxide | 1 | Partially Supported | Minor | High |
| D-09 | Oxide dielectric loss insufficient | 2 | Supported |  | High |
| D-10 | Power-independent, non-dielectric channel | 2 | Partially Supported | Minor | Medium |
| D-11 | Sheet-resistance estimate announced | 1 | Contradicted | Minor | High |
| D-12 | Missing resonance of on-chip coated film | 1 | Partially Supported | Minor | Medium |
| D-13 | Generalization to reaction-based superconductors | 2 | Partially Supported | Minor | High |
| E-01 | RF critical temperatures | 2 | Unsupported | Major | High |
| E-02 | Temperature dependence and gap inhomogeneity | 2 | Partially Supported | Major | Medium |
| E-03 | Kinetic inductance of the films | 2 | Partially Supported | Minor | Medium |
| E-04 | NbN calibration | 1 | Supported |  | High |
| F-01 | Constraints, guidance and testing method | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Crowley et al. 2023 (read as preprint) | full_text | confirmed |
| C-002 | Acharya et al. 2026 | full_text | confirmed |
| C-003 | Ruggiero et al. (preprint of ref. [17]) | full_text | corrected |
| C-004 | Read et al. 2023 (read as preprint) | full_text | confirmed |
| C-005 | Valentini et al. 2024 (read as preprint) | full_text | confirmed |
| C-006 | Tosato et al. 2023 (read as preprint) | full_text | confirmed |
| C-007 | McRae et al. 2020 (read as preprint) | full_text | confirmed |
| C-008 | Authors' data and code deposit | full_text | confirmed |
| C-009 | Verjauw et al. 2021 (read as preprint) | full_text | confirmed |

## Appendix C: Limits of this review

- [17], [34], [26], [12], [14], [19] and [45] were read as arXiv preprints, not the published versions. References not listed above were not opened.
- The deposited data were read as tables; raw S21 traces were not refitted and simulations were not rerun.
- The α values in I-3 are estimated from plotted frequency shifts; no circuit model of the flip-chip sensor was built.
- No person has checked this review.
