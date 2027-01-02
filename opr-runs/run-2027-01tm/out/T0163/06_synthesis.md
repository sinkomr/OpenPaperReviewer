# Review of "Evidence of a Hybridized Topological State in Weyl Semimetal/Topological Insulator Mn3+xSn1-x/Bi0.85Sb0.15 Heterostructures"

| | |
|---|---|
| Paper | arXiv:2605.23765, v3 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that growing Bi0.85Sb0.15 on ferromagnetic (FM) Mn-Sn films produces "horns" in the anomalous Hall effect (AHE), and attributes them to a hybridized Weyl/topological-insulator interface state. The horns are real in the data shown, and minor-loop (FORC) analysis supports two AHE components of opposite sign at 300 K. The interface state is not shown. No measurement probes it, the controls differ from the sample in more than topology, and the fitted negative component is about as large as the AHE of a whole Weyl-semimetal film, which ordinary bulk explanations can supply. Three supporting statements disagree with the paper's own figures or its cited source: the "no adjustments" superposition, the coercivity trend, and low-temperature stability of the triangular phase at x ≈ 0.1.

**In plain language.** The authors stacked two materials and saw an unusual electrical signal that looks like two magnetic signals of opposite sign added together. That part is believable. Their explanation, a new quantum state where the two materials touch, is one possibility among several that were not ruled out. Some of the supporting numbers do not match the graphs.

## 2. What the paper establishes

- HiTUS films and stacks with (101) as the dominant reflection (A-01).
- Hysteretic negative AHE of Weyl-type Mn3Sn samples at 300 K, changing sign on cooling in the stack shown (B-01, B-02).
- Clear horns in FM film/Bi0.85Sb0.15 samples, present at 300 K and 5 K (D-01, F-01), and none in the Pt- or Ta-capped films shown (D-03).
- A FORC map at 300 K with two features at Hu = 0 and no paired THE-type feature (E-02), a good use of minor loops beyond visual inspection. Two-component AHE can mimic a topological Hall effect (E-01).
- A non-linear temperature dependence of the fitted negative term and its crossing of the FM term at low temperature (F-05, F-07).
- Exchange bias below 300 K that reverses with the cooling field and appears in both transport and magnetization (G-01, G-02, G-03). The reversal test is a sound control.

## 3. Main problems

### 3.1 Critical

#### I-1: The hybridized interface state is not demonstrated (H-01, H-02, H-04)

The evidence is the shape of a Hall loop. It supports a second AHE component of negative sign after Bi0.85Sb0.15 is added (Figs. 2c, 3b), not its location or its topological character. There is no thickness series, gating, spectroscopy or interface calculation. The cited model [C-003] allows two Dirac points for spin-symmetric coupling but predicts no Hall signal, and nothing shows that coupling applies.

Size check (derivation from Figs. 2a, 4a, S8a, S9a): the negative term at 300 K is about 1.0 µΩ·cm equivalent, the size of the whole WSM film (0.9 µΩ·cm). At 306 µΩ·cm and the thickness of about 95 nm that comparing Fig. 4a with the Fig. S8a fits implies (not stated), this needs about 1.0×10⁻⁴ S, or 2.7 e²/h, of extra Hall conductance (1.9 e²/h for 80 nm). This does not exclude an interface origin, but it makes a bulk one the natural thing to test: Mn3Sn-type regions in the FM film regaining net weight after the overlayer and second anneal. A magnetic Mn-Bi or Mn-Sb interfacial phase is another untested route (speculation).

What would resolve it: thickness series of both layers with matched anneal, interface EDS or TEM, and identification of the phase carrying the negative term.

### 3.2 Major

#### I-2: Triangular antiferromagnetic order to 5 K is not shown (F-03, F-02, G-04)

Ref. 13 keeps the triangular phase to 5 K for x > 0.15, and finds the transition near 150 K for x = 0.10 [C-001]. The paper states x ≈ 0.1, measures no composition, and its own WSM stack loses the negative AHE below 200 K. The argument that a negative AHE at 5 K shows triangular order assumes the component's origin, and the Fig. S8 caption attributes its 300-200 K drop to a triangular-to-helical transition. Exchange bias shows pinning, not which order pins. Composition of the FM films and M(T) or diffraction would settle it.

#### I-3: The controls do not isolate topology (D-04, D-05, H-03)

Pt and Ta caps differ from Bi0.85Sb0.15 in chemistry, shunting and, as far as stated, thickness and anneal. The WSM film differs from the FM film by the unidentified impurity, so it is not a clean interdiffusion control. A trivial resistive Bi-Sb cap with the same anneal, and EDS across both interfaces, would decide.

#### I-4: Bulk freeze-out is asserted (F-08)

No carrier or resistance data show that bulk states of these Bi0.85Sb0.15 layers freeze out near 50 K. The cited work is on (BiSb)2Te3 and no such result was found in it [C-004].

#### I-5: The FM phase is not identified, nor the gap mechanism (C-01, C-03)

A net positive AHE does not show that Weyl conduction is eliminated, since by the paper's own fits a negative term can sit under a positive one; a NiFe insert brings its own ferromagnetic AHE. The reference for the gap mechanism computes field-induced gaps in TaAs-family crystals [C-002].

## 4. Minor and cosmetic points

- E-03: the text says the sum of Figs. 2a and 2b reproduces the heterostructure "with no adjustments", but the curves summed in Fig. 2d are scaled by about 0.67 (FM) and 1.2 (WSM). Unscaled, the sum at ±1 T is about +1.14/-1.10 µΩ·cm, against +0.2/-0.4 measured. Weighting can be right for parallel channels but must be stated; the qualitative recreation (p. 8) survives.
- F-06: with R = A tanh(Bx + C) the switching field is -C/B. It rises steadily (0.60, 0.75, 0.87, 0.98, 1.02, 1.11 T from 300 to 5 K); the reported turnover at 200 K is in C only.
- F-04: the FM amplitude (0.131, 0.139, 0.129, 0.109, 0.077, 0.050 Ω) is only roughly linear in temperature.
- A-04: fluorine is never measured.
- A-02: XRD of FM films is shown only as heterostructures.
- A-03: no composition value or peak positions behind "slightly Mn rich".
- B-03: the weak-FM low-temperature phase is not shown for the Fig. 1c sample.
- B-04: the VSM loop depends on an undescribed background subtraction.
- C-02: Pt and NiFe inserts reverse the net sign; doping is not shown.
- D-02: "several" samples, with no count or data.
- D-06: the bare film's anneal history is not stated; "Figure 2(a)" on p. 8 should be 2(b).
- G-05: domain walls are assumed to cause the longitudinal features; ref. 18 was not read.
- H-05: ref. 26 already showed FORC data on a Mn3Sn/Bi85Sb15 stack [C-005].
- Fig. 3b: the dimple is at Hu ≈ -0.17 T, not +0.2 as captioned.
- Supplement items are cited as S1-S5 but labelled S5-S9.

![Figure 2 of the paper](figures/fig2_components.png)

*What to look at: the faint curves in (d) against the saturation levels in (a), about ±0.9, and (b), ±2.0 (E-03). From Fig. 2 of Van Haren et al., arXiv:2605.23765v3, CC BY-NC-SA 4.0; cropped and resampled, otherwise unchanged.*

## 6. References

Ref. 26 supports the FORC method, ref. 36 the two-component mimicry, ref. 12 the room-temperature AHE and its loss on cooling. Refs. 13, 42 and 31 support narrower statements than the ones they are attached to. Refs. 30 and 45 do not support their use. Ref. 18 could not be accessed. Sources other than ref. 18 were read as arXiv versions, not the published ones. Other references were checked as records only.

## 7. Methods

Sound: stated growth recipe, dense minor-loop data, field-reversal test of exchange bias, useful metal-cap comparisons. Gaps: no composition, thickness or impurity measurement; controls not matched; two-channel fits without weights, overlay or background treatment; no sample counts; data only on request.

## 8. What would settle the open questions

1. Thickness series of Mn-Sn and Bi0.85Sb0.15 with matched anneals (resolves the Critical finding together with item 2).
2. A trivial resistive Bi-containing cap on the same FM film, and EDS or TEM across the interface (smallest set with item 1).
3. Composition of FM and WSM films; XPS or SIMS for fluorine.
4. M(T), M(H) and minor loops of bare FM films before and after the 175 °C anneal.
5. Two-channel fits shown on the data, with stated background and -C/B; the weights used in Fig. 2d.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| H-01: hybridized topological state at the interface | not established |
| H-02: BiSb restores the Weyl-node signal | established in part |
| A-01: (101) films and stacks | established |
| B-01: negative AHE of WSM samples | established |
| C-01: impurities give an FM phase removing Weyl conduction | established in part |
| D-01: horns with BiSb | established |
| D-03: no horns with Pt or Ta | established |
| G-01: exchange bias below 200 K | established |
| G-04: bias from FM plus triangular AFM phases | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | (101) texture from HiTUS growth | 1 | Supported |  | Medium |
| A-02 | FM films keep the same orientation | 1 | Partially Supported | Minor | High |
| A-03 | Mn-rich composition | 1 | Unsupported | Minor | Medium |
| A-04 | Fluorine as the impurity | 2 | Unsupported | Minor | High |
| B-01 | Negative AHE of WSM samples at 300 K | 1 | Supported |  | High |
| B-02 | Sign change of the WSM stack on cooling | 1 | Supported |  | High |
| B-03 | Cause of the sign change | 1 | Partially Supported | Minor | Medium |
| B-04 | Magnetometry of the triangular phase | 1 | Partially Supported | Minor | Medium |
| C-01 | Impurities give an FM phase that removes Weyl conduction | 2 | Partially Supported | Major | Medium |
| C-02 | Pt or NiFe inserts switch Mn3Sn from WSM to FM | 2 | Partially Supported | Minor | High |
| C-03 | Gap at the Weyl nodes as mechanism | 3 | Unsupported | Major | High |
| D-01 | Asymmetric horns appear with BiSb | 2 | Supported |  | High |
| D-02 | Reproducibility across samples | 2 | Unsupported | Minor | High |
| D-03 | Heavy-metal overlayers give no horns | 2 | Supported |  | High |
| D-04 | Spin-orbit and roughness excluded | 2 | Unsupported | Major | Medium |
| D-05 | Interdiffusion excluded | 2 | Unsupported | Major | Medium |
| D-06 | Bare-film two-channel transport excluded | 2 | Partially Supported | Minor | Medium |
| E-01 | Two-component AHE can mimic THE | 1 | Supported |  | High |
| E-02 | FORC shows two AHE, no THE | 2 | Supported |  | Medium |
| E-03 | Superposition reproduces the horns with no adjustments | 2 | Contradicted | Minor | High |
| F-01 | Two-channel shape persists to 5 K | 2 | Supported |  | High |
| F-02 | Negative AHE at 5 K implies triangular order | 2 | Unsupported | Major | Medium |
| F-03 | Mn excess of these samples stabilizes the phase | 2 | Contradicted | Major | Medium |
| F-04 | FM amplitude linear in temperature | 2 | Partially Supported | Minor | Medium |
| F-05 | Topological channel is non-linear | 2 | Supported |  | Medium |
| F-06 | Negative-channel coercivity turns over at 200 K | 2 | Contradicted | Minor | Medium |
| F-07 | Amplitude upturn below 50 K | 2 | Supported |  | Medium |
| F-08 | Upturn attributed to bulk freeze-out | 3 | Unsupported | Major | High |
| G-01 | Exchange bias below 200 K in the bare FM film | 2 | Supported |  | Medium |
| G-02 | Bias reverses with cooling field | 1 | Supported |  | High |
| G-03 | Same bias in heterostructure magnetization | 1 | Supported |  | Medium |
| G-04 | Bias shows FM plus triangular AFM WSM phase | 2 | Partially Supported | Major | Medium |
| G-05 | Longitudinal horns from domain walls | 2 | Unsupported | Minor | Low |
| H-01 | Hybridized topological state at the interface | 3 | Unsupported | Critical | High |
| H-02 | BiSb restores the Weyl-node signal | 3 | Partially Supported | Major | Medium |
| H-03 | The channel is topological because metal caps fail | 3 | Unsupported | Major | Medium |
| H-04 | Spin-symmetric coupling creating Dirac points | 3 | Unsupported | Major | High |
| H-05 | Novelty of the heterostructure | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gas et al., APL Mater. (2025) | full_text | confirmed |
| C-002 | Kim et al., PRL (2017) | full_text | confirmed |
| C-003 | Juergens and Trauzettel, PRB (2017) | full_text | confirmed |
| C-004 | Van Haren and Lederman, PRB (2024) | full_text | confirmed |
| C-005 | Stephen et al., PRB (2025) | full_text | confirmed |
| C-006 | Tai et al., ACS Nano (2022) | full_text | confirmed |
| C-007 | Khadka et al., Sci. Adv. (2020) | full_text | confirmed |
| C-008 | Taylor et al., PRB (2020) | full_text | confirmed |
| C-009 | Higo et al., Nature (2022) | metadata | unverified |

## Appendix C: Limits of this review

- Values were read from rendered figures; uncertainties are about 0.05 µΩ·cm, 0.05 T and, for Fig. S8, 0.002 Ω.
- Film thicknesses and raw data are not available, so the interface size estimate rests on a thickness (80-95 nm) inferred from other figures.
- Sources were read as arXiv versions; published versions were not opened. Only the relevant parts of the longer ones were read or searched.
- Ref. 18 could not be accessed after an open-copy search. Refs. 15, 35, 37 and 38 were not opened.
- The journal version (doi:10.1002/aelm.70653) was not opened; it may differ from v3.
