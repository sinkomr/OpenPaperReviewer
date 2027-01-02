# Review of "Antiferroelectric Fluids with Hierarchical Polar Organization"

| | |
|---|---|
| Paper | arXiv:2611.31959v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-30 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies a polar homologous series with terminal chains of 1 to 20 carbons and reports antiferroelectric (AFE) phases up to n = 17, three cooling sequences, two 2D columnar lattices and a model of finite polar column segments. The phase behaviour, the rectangular lattice of n = 9-15 (5 reflections, 2 parameters) and AFE current switching in 12, 13 and 16 are established. The oblique type for 16 holds, although its cell is nearly right-angled and the paper does not say why a rectangular description fails. The main gap is the column-segment model: the molecular dynamics (MD) is built with the columns, their polarity and the box shape already in place, so it shows that the model can persist, not that the material adopts it.

**In plain language.** These liquids are made of rod-shaped molecules with a strong electric dipole. The X-ray and electrical data show that with longer tails they arrange into regular stripes or columns whose polarities cancel. The computer simulation was given the proposed arrangement at the start, so it cannot confirm it on its own.

## 2. What the paper establishes

- A broad phase map for n = 1-20 with DSC, XRD, microscopy and dielectric data (A-04, A-05, A-06, B-08).
- Split four-spot scattering in the nematic phases, read as tilted short-range layering, with a lateral 4.7 nm modulation in 7-012-CN (B-01, B-03, B-05, B-09).
- A reentrant N-SmAd-N sequence in 13-012-CN and dielectric evidence for correlated dipoles (C-02, C-03).
- A rectangular 2D lattice for n = 9-15, reproduced by two parameters for five reflections (C-04).
- An oblique lattice for 16: the cell is nearly right-angled, but the meridional reflection lies 24° from its axes and has no mirror partner, which rectangular symmetry would require (D-01; the reviewer's argument).
- AFE switching with current peaks on rising and falling voltage for 12, 13 and 16-012-CN (C-05, D-04).
- A discontinuous drop of the offset parameter at 2D ordering in 12-012-CN, with tilted correlations persisting (C-01, F-03).
- Long-range 2D order in 16 and 17, with 16 and 17 miscible (D-03, D-06).
- The paper states several limits itself: column dimensions are not measured, molecular numbers are model inputs, and local tilt in 16 is not measured by XRD (D-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: XRD plus MD does not yet support the column-segment model as stated (F-01)

XRD gives lattice spacings and, in 12, a diffuse tilted signal; no intensity or density-map analysis is made. In the MD, eight columns with chosen polarity are built into a periodic box (β = 66° for 16-012-CN), and the molecule number is chosen because it reproduces the measured a and b (SI Note 4, Table 11). Density, relaxed box angle and simulated diffraction are not reported. That two starting tilts in the same box end up similar (E-01, E-03) is a useful check within that box. A layer-modulated AFE smectic, as described for related compounds [C-001] [C-002], gives the same kind of 2D reflections.

The paper says molecular populations are model inputs and column dimensions unmeasured. The abstract and conclusion still say XRD and MD "support" the model, so the finding stays Major.

*What would resolve it:* MD with a fully flexible cell from unmodulated starts; comparison of simulated and measured intensities; an electron-density reconstruction.

## 4. Minor and cosmetic points

- B-06: the sign of δ (−1 to −4 %) has no uncertainty; 1° in β changes L_app by about 1.5 % at β = 40°.
- D-02: for 17 the one spare reflection, (31̄), misses by 4.1-5.0 % and is not discussed; in SI Fig. 62d its marker and grid do not correspond to the tabulated cell (marker at about 3.34 nm, cell 3.48 nm).
- D-01 (no verdict change): the cells of 16 and 17 are right-angled to within about 1°; the paper should say why they are not rectangular. The 16 (31) spacing exceeds the calculated one by 1.7-3.6 % (stated in the text).
- D-08: Fig. 7k plots a sin γ and b sin γ (≈12.9, 5.3 nm) as "a and b" (table: 14.1, 5.77 nm).
- C-04: SI Table 6 interchanges a and b relative to Fig. 6f; 12-012-CN fits miss by up to 2.6 % at 75-76 °C.
- B-10: no PRC trace for any homolog with n ≤ 8, although the text cites an AFE response of the N_X phase.
- A-05: 17-012-CN, which sets the n = 17 limit, has no switching data shown.
- A-07: SI Fig. 10 gives 15-012-CN a SmA_AF interval that Pathway II does not contain.
- A-03: the statement that the parent series loses NF at n = 4 is "not shown".
- B-02: the novelty of the N_XcybC phase was not checkable.
- B-04, F-02, F-04: cluster embedding, column-by-column polarity and explanatory power are proposals.
- E-04: the density modulation of 16-012-CN is weak (Fig. 8e).
- E-05: 7 molecules per segment give 1.58 g/cm³, outside the 1.3-1.54 range cited; 6 would give 1.36.
- C-06: "switching time" is the position of a current peak on a voltage ramp.
- Cosmetic: two peaks labelled (40) in Fig. 7g (the one near 2.4 nm⁻¹ matches (02)); oblique phase written 2DobSmC_AF (Fig. 1c) and 2DobSmA_AF (SI Figs. 10, 61); "−xx kJ/mol" in SI Fig. 9.

## 6. References

Checked references support their use: [18], [19], [20], [23], [26], [27], [29], [33], [36] (preprint or abstract versions). [21] and [30] support in part, from abstracts only. [13] could not be judged. [36] gives a spacing test for oblique versus rectangular lattices; for 16 and 17 the spacings pass as rectangular, so intensities decide (D-01).

## 7. Methods

Sound: synchrotron SAXS on aligned samples with calibrated geometry; redundant reflections for the rectangular lattices; switching data plus dielectric data across the series. Gaps: an unexplained reflection in the 17 indexing; oblique symmetry not argued; no uncertainties on d, β, L_mol or lattice constants; no polarization values or PRC electrode area; MD tests little beyond its inputs; data not deposited.

## 8. What would settle the open questions

1. Free-cell MD from unmodulated starts with simulated diffraction and density (I-1).
2. Electron-density reconstruction from integrated intensities (I-1).
3. A refit of 17 with every reflection, and a stated intensity argument for oblique symmetry (uses existing data).
4. Ps(T) from the PRC data with electrode area; traces for 17 and a short homolog.
5. Uncertainties on β, d and L_mol.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: AFE phase persists to n = 17 | established |
| A-06: three sequences lead to two 2D AFE lattice types | established |
| B-09: modulated AFE order with SmC-type cybotactic correlations | established |
| C-04: rectangular lattice (n = 9-15) | established |
| C-05: AFE switching in Col_r | established |
| D-01: rectangular and oblique lattices | established |
| D-04: AFE switching in the second columnar phase | established |
| E-03: MD supports tilted packing in the simulated oblique phase | established, for the simulation only |
| F-01: XRD and MD support a column-segment model | established in part |
| F-03: SmC-type correlations persist in Col_r | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | DFT dipoles | 1 | Supported | none | High |
| A-02 | Parent series NF up to n = 3 | 1 | Supported | none | Medium |
| A-03 | Parent series NF lost at n = 4 | 1 | Cannot Evaluate | Minor | High |
| A-04 | NF beyond n = 4 with CN | 1 | Supported | none | Medium |
| A-05 | AFE up to C17 | 2 | Supported | none | Medium |
| A-06 | Three sequences | 2 | Supported | none | Medium |
| A-07 | Pathway II homologs | 1 | Partially Supported | Minor | Medium |
| B-01 | Cybotactic identification | 1 | Supported | none | Medium |
| B-02 | NXcybC novelty | 2 | Cannot Evaluate | Minor | Low |
| B-03 | Short modulation period | 2 | Supported | none | High |
| B-04 | Cluster model | 2 | Partially Supported | Minor | Medium |
| B-05 | Tilt plateau versus spacing | 1 | Supported | none | High |
| B-06 | Offset to inset crossover | 2 | Partially Supported | Minor | Medium |
| B-07 | Enthalpy | 1 | Supported | none | High |
| B-08 | NX to n = 12 | 1 | Supported | none | Medium |
| B-09 | Modulated order with cybotaxis | 2 | Supported | none | Medium |
| B-10 | NX switching | 2 | Partially Supported | Minor | Medium |
| C-01 | Delta drop in 12 | 2 | Supported | none | High |
| C-02 | 13 reentrant sequence | 2 | Supported | none | High |
| C-03 | Polar correlations in reN | 2 | Supported | none | Medium |
| C-04 | Rectangular lattice | 2 | Supported | none | High |
| C-05 | AFE switching in Col_r | 2 | Supported | none | Medium |
| C-06 | Peak position called switching time | 1 | Partially Supported | Cosmetic | High |
| D-01 | Oblique lattice | 2 | Supported | none | Medium |
| D-02 | Different oblique angles | 2 | Partially Supported | Minor | High |
| D-03 | Mirror domains, 2D order | 2 | Supported | none | High |
| D-04 | Switching in Col_ob | 2 | Supported | none | Medium |
| D-05 | (31) misfit in 16 | 1 | Supported | none | High |
| D-06 | 16 and 17 same family | 1 | Supported | none | Medium |
| D-07 | No diffuse component in 16 | 1 | Supported | none | Medium |
| D-08 | Fig. 7k lattice constants | 1 | Contradicted | Minor | High |
| E-01 | Initial-state independence | 2 | Supported | none | Medium |
| E-02 | Model selection | 1 | Supported | none | High |
| E-03 | MD support for tilted packing | 2 | Supported | none | Medium |
| E-04 | Local layering in MD | 1 | Partially Supported | Minor | Medium |
| E-05 | Molecular number and density | 1 | Partially Supported | Minor | High |
| F-01 | Hierarchical model | 2 | Partially Supported | Major | Medium |
| F-02 | Antiparallel neighbours | 2 | Partially Supported | Minor | Medium |
| F-03 | Persistence of SmC correlations | 2 | Supported | none | High |
| F-04 | Framework significance | 2 | Partially Supported | Minor | Medium |
| F-05 | Prior modulated smectics | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hobbs et al., Phys. Rev. Research (2026) | full_text | confirmed |
| C-002 | Strachan et al., arXiv:2607.07346 (2026) | full_text | confirmed |
| C-003 | Nishikawa et al., Adv. Mater. 38, e13451 (2026) | full_text | confirmed |
| C-004 | Strachan et al., Angew. Chem. Int. Ed. 64, e202516302 (2025) | full_text | confirmed |
| C-005 | Gibb et al., Adv. Mater. 38, e73977 (2026) | full_text | confirmed |
| C-006 | Gibb et al., Nat. Commun. 15, 5845 (2024) | full_text | confirmed |
| C-007 | Chen et al., PNAS 120, e2217150120 (2023) | full_text | confirmed |
| C-008 | Juodka et al., Liq. Cryst. 52, 1454 (2025) | abstract | confirmed |
| C-009 | de Vries, Mol. Cryst. Liq. Cryst. 10, 219 (1970) | abstract | confirmed |
| C-010 | Govind and Madhusudana, Liq. Cryst. 27, 215 (2000) | abstract | confirmed |
| C-011 | Francescangeli et al., Phys. Rev. E 55, 481 (1997) | abstract | confirmed |
| C-012 | Mandle et al., Chem. Eur. J. 23, 14554 (2017) | abstract | unverified |

## Appendix C: Limits of this review

- Published versions of [18]-[20], [23], [26], [27], [36] were not opened; arXiv versions were read. [13], [21], [29], [30], [33] were read as abstracts only. [13] is unverified.
- [1]-[4], [6], [8]-[10], [32], [34], [35] were not record-checked.
- SI figures were viewed selectively (lattice, DSC 9-10, XRD data sets, BDS, PRC, SHG, contact, indexing, MD); POM, most raw XRD series and all NMR/MS spectra (synthesis purity) were not checked.
- Raw diffraction data were not available; pixel readings of Fig. 7f and SI Fig. 62 carry about ±2 %; the intensity argument of D-01 was checked on 16-012-CN only.
