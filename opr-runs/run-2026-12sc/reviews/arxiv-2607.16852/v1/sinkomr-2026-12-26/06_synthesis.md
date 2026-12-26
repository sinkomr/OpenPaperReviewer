# Review of "Marginal-Fermi-Liquid-like Behavior without Pseudogap in Infinite-Layer Nickelates"

| | |
|---|---|
| Paper | arXiv:2607.16852, v1 |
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

The paper reports low-energy ARPES on a superconducting La0.8Ca0.2NiO2 film and an undoped LaNiO2 film, and concludes that momentum-dependent, marginal-Fermi-liquid-like scattering occurs without a cuprate-like pseudogap. The observations largely hold: leading edges sit at the Fermi level within a few meV, and linewidths in the Ca-doped film grow roughly linearly with energy and faster away from the diagonal. The broader contrast with cuprates is weaker than written. The main reason is filling: on the paper's own phase diagram the superconducting film is at p ≈ 0.28, where hole-doped cuprates have no pseudogap either. The undoped film (p ≈ 0.09) is the informative case, and there a filled-in pseudogap on a large background has not been excluded. No finding is Critical.

**In plain language.** The authors looked for a "pseudogap", a partial loss of electron states that copper-based superconductors show above their transition temperature. They did not see its sharpest signature in two nickel-based films. For the superconducting film this is expected, because copper compounds filled to the same level lack it too. For the other film the test used could miss a blurred version.

## 2. What the paper establishes

- Leading-edge positions in La0.8Ca0.2NiO2 agree with E_F within a few meV at the measured momenta (C-03, C-04, C-06). A digitisation of Fig. 2d gives −2.2 to +2.2 meV.
- The α band reaches E_F in all cuts in both films, with finite weight there (C-02, D-04, D-06), and intensity differences between equivalent X points point to matrix elements (C-01).
- MDC-derived widths grow approximately linearly with binding energy, clearly so for the two momenta nearest the diagonal (B-01).
- LaNiO2 has weaker near-E_F weight relative to high binding energy than the Ca-doped film (D-03), and sits at p ≈ 0.09 by the cited Fermi-surface volume (D-01).
- A superconducting film with near-linear resistivity, transition at 7.8 K (A-02, A-03), and visible quantum-well states (A-08). Grounding and masked reduction are clearly described in outline.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The superconducting film is past the cuprate pseudogap range (G-02, G-01)

Fig. 5e places La0.8Ca0.2NiO2 at p ≈ 0.28. The source of that value states that this puts the d band in the over-doped, non-superconducting regime of the cuprates [C-001]. The cuprate pseudogap ends near p ≈ 0.19 [C-012], and the compilation in ref. 31 shows it falling to about 10 meV at 0.2, with a linear fit reaching zero near 0.23 [C-002]. The text nevertheless compares with cuprate gaps "near optimal doping" and at p ∼ 0.10 (p. 5) and concludes that superconducting nickelates do not require a cuprate-like pseudogap. That statement is literally true of this film, but filling alone explains it, so it does not isolate anything specific to nickelates or to a 3d9 platform (G-02). The authors could reply that the nickelate dome sits at higher filling than the cuprate one [C-001], so that optimal doping should be compared with optimal doping; the paper does not make that argument, and its own statement about hole doping treats filling as the relevant variable. The abstract's "can occur without" holds as a description of one film (G-01). Resolution: compare at matched filling, or measure a superconducting nickelate below p ≈ 0.19 if one exists.

![Phase diagram from the paper](figures/fig5e.png)

*What to look at: the La0.8Ca0.2NiO2 point near p = 0.28 and LaNiO2 near 0.09. From Fig. 5e of Fan et al., arXiv:2607.16852v1; cropped.*

#### I-2: The no-pseudogap test on the undoped film is not sensitive enough for the general conclusion (D-08, E-05, E-07, G-03)

LaNiO2 is the sample where a cuprate would have a large pseudogap. Its EDCs are a nearly linear background with a small step at E_F (Fig. 4c). Electrons scattered into a momentum-independent background would give a step at E_F whatever the band does. The antinodal EDC also loses weight below about 50 meV relative to the node (Fig. 5a), which is how a filled-in pseudogap can look. No background EDC, Fermi-function division, symmetrization or temperature series is shown. So a hard leading-edge gap of tens of meV in the dominant component is disfavoured (E-05), but "no pseudogap" (D-08), "no pseudogap regime in the doping range" (E-07, two compositions only) and "hole doping … is insufficient" (G-03) are stronger than that.

#### I-3: Back-bending is asserted, not tested (D-05, E-06)

The abstract cites the absence of back-bending. Pseudogap back-bending is read from EDC-peak dispersion in Fermi-divided spectra [C-005]. The paper offers MDC dispersion (Fig. 4d), which follows weight in momentum at each energy and does not turn back in that way, and raw intensity maps. No EDC dispersion is shown for either band.

#### I-4: "Marginal-Fermi-liquid-like" rests on linearity at one temperature (B-04)

Linear widths are consistent with a marginal Fermi liquid but do not identify one: there is no ω/T scaling or ReΣ, the offsets at E_F are 40–83 meV at 10 K, and the extraction procedure is in a note that was not available. The supported statement is that widths grow roughly linearly and faster toward (π, 0). The paper's "-like" hedge (p. 7) goes part of the way, but p. 6 and Fig. 5e drop it.

#### I-5: The spectral-weight anisotropy depends on unstated choices (F-01)

The direction is visible in LaNiO2. In La0.8Ca0.2NiO2 it is weak: integrating the digitised fit curves of Fig. 5b gives an antinode/node ratio of about 0.88 matched at −100 meV and 0.94 matched at −75 meV (±0.03, reviewer estimate). The normalization is not stated, the polar curves are smooth fourfold bands from one octant without errors, and matrix elements are strong in these data.

## 4. Minor and cosmetic points

- No cut reaches the stated 150 meV; fitted ranges are about 0.05–0.14 eV (B-02). The Fig. 2e axis says meV but is in eV.
- The text reverses the φ convention of Fig. 5c,d (F-02) and quotes 0.81 where the figure has 0.82; the two ratios could not be reproduced from Fig. 5a,b (F-03).
- k3 and k5 slopes coincide, so "monotonically" is too strong (B-03); attributing width to correlation needs other terms bounded (B-05).
- No energy resolution is given; the 2 meV limit borrows a rule of thumb from a different system [C-004] (E-04).
- Near optimal doping the preprint of ref. 31 gives a larger LSCO pseudogap than quoted [C-002] (E-02); exact Bi2201 and leading-edge values were not located (E-03, D-07).
- Earlier ARPES had resolved kinks [C-007] (A-09); the quasiparticle-peak priority claim rests on a weak nodal feature (A-06).
- The CDW statement cites a study of NdNiO2 only (G-04); charge-transfer energetics is offered without weighing filling (G-05); the Knight-shift link is unsupported and sits uneasily with the conclusion (G-08); the dome and marginal-Fermi-liquid regions of Fig. 5e are drawn without data (G-09).
- "Intrinsic" anisotropy in LaNiO2 has no disorder comparison (F-04); no cut along A–R is shown (C-05).
- Claims resting only on supplementary figures could not be judged (A-01, A-04, A-05, D-02).

## 6. References

- Ref. 29 is listed as Kivelson et al., Nature 492, 426; the titled work is by Shekhter et al., Nature 498, 75 [C-006].
- Ref. 42 gives a Phys. Rev. Lett. article number that belongs to a different paper; the titled work appeared in Matter [C-010, C-018].
- Ref. 34's printed title names Bi2Sr2CaCu2O8+δ; the work concerns Bi2Sr2−xLaxCuO6+δ (record title) [C-017].
- Refs. 13 and 36 carry publisher correction notices [C-019, C-020]; only their records were seen, so their content is unverified.
- Refs. 12, 26, 29, 42 and 47 support their use; refs. 8, 18, 30, 31, 32 and 36 support it in part.
- A transport preprint inferring a pseudogap-like underdoped regime in La1−xSrxNiO2 [C-016] is not discussed by the paper.

## 7. Methods

The leading-edge comparison is consistent across momenta but lacks a stated resolution, E_F reference, errors and line-shape controls. The self-energy shows error bars but its procedure is unavailable. The intensity analysis lacks normalization and uncertainties. The cuprate comparison is not at matched filling for the superconducting film. No methods section, replicate count or data statement is given.

## 8. What would settle the open questions

Smallest set for the Major findings:
1. Background-referenced, Fermi-divided or symmetrized EDCs at kF near (π, 0) in LaNiO2, with a temperature series (I-2, I-3).
2. EDC-peak dispersion through kF (I-3).
3. A statement of the comparison at matched filling, or a doping series reaching below p ≈ 0.19 (I-1).

Further: ω/T scaling and the extraction note (I-4); normalization, errors and second-geometry data for Fig. 5 (I-5); resolution, gold reference and replicate films.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: ImΣ approximately linear | established |
| B-04: momentum-dependent MFL-like scattering | established in part |
| C-03: leading edges at E_F (Ca film) | established |
| C-04: no gap above Tc (Ca film) | established |
| D-08: no pseudogap in LaNiO2 | established in part |
| E-07: no pseudogap regime in doping range | established in part |
| F-01: progressive suppression toward (π, 0) | established in part |
| G-01: MFL scattering without pseudogap | established in part |
| G-02: superconductivity does not require it | established in part |
| G-03: hole doping alone insufficient | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XRD of reduced films | 1 | Cannot Evaluate | Minor | High |
| A-02 | Transition temperature | 1 | Supported |  | High |
| A-03 | Near-linear resistivity | 1 | Supported |  | Medium |
| A-04 | Higher-quality sample | 1 | Cannot Evaluate | Minor | High |
| A-05 | Linewidth halved | 1 | Cannot Evaluate | Minor | High |
| A-06 | First well-defined quasiparticle peaks | 2 | Partially Supported | Minor | Medium |
| A-07 | β band weakly correlated | 1 | Supported |  | Medium |
| A-08 | Quantum-well states and film quality | 1 | Supported |  | Medium |
| A-09 | Earlier ARPES left the low-energy spectral function unresolved | 2 | Partially Supported | Minor | Medium |
| B-01 | ImΣ approximately linear | 2 | Supported |  | Medium |
| B-02 | 150 meV linear range | 1 | Partially Supported | Minor | High |
| B-03 | Offset and slope rise monotonically | 2 | Partially Supported | Minor | Medium |
| B-04 | Momentum-dependent marginal-Fermi-liquid-like scattering | 2 | Partially Supported | Major | Medium |
| B-05 | Stronger correlations toward (π, 0) | 2 | Partially Supported | Minor | Medium |
| C-01 | Matrix-element modulation | 1 | Supported |  | High |
| C-02 | Band crosses E_F in all cuts | 1 | Supported |  | High |
| C-03 | Leading edges stay at E_F | 2 | Supported |  | Medium |
| C-04 | No gap above Tc in La0.8Ca0.2NiO2 | 2 | Supported |  | Medium |
| C-05 | β crossings along Z–A and A–R | 1 | Partially Supported | Minor | Medium |
| C-06 | No detectable pseudogap in the β band | 2 | Supported |  | Low |
| D-01 | p ∼ 0.09 in the cuprate pseudogap range | 1 | Supported |  | High |
| D-02 | Little matrix-element suppression at (π, 0) | 1 | Cannot Evaluate | Minor | Medium |
| D-03 | Weaker near-E_F weight in LaNiO2 | 1 | Supported |  | High |
| D-04 | Band reaches E_F in LaNiO2 | 1 | Supported |  | Medium |
| D-05 | MDC dispersion versus back-bending | 2 | Unsupported | Major | Medium |
| D-06 | Finite weight in all EDCs | 1 | Supported |  | High |
| D-07 | Cuprate leading-edge gaps at similar doping | 1 | Partially Supported | Minor | Medium |
| D-08 | No pseudogap in LaNiO2 | 3 | Partially Supported | Major | Medium |
| E-01 | Continuous large pockets | 2 | Supported |  | Medium |
| E-02 | LSCO pseudogap values | 1 | Partially Supported | Minor | Medium |
| E-03 | Bi2201 pseudogap values | 1 | Partially Supported | Minor | Medium |
| E-04 | 2 meV detection limit | 2 | Unsupported | Minor | Medium |
| E-05 | Cuprate-sized gap would be resolved | 2 | Partially Supported | Major | Medium |
| E-06 | No back-bending in either band | 2 | Unsupported | Major | Medium |
| E-07 | No pseudogap regime in the doping range examined | 3 | Partially Supported | Major | Medium |
| F-01 | Progressive suppression toward (π, 0) | 2 | Partially Supported | Major | Medium |
| F-02 | Direction of the φ dependence | 1 | Contradicted | Cosmetic | High |
| F-03 | 0.71 versus 0.81 | 2 | Cannot Evaluate | Minor | Medium |
| F-04 | Enhanced anisotropy partly intrinsic | 2 | Unsupported | Minor | High |
| G-01 | MFL scattering without pseudogap | 2 | Partially Supported | Major | Medium |
| G-02 | Superconductivity without a cuprate-like pseudogap | 3 | Partially Supported | Major | Medium |
| G-03 | Hole doping alone is insufficient | 3 | Partially Supported | Major | Medium |
| G-04 | CDW not established | 1 | Partially Supported | Minor | Medium |
| G-05 | Charge-transfer energetics may explain it | 2 | Partially Supported | Minor | Medium |
| G-06 | Holes on Ni 3d | 1 | Supported |  | Medium |
| G-07 | Comparison with La1.77Sr0.23CuO4 | 1 | Supported |  | Medium |
| G-08 | Knight-shift interpretation | 2 | Unsupported | Minor | Medium |
| G-09 | Phase diagram | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ding et al. 2024 | full_text | confirmed |
| C-002 | Yoshida et al. 2016 | full_text | corrected |
| C-003 | Kondo et al. 2009 | full_text | corrected |
| C-004 | Zhang et al. 2012 | full_text | confirmed |
| C-005 | Hashimoto et al. 2010 | full_text | confirmed |
| C-006 | Shekhter et al. 2013 | full_text | confirmed |
| C-007 | Sun et al. 2025 | full_text | confirmed |
| C-008 | Zhao et al. 2021 | full_text | confirmed |
| C-009 | Parzyck et al. 2024 | full_text | confirmed |
| C-010 | Chen et al. 2022 | full_text | confirmed |
| C-011 | Chang et al. 2013 | abstract | corrected |
| C-012 | Vishik et al. 2012 | full_text | confirmed |
| C-013 | Damascelli et al. 2003 | full_text | confirmed |
| C-014 | Norman et al. 1998 | full_text | confirmed |
| C-015 | Peng and Jiang 2025 | abstract | confirmed |
| C-016 | Iorio-Duval et al. 2025 (preprint) | abstract | confirmed |
| C-017 | Comin et al. 2014 | abstract | confirmed |
| C-018 | Krieger et al. 2022 | abstract | confirmed |
| C-019 | Hepting et al. 2020, publisher correction | metadata | unverified |
| C-020 | Parzyck et al. 2024, publisher correction | metadata | unverified |
| C-021 | Varma et al. 1989 | metadata | unverified |
| C-022 | Li et al. 2025 (preprint of ref. 17) | abstract | confirmed |
| C-023 | Saykin et al. (preprint of ref. 46) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material (Figs. S1–S8, Note III) was available; arXiv lists no ancillary files and no published version was found.
- Sources were read as arXiv versions, not the published ones; C-011, C-015 to C-018 and C-022 at abstract level; C-019 to C-021 and C-023 by record only. Passages of the long reviews and compilations were searched, not read in full. Core-card methodological sources were not opened.
- Digitised values come from the PDF figures and carry reading uncertainty; no raw data were available.
- References not on the reading list were checked for their record only.
