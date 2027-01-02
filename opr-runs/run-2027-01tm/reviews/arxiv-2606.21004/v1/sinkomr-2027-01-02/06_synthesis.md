# Review of "Electrically Programmable Correlated Topology and Magnetism in a Moiré Trilayer"

| | |
|---|---|
| Paper | arXiv:2606.21004v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports optical measurements on alternating twisted trilayer MoTe2 in which a displacement field switches between a triangular-lattice regime and a honeycomb-like regime with Chern states. The central picture holds: a non-dispersing gap at v = -1 at zero field, a dispersing C = -1 state at large field, ferromagnetism only on the over-doped side, and spin-polaron-like magnetization plateaus. Several narrower statements go further than the data shown. The collinear antiferromagnet at v = -2/3 is not observed; the "single energy scale" rests on an overlay whose Tc axis does not start at zero; and the data single out no particular exchange mechanism. The most important reason for caution is that these finer assignments are carried by schematics, normalizations or elimination of one alternative more than by direct evidence.

**In plain language.** Researchers stacked three atom-thin layers with a small twist and used a voltage to change how electrons arrange and magnetize, reading this out with light. The main switching effect is convincingly shown. Some finer claims about exactly which kinds of magnetic and quantum states occur, and why, are not yet demonstrated.

## 2. What the paper establishes

- A tunable trilayer platform with two distinct regimes in one device (G-01, A-02, A-03).
- A trivial correlated insulator at v = -1 and D = 0 (C-05) and a C = -1 Chern insulator at large D (C-02), with a -2/3 fractional state supported by a weaker feature (C-03) an interruption of the v = -1 gap between them (D-01), and non-dispersing field-induced features at -2/3 and -1/2 at D = 0 (C-06).
- A ferromagnetic phase diagram reproduced in a second device (B-01), Curie temperatures comparable to bilayers (B-04, B-05), and ferromagnetism beyond v = -1 with a dome (E-01, E-02), with holes going largely to outer layers (E-07, E-09).
- A near-zero Curie-Weiss temperature at v = -1 (E-05; refit 0.1 ± 0.2 K), antiferromagnetic exchange at -2/3 (F-07), and two-step magnetization near -1 on the hole-underdoped side consistent with spin polarons (F-01, F-04, F-05).
- Landau-level features at high field below the critical D (D-02).

Methods done well: layer-selective exciton spectroscopy to locate doped carriers, a parameter-free spin-3/2 test of the plateau, and a second device for the magnetic map.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The overlap in Fig. 3e and the single energy scale (E-03, E-04)

The Tc axis of Fig. 3e puts the bottom of the plot near 1.7 K, just above the base temperature, so Tc - 1.7 K, not Tc, is overlaid on the other three signals. At v = -1.1, Tc is about 0.77 of its maximum, while saturated RMCD, ΔRMCD and coercive field are about 0.6, 0.4 and 0.4 of theirs. The coercive field also has a different width and a shoulder. All four come from RMCD on one device. What remains: all four are domes peaking near v = -1.2. A scaling collapse of the loops would test a single energy scale.

![Fig. 3e of the paper, showing the offset Tc axis](figures/fig3e_tc_axis.png)

*Look at the right-hand Tc axis: its floor is not 0 K. From Fig. 3e of Beach et al., arXiv:2606.21004v1; cropped and downscaled.*

#### I-2: Double exchange is not singled out (E-08)

Holes entering outer layers argues against single-band Nagaoka ferromagnetism [C-006], but RKKY or Kondo-type coupling, a Stoner instability of outer-layer bands and mixed-layer bands are not excluded, and no exchange is calculated. What remains: ferromagnetism on doping, with carriers mainly outside the moment layer.

#### I-3: Collinear antiferromagnet at v = -2/3 (F-08)

The argument needs a honeycomb charge order at zero field, but the paper sees no incompressible state at -2/3 at D = 0 and zero field. Susceptibility down to 1.6 K shows no transition and cannot fix spin directions. The reference cited (37) does not report collinear order; it reports spin polarons in a triangular MoTe2/WSe2 lattice [C-002]. What remains: antiferromagnetic exchange (F-07).

## 4. Minor and cosmetic points

- B-03 (Minor): the text's coercive fields of ~100 mT and ~20 mT; the inset loops cross zero near 70 mT and 13 mT.
- B-06 (Minor): the asymmetry of the loop against D is modest; data stop at -0.15 V/nm.
- C-04 (Minor): the -3/5 state appears as a weak shoulder that follows the drawn line, with no minimum; line cuts of the source data are needed.
- D-03 (Minor): Landau levels below the critical field do not by themselves show band closure.
- E-06 (Minor): 120 degree order at v = -1 is an expectation, not a measurement.
- F-03 (Minor): the plateau ratio follows the formula within about 0.08, with deviations of several error bars.
- F-06 (Minor): the plotted points give θ = -4.7 ± 1.1 K, not -2.5 K (caption: -2 K).
- A-04 (Cosmetic): ED Fig. 4 is labelled C = 1; the text says -1.
- F-02 (Cosmetic): "non-monotonic" describes a monotonic two-step curve.
- Citations: the sentence on MoTe2/WSe2 spin polarons cites refs 35 and 36, a theory paper and a WSe2 study; the MoTe2/WSe2 experiment is ref 37, cited for the next topic. "Extended Data Fig. 6b" should be 7b; the Tc summary is Fig. 3e, not 3d; Tc maximum is 3.5 K in the text and 3.8 K in captions.

## 6. References

Supports: 19, 20, 31, 39. Supports in part: 35 (theory, not an observation), 36 (spin polarons in a different system), 38 (WSe2). Does not support: 37 for a collinear antiferromagnet, though it does support the spin-polaron discussion. All were read as arXiv versions.

## 7. Methods

RMCD hysteresis and the optical sensing of the main gaps are sound. Gaps: undefined coercive field and Tc criteria; no uncertainties on most quantities; a Fig. 4d fit that cannot be reproduced; weak states identified by overlaid lines; calibrations of twist, filling and D not described; Chern and polaron results from one device; source data not attached to the arXiv version.

## 8. What would settle the open questions

1. Fig. 3e replotted with zero-based axes, and a scaling test of the loops (I-1).
2. Estimates of interlayer exchange and layer-resolved magnetization (I-2).
3. A zero-field charge gap at -2/3 and an order-sensitive spin probe (I-3).
4. Source-data line cuts or derivative maps for Fig. 2c,e (C-04, C-06).
5. Fit procedure and uncertainties for the Curie-Weiss temperatures; definition of coercive field.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Triangular lattice at low field | established |
| A-03: Honeycomb flat Chern band at large D | established |
| C-02: Integer Chern insulator | established |
| C-03: Fractional Chern state at -2/3 | established |
| C-05: Trivial correlated insulator at D = 0 | established |
| D-01: Gap closure and reopening | established |
| D-02: Landau levels below the critical field | established |
| E-01: Ferromagnetism only on the over-doped side | established |
| E-08: Double-exchange-like mechanism | established in part |
| F-05: Signatures of spin polarons | established |
| F-07: Antiferromagnetic interactions at -2/3 | established |
| G-01: One tunable platform | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Twist angle of the device | 1 | Supported | none | Medium |
| A-02 | Triangular lattice at low field | 2 | Supported | none | Medium |
| A-03 | Honeycomb flat Chern band at large D | 2 | Supported | none | Medium |
| A-04 | Calculated topological transition | 1 | Partially Supported | Cosmetic | High |
| B-01 | Tunable ferromagnetic phase diagram | 1 | Supported | none | High |
| B-02 | Enhanced coercivity at v = -1 and -2/3 | 1 | Supported | none | High |
| B-03 | Values of the coercive fields | 1 | Contradicted | Minor | Medium |
| B-04 | Curie temperatures | 1 | Supported | none | High |
| B-05 | Comparison with bilayers | 1 | Supported | none | High |
| B-06 | Asymmetric evolution of the loop with D | 2 | Partially Supported | Minor | Medium |
| C-01 | Incompressible states at large D | 1 | Supported | none | Medium |
| C-02 | Integer Chern insulator | 2 | Supported | none | High |
| C-03 | Fractional Chern state at -2/3 | 2 | Supported | none | Medium |
| C-04 | Fractional Chern state at -3/5 | 2 | Partially Supported | Minor | Medium |
| C-05 | Trivial correlated insulator at D = 0 | 2 | Supported | none | High |
| C-06 | Field-induced states at -2/3 and -1/2 | 2 | Supported | none | Medium |
| D-01 | Gap closure and reopening | 2 | Supported | none | Medium |
| D-02 | Landau levels below the critical field | 2 | Supported | none | Medium |
| D-03 | Fermi surface as evidence for band closure | 2 | Unsupported | Minor | Medium |
| E-01 | Ferromagnetism only on the over-doped side | 2 | Supported | none | Medium |
| E-02 | Dome in coercive field and Curie temperature | 1 | Supported | none | High |
| E-03 | Four observables with the same dependence | 2 | Partially Supported | Major | High |
| E-04 | A single energy scale | 2 | Unsupported | Major | Medium |
| E-05 | Weak exchange at v = -1 | 2 | Supported | none | High |
| E-06 | 120 degree order at v = -1 | 2 | Unsupported | Minor | Medium |
| E-07 | Added holes in the outer layers | 2 | Supported | none | Medium |
| E-08 | Double-exchange-like mechanism | 2 | Partially Supported | Major | Medium |
| E-09 | Layer-selective charge-transfer insulator | 2 | Supported | none | Medium |
| F-01 | Distinct field responses below v = -1 | 1 | Supported | none | High |
| F-02 | Shape of the field sweeps | 1 | Partially Supported | Cosmetic | High |
| F-03 | Plateau ratio against the spin-3/2 formula | 2 | Partially Supported | Minor | High |
| F-04 | Temperature dependence of the plateau | 1 | Supported | none | High |
| F-05 | Signatures of spin polarons | 2 | Supported | none | Medium |
| F-06 | Curie-Weiss temperature at -2/3 | 2 | Partially Supported | Minor | High |
| F-07 | Antiferromagnetic interactions at -2/3 | 2 | Supported | none | Medium |
| F-08 | Collinear antiferromagnet on a honeycomb | 2 | Unsupported | Major | High |
| G-01 | One tunable platform | 2 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cai et al., Signatures of fractional quantum anomalous Hall states in twisted MoTe2, Nature 622, 63-68 (2023) | full_text | confirmed |
| C-002 | Tao et al., Observation of spin polarons in a frustrated moiré Hubbard system, Nature Physics 20, 783-787 (2024) | full_text | confirmed |
| C-003 | Foutty et al., Tunable spin and valley excitations of correlated insulators in Γ-valley moiré bands, Nature Materials 22, 731-736 (2023) | full_text | confirmed |
| C-004 | Davydova, Zhang, Fu, Itinerant spin polaron and metallic ferromagnetism in semiconductor moiré superlattices, Physical Review B 107, 224420 (2023) | full_text | confirmed |
| C-005 | Anderson et al., Programming correlated magnetic states with gate-controlled moiré geometry, Science 381, 325-330 (2023) | full_text | confirmed |
| C-006 | Ciorciaro et al., Kinetic magnetism in triangular moiré materials, Nature 623, 509-513 (2023) | full_text | confirmed |
| C-007 | Nakatsuji, Kawakami, Tateishi, Kato, Koshino, Moiré Band Engineering in Twisted Trilayer WSe2, Preprint (2025) | full_text | confirmed |
| C-008 | Liang, Ding, Wu, Zhao, Gao, Moiré flat bands in alternating twisted MoTe2 multilayer, Preprint (2024) | full_text | confirmed |

## Appendix C: Limits of this review

- No source data: numbers were read from, or recovered by pixel analysis of, the embedded figure images. Colour-map line cuts (C-03, C-04, C-06), where the weak features at -3/5 and -1/2 are a few colour levels deep, and dot positions (E-05, F-06) carry that uncertainty.
- All outside sources were read as arXiv versions; published versions were not opened. Refs 23-28 and other background references were not opened, and most background records were not checked.
- The MoTe2 lattice constant used for the slope check is recalled, not sourced.
- The DFT and machine-learned force-field calculations were not reproduced.
