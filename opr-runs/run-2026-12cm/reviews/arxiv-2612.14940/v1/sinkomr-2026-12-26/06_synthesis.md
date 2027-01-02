# Review of "Large-Area Interlayer Domain Formation in 3R-MoS2 by Gold-Assisted Exfoliation: Towards Scalable Moiré Engineering"

| | |
|---|---|
| Paper | arXiv:2612.14940v1 |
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

The paper reports that 3R-MoS2 bilayers and trilayers exfoliated onto Au often carry large networks of surface-potential domains, that these appear where the adjacent monolayer is more strongly coupled to Au, and that the contrast vanishes when the Au is etched away. These observations are well shown. The interpretation goes further than the experiments: no flake exfoliated without Au is compared, although micrometre domains in 3R-MoS2 exfoliated onto SiO2 are already reported [C-001]; the removal experiment cannot tell erased domains from hidden ones; and nothing measured supports a moiré component. The single most important gap is the missing non-Au control.

**In plain language.** The authors press a layered crystal onto gold, peel it, and find large patchworks in the remaining two- and three-atom-layer pieces. The patchworks are real and more common where the crystal sticks harder to the gold. It is not yet shown that the gold creates them, and the idea that they are "moiré" patterns is not backed by a measurement.

## 2. What the paper establishes

- Large few-layer regions with domain networks of order 100 µm in extent (A-02, A-04), in triangular, elongated and irregular forms (B-01).
- Sharp domains with discrete potential levels, two in the bilayer and three in the trilayer examples (B-02, B-03, B-05), consistent with stacking domains as the paper cautiously says (B-07). Line profiles and point bias spectroscopy agree.
- A weaker optical signature in the A1 Raman position (C-01). This review cross-correlated the published KPFM and Raman panels: r = 0.50 at the offset that aligns the flake edge. Because the streaks are quasi-periodic, other shifts reach 0.42 to 0.48, so the registration carries weight; mirrored and rotated controls give at most 0.17. The triangular pattern also shows in lateral force (B-08).
- A clean separation of the monolayer A1(H)/A1(L) ratio between five patterned and four pattern-free samples (D-01, D-02, D-03), a correlation and not yet a cause.
- Contrast is gone after Au removal and does not return on redeposition (E-02, E-03); the etch keeps monolayers and restores their luminescence (E-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Gold's causal role is not isolated (F-01, F-02)

All domain data are from flakes exfoliated onto Au. Liang et al. imaged bilayer and trilayer domains in 3R-MoS2 exfoliated onto SiO2/Si, with a high domain density in about 20% of flakes, and read them as slip during exfoliation [C-001]; pre-existing domain walls are also reported [C-009]. The paper cites the first for slip but offers no side-by-side comparison, so inheritance from the crystal and ordinary tape-induced slip are not excluded (F-01). The coupling correlation favours a role for Au, but Au surface condition, which affects coupling [C-003], is not controlled, and deposition method (evaporation or sputtering) is not reported per sample.

The removal experiment does not settle it (F-02). Loss of contrast follows etching, water at 70 °C and, for redeposition, transfer above 100 °C; domains could be erased by wall motion or merely screened or covered. The Discussion says loss of contrast does not imply loss of domains, but the Conclusions use it as support.

What would resolve it: the same crystal exfoliated in parallel onto Au and SiO2 or PDMS, with domain statistics; the wet and thermal steps applied with the Au left in place; a probe after removal that does not rely on electrostatic contrast.

#### I-2: The moiré reading has no measurement behind it (F-04, G-02)

The evidence for coexisting moiré reconstruction and sliding is the shape of the domains (Fig. 2; the insets are schematics). A moiré period is about a/sqrt(θ² + ε²), a = 0.316 nm. Domains of 1 µm need θ below about 0.018° and ε below about 0.03%. The bilayer E(L)/E(H) splitting in Fig. S7a (about 4 cm-1), if read as a layer strain difference [C-004] at 4.3 cm-1 per % [C-005], is about 1%, which would give a period near 35 nm. Micrometre triangles therefore imply layers that are locally matched, with isolated walls, which slip can produce without a moiré [C-001]. The strain figure takes the cited assignment of the two components to the bottom and upper layers [C-004]; either it does not describe the interface where the triangles sit, or they are not set by it. The 0.03% bound is geometry and does not depend on it. A moiré from exfoliation is not impossible: [C-001] occasionally saw one, of about 200 nm period, on SiO2 without Au, recognised by its periodicity. The paper claims only consistency, but nothing shown separates it from slip alone. The forward-looking statement on "extended moiré structures" (G-02) rests on this.

What would resolve it: a layer-resolved strain, diffraction or atomic-scale measurement in a triangular region.

## 4. Minor and cosmetic points

- E-05 (Unsupported): the sentence crediting Au-induced strain is not established, since etching, hot water and transfer change strain, doping and surface state together. The abstract and conclusions do not depend on it.
- A-01: "routinely" hundred-micrometre monolayers are not shown or counted.
- A-03: Fig. S2, cited for independently prepared samples, is one flake (that of Fig. S1); the fraction of samples with patterns is not given. The sentence also contains a corrupted word ("reprodevaporaucibly").
- B-04: the Fig. S3b maxima (-52.9 and 36.5 mV) are 89 mV apart, annotated as 80 mV.
- B-06: the bias parabolas measure local potential differences; they do not test persistence under applied bias.
- C-03: the A1 mode is the doping-sensitive one [C-002], and the A1(L) null is noise-limited, so doping is not argued against.
- D-04: one roughness image per group cannot exclude an Au surface difference [C-003].
- E-04: the shift on Ti fits strain release [C-005]; the A1 shift on new Au also needs doping.
- F-03: the redeposited flake does not show strong coupling, so clean static contact was not tested.
- F-05: the cited source gives only about 20% weakening of bilayer coupling, not "strongly" [C-004].
- The "freestanding-like" description of pattern-free spectra overlooks the remaining A1(L) shoulder.
- References [4] and [32] give 2026 where the record says 2025; [16] lacks a venue; [48] carries a correction notice (not opened).

## 6. References

Deep-dives: [39] supports its use, and also shows domains, and occasionally a natural moiré, without Au. [43] supports the use of the A1 splitting; its roughness and air-exposure dependence is not carried over. [47] supports strain in the bound layer but only modest bilayer decoupling. [49] supports the direction of a strain shift, not attribution of the whole A1 shift to strain. Also opened: [19] on triangular reconstructed networks [C-008], [37] on strain and domains in grown bilayers [C-007], [40] on domain walls [C-009].

## 7. Methods

Sound: relative KPFM contrast checked two ways; a natural comparison between patterned and unpatterned Au samples; a same-flake removal sequence. Gaps: no non-Au or sham control; no sample counts or classification rule; no uncertainties on potential steps; no strain-doping decomposition; KPFM environment and tip reference, Raman map settings, ratio definition and error bars unstated; no data statement.

## 8. What would settle the open questions

1. Parallel exfoliation onto Au and a non-metal from one crystal, with domain yield and density (I-1). This and item 2 are the smallest set for the Major findings.
2. Layer strain or twist in a triangular region (I-2).
3. Sham wet and thermal processing on intact Au; a structural probe after removal (I-1).
4. A sample table with deposition method, Au age, roughness and pattern yes/no.
5. A pixel-wise A1-E analysis.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: KPFM reveals a potential landscape on flat bilayers | established |
| A-04: patterned areas reach about 100 µm | established |
| B-01: triangular, elongated, irregular domains | established |
| B-02: discrete potential levels | established |
| C-01: A1 map follows the KPFM domains | established |
| D-03: domain formation correlates with Au coupling | established |
| E-02: contrast disappears on Au removal | established |
| E-03: no recovery on redeposition | established |
| F-01: gold-assisted exfoliation produces the domains | established in part |
| F-02: initial exfoliation conditions have a central role | established in part |
| F-04: moiré reconstruction and sliding coexist | established in part |
| G-02: route to scalable domain and moiré engineering | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Size of exfoliated regions | 1 | Partially Supported | Minor | Medium |
| A-02 | Potential landscape under flat topography | 2 | Supported | none | High |
| A-03 | Reproducibility across samples | 1 | Partially Supported | Minor | High |
| A-04 | Extent of the patterned area | 2 | Supported | none | High |
| B-01 | Three morphologies | 1 | Supported | none | High |
| B-02 | Discrete potential levels | 2 | Supported | none | High |
| B-03 | Layer dependence of the number of levels | 2 | Supported | none | High |
| B-04 | Size of the bilayer step | 1 | Partially Supported | Minor | High |
| B-05 | Trilayer step sizes | 1 | Supported | none | High |
| B-06 | Bias dependence | 1 | Partially Supported | Minor | Medium |
| B-07 | Interlayer origin | 2 | Supported | none | High |
| B-08 | Lateral-force contrast | 2 | Supported | none | Medium |
| C-01 | A1 map follows the KPFM domains | 2 | Supported | none | Medium |
| C-02 | No comparable correlation in other components | 1 | Supported | none | Medium |
| C-03 | Doping cannot fully account | 2 | Unsupported | Minor | High |
| D-01 | Spectral differences between groups | 2 | Supported | none | High |
| D-02 | Intensity ratio separates the groups | 2 | Supported | none | High |
| D-03 | Domain formation correlates with coupling | 2 | Supported | none | Medium |
| D-04 | Roughness excluded as cause | 2 | Partially Supported | Minor | Medium |
| D-05 | Bilayer spectra do not differ | 1 | Supported | none | Medium |
| E-01 | Etch preserves flakes and recovers PL | 1 | Supported | none | Medium |
| E-02 | Contrast disappears on Au removal | 2 | Supported | none | High |
| E-03 | No recovery on redeposition | 2 | Supported | none | High |
| E-04 | Peak shifts read as strain release | 2 | Partially Supported | Minor | Medium |
| E-05 | Strain role in pattern appearance | 2 | Unsupported | Minor | High |
| F-01 | Gold-assisted exfoliation produces the domains | 3 | Partially Supported | Major | Medium |
| F-02 | Central role of initial exfoliation conditions | 2 | Partially Supported | Major | Medium |
| F-03 | Static contact insufficient | 2 | Partially Supported | Minor | High |
| F-04 | Coexistence of moiré reconstruction and sliding | 2 | Partially Supported | Major | Medium |
| F-05 | Au weakens coupling to the adjacent layer | 1 | Partially Supported | Minor | High |
| F-06 | Shear-induced slip reported | 1 | Supported | none | High |
| G-01 | Unexplored question | 2 | Supported | none | Low |
| G-02 | Route to scalable domain and moiré engineering | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Liang, D. Yang, Y. Xiao, S. Chen, J. I. Dadap, J. Rottler, Z. Ye, Shear Strain-Induced Two-Dimensional Slip Avalanches in Rhombohedral MoS2, Nano Letters 23, 7228 (2023), doi:10.1021/acs.nanolett.3c01487 | full_text | confirmed |
| C-002 | B. Chakraborty, A. Bera, D. V. S. Muthu, S. Bhowmick, U. V. Waghmare, A. K. Sood, Symmetry-dependent phonon renormalization in monolayer MoS2 transistor, Phys. Rev. B 85, 161403 (2012), doi:10.1103/PhysRevB.85.161403 | full_text | confirmed |
| C-003 | M. Velický, A. Rodriguez, et al., Strain and Charge Doping Fingerprints of the Strong Interaction between Monolayer MoS2 and Gold, J. Phys. Chem. Lett. 11, 6112 (2020), doi:10.1021/acs.jpclett.0c01287 | full_text | confirmed |
| C-004 | J. Ziewer, A. Ghosh, et al., Strain-Induced Decoupling Drives Gold-Assisted Exfoliation of Large-Area Monolayer 2D Crystals, Advanced Materials 37, 2419184 (2025), doi:10.1002/adma.202419184 | full_text | confirmed |
| C-005 | A. Michail, J. A. Yang, et al., Biaxial Strain Transfer in Monolayer MoS2 and WSe2 Transistor Structures, ACS Appl. Mater. Interfaces 16, 49602 (2024), doi:10.1021/acsami.4c07216 | full_text | confirmed |
| C-006 | S. Deb, W. Cao, N. Raab, K. Watanabe, T. Taniguchi, M. Goldstein, L. Kronik, M. Urbakh, O. Hod, M. Ben Shalom, Cumulative polarization in conductive interfacial ferroelectrics, Nature 612, 465 (2022), doi:10.1038/s41586-022-05341-5 | full_text | confirmed |
| C-007 | S. C. Hong, J.-H. Baek, J. Kim, H. Lee, G.-H. Lee, Strain-Mediated Control of Domain Structures in 3R-MoS2 Bilayers Synthesized by Vapor-Liquid-Solid Growth in Chemical Vapor Deposition, ACS Nano 19, 30487 (2025), doi:10.1021/acsnano.5c11757 | full_text | confirmed |
| C-008 | A. Weston, Y. Zou, et al., Atomic reconstruction in twisted bilayers of transition metal dichalcogenides, Nature Nanotechnology 15, 592 (2020), doi:10.1038/s41565-020-0682-9 | full_text | confirmed |
| C-009 | D. Yang, J. Liang, J. Wu, et al., Non-volatile electrical polarization switching via domain wall release in 3R-MoS2 bilayer, Nature Communications 15, 1389 (2024), doi:10.1038/s41467-024-45709-x | full_text | confirmed |
| C-010 | A. Michail, N. Delikoukos, J. Parthenios, C. Galiotis, K. Papagelis, Optical detection of strain and doping inhomogeneities in single layer MoS2, Appl. Phys. Lett. 108, 173102 (2016), doi:10.1063/1.4948357 | full_text | confirmed |

## Appendix C: Limits of this review

- Sources C-001, C-002, C-003, C-004, C-006, C-008, C-009 and C-010 were read as arXiv preprints; published versions were not opened.
- The novelty check (G-01) was a short web search.
- The cross-correlation and all plot readings use the rasterized figures in the PDF, not the authors' data.
- The supplementary reference list was not checked; the correction notice on [48] was not opened.
- No raw data are available.
