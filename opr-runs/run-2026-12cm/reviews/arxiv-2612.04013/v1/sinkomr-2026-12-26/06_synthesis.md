# Review of "Single-Crystal Epitaxial α-Ta(111) and α-Ta(110) Films on c- and a-Plane Sapphire by Sputter Epitaxy"

| | |
|---|---|
| Paper | arXiv:2612.04013v1 |
| Notices on the paper | none found (arXiv listing checked) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports sputtered and annealed α-Ta(111) on c-plane and α-Ta(110) on a-plane sapphire, with XRD, XRR, AFM and DFT. The growth of each orientation, the epitaxial relationships, the rocking-curve widths and the two-component (110) line shape are supported by the data. That each film has only one in-plane variant is shown only down to an unstated and apparently modest detection limit. The XRR densities cannot be film densities, and the single (110) DFT model is rotated relative to the registry the paper measures. The most important point is the last one: the (110) interface the paper calculates is not the one it grew.

**In plain language.** The authors grew thin tantalum crystals on sapphire in two orientations, and the X-ray data show that they grew as described. The evidence that no rotated minority crystals remain is weaker than stated. One measured density is clearly wrong. One of the computer models of the contact surface has the metal turned the wrong way.

## 2. What the paper establishes

- Each substrate plane gave the stated orientation, with no textured β-Ta or second orientation visible (A-01, A-02).
- The in-plane relationships and twin sense of the dominant variant (B-02, C-01), using substrate reflections measured on the same mount.
- A 0.278° rocking width for the (111) film and a narrow 0.057° component on a broad base for the (110) film (B-03, C-03, C-04), with Laue fringes matching the XRR thickness (C-07).
- Out-of-plane lattice expansion, recomputed (C-08), and a 0.2° tilt (B-06).
- Monolayer steps on the (110) surface (D-03).
- For (111) models: M2 relaxes to M1, the vacancy termination is lowest over most of the Al/O range at Ta-rich conditions, bonds are shorter with an Al vacancy, and the two tested O insertions cost energy (E-01, E-04, E-06, E-07).

## 3. Main problems

### 3.1 Critical

#### I-1: The (110) DFT model does not have the measured registry (E-05)

The measured registry places a ⟨111⟩ axis of Ta along sapphire [0001]. In the model drawn in Figs. 4c and 8a, a ⟨111⟩ row runs along [1-100] and none runs along [0001]; ⟨001⟩ lies about 35° from [0001] where 54.7° is required. The cell lengths (about 39.4 Å = 3c, 8.3 Å = √3a) fix which side is which. The (110) interface energy, the statement that the film stays aligned on relaxation and "structurally specified" for that film therefore refer to a different interface. The X-ray results for the (110) film do not depend on the model, and the (111) calculations are unaffected. This reading is from the rendered figures; the structure file would confirm it.

![Ta directions in model M against the measured registry](figures/model_m_orientation.png)

*Drawn by this review from atom positions read off Fig. 8a of Price et al., arXiv:2612.04013v1. Compare the horizontal ⟨111⟩ on the left with the vertical one on the right.*

### 3.2 Major

#### I-2: Single-variant character has no detection limit (B-01, C-02, F-01)

In Fig. 3a every spot sits in the lowest colour band above a 50 CPS floor; in Fig. 4a the Ta spots are a few hundred CPS above a 100 CPS floor. A minority variant of tens of percent could be drawn as white. No limit, count time or φ scan is given, and Fig. 4a has an unlabelled extra spot. F-01 also rests on one selected film per orientation. Logarithmic φ scans with a quoted limit would settle it; the films may well be single-variant.

#### I-3: XRR densities and the interfacial layer (D-01, D-02)

A bcc crystal with the measured a ≈ 3.32 Å has 16.4 g/cm³, not 12.0-12.2. A Parratt calculation with the tabulated parameters does not reproduce the plotted critical region, while the bulk density comes close, and (111) fringe positions agree with bulk density. The (111) oxide roughness exceeds its thickness. The densities, and so the "intermediate density" of the interfacial layer, should be refitted. The same value in an earlier preprint by overlapping authors [C-006], tentatively attributed there to gaps between columnar grains, does not validate it: the plotted data do not look like those of a porous film. The calculation here uses an estimated optical constant, so its absolute numbers are approximate; the crystallographic argument does not depend on it.

![XRR data against calculations with 12 and 16.6 g/cm3](figures/xrr_density_check.png)

*Red (paper's parameters) lies far below the data; blue dashed (bulk density) follows it. From Fig. 5 of Price et al., arXiv:2612.04013v1, digitized; curves calculated by this review.*

#### I-4: Interface formation energies depend on the number of Ta atoms in the cell (E-02, E-03)

Eq. (2) subtracts only N μTa from the Ta slab energy and divides by 2A, so the result varies with μTa with slope N/2A: 0.40 Å⁻² for the (111) cells and 0.21 Å⁻² for model M, the same ratio as the slopes in Fig. 10. The dominance of model M over much of Fig. 11, and the Conclusions' statement that it "depends more weakly on the Ta chemical potential", follow from 3 versus 16 Ta layers. Only values at bulk μTa, compared on one substrate face, are meaningful.

## 4. Minor and cosmetic points

- B-04: the specular pole described in Fig. 3a is not in it; the radial scale implies a centre near α = 80°.
- C-05: the 38% diffuse fraction has no uncertainty or plotted fit; digitized refits give 21-36%.
- C-06: the substrate rocking curve behind the satellite attribution is not shown.
- D-04: (111) "bunched steps" are read from mounds without terraces. D-05: island alignment is not evidence of a single variant.
- E-08: a 0 K (111)-only calculation cannot exclude the sapphire as an oxygen source.
- E-09: the 3.4-3.7% mismatch is that of the supercell; the measured registry gives about 0.8% and 1.8%.
- F-02: the anneal series is not shown. F-03: surface oxygen as controlling variable is a hypothesis. F-05: no in-plane compression is shown for (111).
- The ω resolution "0.02" has no unit; DFT axis labels in Figs. 3c, 4c, 7a, 8a list non-perpendicular directions; the arXiv listing abstract differs in wording from the PDF abstract.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Citation verification: partial. Full text, mostly as arXiv versions, was read for [8] [C-002], [9] [C-009], [10] [C-001], [16] [C-003], [17] [C-004], [20] [C-005], [21] [C-006], [23] [C-007], [40] [C-010] and [43] [C-008]. Each supports the use made of it, [9] only in part (interface structure, not orientation). [58] [C-011] could not be opened. [32], [34], [39], [41], [44], [45], [52] and [56] [C-012 to C-019], which this review mentions, were checked only as records; no verdict rests on them. Other references were checked only as records.

## 7. Methods

Sound: substrate-referenced azimuths, two orders of each film reflection, agreement of Laue and XRR thickness, a consistent set of (111) DFT models. Gaps: variant detection limits, XRR densities and residuals, the rocking-curve fit, the DFT energy definition and (110) model, selection of one film per orientation, data only on request.

## 8. What would settle the open questions

1. Rebuild model M with ⟨111⟩ ∥ [0001] and release the structure files (I-1; this alone resolves the Critical finding).
2. Logarithmic φ scans of both films with a variant-fraction limit (I-2).
3. XRR refit with verified optical constants, plus RBS areal density (I-3).
4. Interface energies referenced to bulk Ta with converged, equal slabs (I-4).
5. Chemical depth profile of both interfaces; the full anneal series; a repeat growth.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: growth route gives (111) and (110) | established |
| A-02: one out-of-plane orientation, no β-Ta | established |
| B-01: (111) film is untwinned | established in part |
| B-02: (111) in-plane relationship | established |
| B-03: 222 rocking width | established |
| C-01: (110) three-dimensional registry | established |
| C-02: 70.5° variant absent | established in part |
| C-03: two-component rocking curve | established |
| D-01: XRR layer model | established in part |
| D-03: monolayer steps on (110) | established |
| E-02: preferred configurations vs chemical potentials | established in part |
| E-05: model M has the experimental registry | contradicted |
| E-06: ionic and covalent bonding | established |
| E-07: oxygen migration unfavorable | established |
| F-01: route to single-variant films with specified interfaces | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | growth route gives (111) and (110) | 1 | Supported | none | High |
| A-02 | one out-of-plane orientation, no β-Ta | 2 | Supported | none | High |
| A-03 | oxygen exposure bound | 1 | Supported | none | High |
| B-01 | (111) film is untwinned | 2 | Partially Supported | Major | Medium |
| B-02 | (111) in-plane relationship | 1 | Supported | none | High |
| B-03 | 222 rocking width | 2 | Supported | none | High |
| B-04 | four poles including specular | 1 | Contradicted | Minor | High |
| B-05 | 321 gives cubic cell | 1 | Supported | none | Medium |
| B-06 | RSM tilt | 1 | Supported | none | Medium |
| B-07 | no earlier (111) rocking curve | 2 | Supported | none | Low |
| B-08 | one literature relationship excluded | 1 | Supported | none | High |
| C-01 | (110) three-dimensional registry | 1 | Supported | none | Medium |
| C-02 | 70.5° variant absent | 2 | Partially Supported | Major | Medium |
| C-03 | two-component rocking curve | 2 | Supported | none | High |
| C-04 | semicoherent interface | 2 | Supported | none | Medium |
| C-05 | coherent/diffuse ratio | 2 | Partially Supported | Minor | Medium |
| C-06 | satellite from substrate | 2 | Cannot Evaluate | Minor | Medium |
| C-07 | Laue fringes | 1 | Supported | none | High |
| C-08 | out-of-plane expansion | 1 | Supported | none | High |
| C-09 | width benchmarks | 1 | Supported | none | High |
| D-01 | XRR layer model | 2 | Partially Supported | Major | Medium |
| D-02 | Ta density 27% low | 2 | Contradicted | Major | High |
| D-03 | monolayer steps on (110) | 1 | Supported | none | Medium |
| D-04 | bunched steps on (111) | 1 | Unsupported | Minor | High |
| D-05 | island elongation and single variant | 2 | Unsupported | Minor | Medium |
| E-01 | M2 relaxes to M1 | 1 | Supported | none | Medium |
| E-02 | preferred configurations vs chemical potentials | 2 | Partially Supported | Major | High |
| E-03 | phase diagram and model M | 2 | Contradicted | Major | High |
| E-04 | M2-Va lowest among (111) models | 2 | Supported | none | Medium |
| E-05 | model M has the experimental registry | 2 | Contradicted | Critical | High |
| E-06 | ionic and covalent bonding | 2 | Supported | none | Medium |
| E-07 | oxygen migration unfavorable | 2 | Supported | none | Medium |
| E-08 | oxygen source excluded | 2 | Partially Supported | Minor | Medium |
| E-09 | larger (110) mismatch | 1 | Partially Supported | Minor | High |
| F-01 | route to single-variant films with specified interfaces | 2 | Partially Supported | Major | High |
| F-02 | anneal consumes the disfavoured variant | 2 | Cannot Evaluate | Minor | High |
| F-03 | surface oxygen controls orientation | 2 | Unsupported | Minor | Medium |
| F-04 | gradients erased by anneal | 1 | Supported | none | Medium |
| F-05 | in-plane compression in both films | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [10] McFadden et al., Phys. Rev. Mater. 9, 096201 (2025) | full_text | confirmed |
| C-002 | [8] Cheng et al., APL Quantum 3, 016113 (2026) | full_text | confirmed |
| C-003 | [16] Jia et al., J. Vac. Sci. Technol. B 41, 052210 (2023) | full_text | confirmed |
| C-004 | [17] Zhou et al., Jpn. J. Appl. Phys. 62, 100901 (2023) | full_text | confirmed |
| C-005 | [20] Alegria et al., J. Appl. Phys. 137, 044402 (2025) | full_text | confirmed |
| C-006 | [21] Price et al., AVS Quantum Sci. 8, 036802 (2026) | full_text | confirmed |
| C-007 | [23] Eji et al., arXiv:2610.35768 | full_text | confirmed |
| C-008 | [43] Ravensburg et al., Appl. Phys. A 130, 74 (2024) | full_text | confirmed |
| C-009 | [9] Anbalagan et al., Adv. Sci. 12, 2413058 (2025) | full_text | confirmed |
| C-010 | [40] Welander, J. Appl. Phys. 112, 016101 (2012) | full_text | confirmed |
| C-011 | [58] de Almeida et al. 2005 | metadata | unverified |
| C-012 | [32] Batyrev et al. 2000 | metadata | unverified |
| C-013 | [34] Wojdyr 2010 | metadata | unverified |
| C-014 | [39] Chen et al. 2022 | metadata | unverified |
| C-015 | [41] Durbin et al. 1982 | metadata | unverified |
| C-016 | [44] Petrov et al. 2003 | metadata | unverified |
| C-017 | [45] Thompson 2000 | metadata | unverified |
| C-018 | [52] Yu et al. 2014 | metadata | unverified |
| C-019 | [56] Garg et al. 1996 | metadata | unverified |

## Appendix C: Limits of this review

- No raw data, fit files or structure files; all values from the plots were read from rendered figures.
- References read as arXiv versions, not the published ones. [58] and the other sources marked unverified not read; all other references checked only as records.
- Ta optical constants were estimated, not taken from tables (the table hosts were unreachable).
- The DFT calculations were not rerun.
- Ad hoc checklist items rest on unverified judgement.
