# Review of "Enhanced Superconductivity in Multilayer FeSe Films by Simplified Molecular Beam Epitaxy"

| | |
|---|---|
| Paper | arXiv:2608.24710v1 (Supporting Information included) |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that 14 unit cell FeSe films on SrTiO3, grown by MBE at 450 °C with a Se/Fe flux ratio of 2.5 and capped with FeTe (one also with a-Te), reach zero resistance at about 18-20 K without wet-chemical substrate etching or UHV post-annealing. That core result is shown and survives this review. Two sets of statements around it do not stand as written. The substrates did receive a 980 °C air anneal and a 2 h, 600 °C UHV anneal, although p. 5 says no pre-growth preparation is required. The comparison with pressure results and the priority statement conflict with sources opened for this review. Smaller problems, which change no conclusion, include a factor of two in sheet resistance between the panels of Fig. 4 and a composition analysis that cannot be checked. The most important reason for narrowing the headline is the first: the protocol is simpler than usual, not free of substrate preparation.

**In plain language.** The authors made thin films of a superconductor in a simpler way than usual, and the films do superconduct at about 20 degrees above absolute zero. The recipe still includes heating the substrate to high temperature before growth. The films are not "well above" the best values obtained by squeezing the same material, and an earlier study had already made similar thick films without the final heating step.

## 2. What the paper establishes

- Capped 14 UC films reach zero resistance well above bulk FeSe's 8 K, and the transition moves down with perpendicular field (F-01, F-04, F-06).
- Film morphology depends strongly on growth temperature and flux ratio; the AFM series with tabulated roughness and XRD widths is a clear, useful data set (B-01, B-03). RHEED stays streaky even for separated islands (B-07), a practical warning for growers.
- STEM shows layered, ordered heterostructures (E-02); termination of the substrate was measured by friction-force microscopy (A-03).
- The protocol needs no tuning of the surface termination by etching and no post-anneal (G-06).
- Tc is comparable to, or lower than, published annealed multilayer films, as the paper says (F-05); sample 2 behaves better than sample 1 (F-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Substrate preparation is understated (A-02, G-01, G-03)

The SI (p. 21-22) lists solvent cleaning, a 980 °C air anneal, 1 h at 120 °C and 2 h at 600 °C in UHV before growth, and calls a clean, terraced surface crucial. p. 5 says the approach "does not require either pre-growth substrate preparation or post-growth UHV annealing"; the first half is contradicted by the SI. What is shown is narrower: no wet-chemical termination etch and no UHV post-anneal. So the abstract's simplified protocol (G-01) and the statement that all three believed requirements are circumvented (G-03) hold only in part: the in situ thermal step listed among those requirements on p. 4 was performed. No film without the high-temperature anneals shows that they can be dropped. The studies in [C-002] and [C-003] use chemically treated substrates followed by a 600 °C UHV step, and [C-004] a wet etch; an air anneal plus a water rinse and a 2 h vacuum hold at 500 °C appears in PLD work [C-008]. To resolve: growths with the 980 °C and 600 °C steps omitted, carried to transport.

#### I-2: Comparisons with prior work overstate the advance (F-09, F-10)

The paper says its Tc is "well above the reported maximum values attained through pressure and Te-doping[42-46]". Its reference [46] reports zero resistance at 21 K (about 3.5 GPa) and an onset of 37 K (4.15 GPa) [C-006], against 18-20 K stated here (about 23 K read from Fig. 4c for sample 2) and a transition starting below 30 K. It also says the study is the first to observe superconductivity above 8 K in FeSe thicker than 2 UC by growth conditions alone. A preprint not cited in the paper reports PLD FeSe/SrTiO3 films of 7-25 nm, not annealed after growth, with zero resistance at 13-19 K [C-008]. Te doping by itself is lower (about 13 K in polycrystals [C-010]). To resolve: restate the comparison with like criteria and limit priority to what a survey supports.

## 4. Minor and cosmetic points

- B-02 (Minor): The film is continuous with terraces, but 1.43 nm rms is several FeSe layers.
- B-04 (Minor): The data are not shown.
- B-05 (Minor): The time dependence that the attribution rests on is not shown.
- B-06 (Minor): Roughness is monotonic, but local slopes differ by a factor of five, so not nearly linear.
- B-08 (Minor): (450 °C, 2.5) gives the smoothest of eight films but lies at a corner of the grid, and transport was measured only there, so it is the best of those tested rather than a shown optimum.
- B-09 (Minor): AFM and XRD guided the choice; RHEED is found insensitive and STEM was done only after it.
- C-01 (Minor): Only the two extreme films are fitted, with no residuals or goodness of fit.
- C-02 (Minor): A priority statement that a short search can neither confirm nor refute.
- C-03 (Minor): The check works for the smoothest film only, within the Scherrer constant, not for the films generally.
- C-04 (Minor): Constant out-of-plane peak positions do not by themselves rule out in-plane strain.
- D-01 (Minor): Se content rests on a model in [56], which could not be opened [C-009], with no independent composition measurement.
- D-02 (Minor): Follows from the table, whose conversion cannot be checked.
- D-03 (Minor): p. 10 calls x = 1.00±0.04 in β-Fe2-xSex "slightly Fe-rich"; x = 1.00 is 1:1, and bulk superconductivity changes between Fe1.01Se and Fe1.03Se [C-007], finer than this uncertainty.
- E-01 (Minor): A plausible measured value, but the density is a one-band Hall number with no uncertainty and no stated literature range.
- E-03 (Cosmetic): The same page and the Fig. 3 caption give 12 nm.
- E-04 (Minor): No structural damage is seen below the a-Te, but the oxygen map is not empty there.
- E-05 (Minor): The FeSe value limits bulk Te uptake; ±0.4 Å on FeTe and no in-plane data cannot exclude interface mixing.
- F-02 (Minor): At 40 K, read from a 600 dpi crop, sample 1 shows 15±1 Ω/□ in Fig. 4a and 30±1 in Fig. 4b; sample 2 shows 12±1 in 4a and 25±1 in 4c, although the caption calls these the same measurement.
- F-03 (Minor): At 300 K panel a gives about 30 Ω/□, against 929 Ω/□ for an uncapped film grown the same way (p. 11), and it is well below what [C-002] plots for thicker films at 80 K. The transition temperatures are unaffected, but the absolute resistances should not be used until the configurations and conversion are given.
- F-07 (Minor): Field broadening fits vortex motion, but a two-step shape seen in one sample points as much to two superconducting parts.
- G-02 (Minor): Two films, with different caps, is a small basis for reproducibility.
- G-05 (Minor): Nothing here measures charge transfer or phonon coupling.
- Fig. 2b's legend says "(390, 24)" where Table 1 and Fig. 1 have (330, 24).

![Fig. 4 of the paper, all three panels](figures/fig4_panels.png)

*What to look at: compare the value at 40 K in panel (a) with the same sample in (b) and (c). From Fig. 4 of Hilse et al., arXiv:2608.24710v1; cropped from the page and resized.*

## 6. References

[20], [22], [24], [31] support their use. [1] and [63] support in part. [41] supports sensitivity to stoichiometry, not an annealing recipe. [46] contradicts the pressure comparison it is cited in; [45] (onset 27 K, zero resistance 13.5 K at 1.48 GPa) is not above this paper on like criteria but does not carry "well above". [56] could not be read. No retraction or correction was reported for the 62 records that matched.

## 7. Methods

Flux calibration, temperature measurement and the tabulated roughness and widths are reported well. The gaps are the substrate steps missing from the main text, one growth per condition, no in-plane XRD or independent composition, unstated transport configurations and Tc criterion, and no FeTe-only control. FeTe can superconduct when oxygenated [C-012], and Te can substitute into FeSe [C-010]; the values seen here for these routes (a downturn near 3 K in air-exposed FeTe, about 13 K in mixed polycrystals) are below 20 K, so the FeSe layer remains the likelier origin. The data link could not be tried from this session.

## 8. What would settle the open questions

1. Growths without the high-temperature substrate anneals, carried to transport (I-1).
2. A like-for-like comparison with pressure and unannealed-film results (I-2).
3. Raw transport data and the Rs conversion for both samples (F-02, F-03).
4. An FeTe/a-Te control on the same substrate preparation.
5. Independent composition measurement and transport at other growth conditions.

No Critical finding exists, so there is no minimal Critical set.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: simplified protocol without careful pre-treatment or UHV anneal, enhanced Tc | established in part |
| F-01: capped 14 UC films reach Tc,0 ~ 20 K | established |
| F-04: 18 K and 20 K | established |
| G-06: no fine-tuning of termination or annealing needed | established |
| B-03: morphology depends strongly on T and flux ratio | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Substrate recipes are hard to reproduce | 1 | Supported | none | High |
| A-02 | No pre-growth substrate preparation required | 2 | Contradicted | Major | High |
| A-03 | Substrates have mixed termination | 1 | Supported | none | Medium |
| A-04 | No post-growth treatment | 1 | Supported | none | Medium |
| B-01 | Phase-pure β-FeSe in all films | 1 | Supported | none | High |
| B-02 | Smoothest film is atomically smooth | 1 | Partially Supported | Minor | Medium |
| B-03 | Morphology depends strongly on T and flux ratio | 1 | Supported | none | High |
| B-04 | Lower flux ratios give elemental Fe | 1 | Cannot Evaluate | Minor | High |
| B-05 | Surface particles are oxidation | 1 | Unsupported | Minor | Medium |
| B-06 | Scaling of roughness with T and flux ratio | 1 | Partially Supported | Minor | High |
| B-07 | RHEED is insensitive to the island morphology | 1 | Supported | none | High |
| B-08 | Optimal growth conditions identified | 2 | Partially Supported | Minor | High |
| B-09 | Optimisation guided by four techniques | 1 | Partially Supported | Minor | High |
| C-01 | XRD line shape changes with roughness | 2 | Partially Supported | Minor | Medium |
| C-02 | First report of the line-shape transition | 2 | Cannot Evaluate | Minor | Low |
| C-03 | No significant non-uniform strain | 1 | Partially Supported | Minor | High |
| C-04 | No uniform epitaxial strain | 1 | Partially Supported | Minor | Medium |
| D-01 | Se content from the intensity ratio | 2 | Cannot Evaluate | Minor | Medium |
| D-02 | Excess Se at 330 °C | 2 | Cannot Evaluate | Minor | Medium |
| D-03 | Optimised film is slightly Fe-rich | 2 | Unsupported | Minor | High |
| E-01 | Room-temperature sheet resistance and hole density | 1 | Partially Supported | Minor | Medium |
| E-02 | Layered, uniform heterostructures at nominal thickness | 1 | Supported | none | High |
| E-03 | a-Te thickness | 1 | Contradicted | Cosmetic | High |
| E-04 | a-Te keeps oxidation out | 1 | Partially Supported | Minor | Medium |
| E-05 | No strain or Te doping from lattice parameters | 2 | Partially Supported | Minor | Medium |
| F-01 | Capped 14 UC films reach zero resistance near 20 K | 2 | Supported | none | Medium |
| F-02 | Field panels are the same measurement as panel a | 1 | Contradicted | Minor | High |
| F-03 | Low room-temperature resistance and metallic cooling | 1 | Partially Supported | Minor | High |
| F-04 | Zero resistance at 18 K and 20 K | 2 | Supported | none | Medium |
| F-05 | Comparison with annealed films of similar thickness | 2 | Supported | none | Medium |
| F-06 | Onset unchanged by field, Tc suppressed | 1 | Supported | none | High |
| F-07 | Field behaviour indicates vortex motion | 2 | Partially Supported | Minor | Medium |
| F-08 | Sample 2 is better than sample 1 | 1 | Supported | none | High |
| F-09 | Tc well above pressure and Te-doping maxima | 2 | Contradicted | Major | High |
| F-10 | First above 8 K by growth conditions alone | 3 | Contradicted | Major | High |
| G-01 | Simplified protocol with enhanced Tc | 2 | Partially Supported | Major | High |
| G-02 | Protocol is reproducible | 2 | Partially Supported | Minor | High |
| G-03 | All three believed requirements circumvented | 2 | Partially Supported | Major | High |
| G-04 | General belief that elaborate steps are essential | 1 | Supported | none | Medium |
| G-05 | Charge and electron-phonon coupling likely responsible | 2 | Unsupported | Minor | Medium |
| G-06 | No fine-tuning of termination or annealing needed | 2 | Supported | none | Medium |
| G-07 | Value of in situ growth control | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F.-C. Hsu et al., Superconductivity in the PbO-type structure α-FeSe, PNAS 105, 14262 (2008) | full_text | confirmed |
| C-002 | Q. Wang et al., Thickness dependence of superconductivity and superconductor-insulator transition in ultrathin FeSe films on SrTiO3 (001) substrate, 2D Materials 2, 044012 (2015) | full_text | confirmed |
| C-003 | W. Zhao et al., Direct imaging of electron transfer and its influence on superconducting pairing at FeSe/SrTiO3 interface, Science Advances 4, eaao2682 (2018) | full_text | confirmed |
| C-004 | Y. Li et al., Capping layer influence and isotropic in-plane upper critical field of the superconductivity at the FeSe/SrTiO3 interface, Phys. Rev. Materials 5, 034802 (2021) | full_text | confirmed |
| C-005 | Y. Mizuguchi et al., Superconductivity at 27 K in tetragonal FeSe under high pressure, Appl. Phys. Lett. 93, 152505 (2008) | full_text | confirmed |
| C-006 | S. Masaki et al., Precise pressure dependence of the superconducting transition temperature of FeSe, J. Phys. Soc. Jpn. 78, 063704 (2009) | full_text | confirmed |
| C-007 | T. M. McQueen et al., Extreme sensitivity of superconductivity to stoichiometry in Fe1+δSe, Phys. Rev. B 79, 014522 (2009) | full_text | confirmed |
| C-008 | T. Kobayashi, H. Ogawa, F. Nabeshima, A. Maeda, Interface superconductivity in FeSe thin films on SrTiO3 grown by the PLD technique, arXiv:2203.04534 (2022) | full_text | confirmed |
| C-009 | M. Hilse et al., Phase and stoichiometry control in superconducting FeSe layers on SrTiO3, J. Mater. Sci. 59, 2035 (2024) | metadata | unverified |
| C-010 | R. W. Gómez et al., Effects of substituting Se with Te in the FeSe compound, J. Supercond. Nov. Magn. 23, 551 (2010) | full_text | confirmed |
| C-011 | H. Ding et al., High-temperature superconductivity in single-unit-cell FeSe films on anatase TiO2 (001), Phys. Rev. Lett. 117, 067001 (2016) | full_text | confirmed |
| C-012 | W. Ren et al., Oxygen adsorption induced superconductivity in ultrathin FeTe film on SrTiO3(001), arXiv:2110.06417 (2021) | full_text | confirmed |

## Appendix C: Limits of this review

- [56] was not read (publisher returned HTTP 503; no open copy found), so the composition method and its ratio window are unchecked.
- Sources read on arXiv were read as preprints; published versions were not opened. [42]-[44] were not opened. The pressure finding rests on the arXiv version of [46].
- [C-008] was read as a preprint; a published version was not sought. The literature search for priority was short.
- The data link could not be opened from this session; raw data were not examined.
- Plot values were read by eye from raster figures, about ±1 Ω/□ and ±1 K.
- Phase 7 was run by a separate agent of the same model.
- [34], [39], [53] and [64] were not record-checked.
