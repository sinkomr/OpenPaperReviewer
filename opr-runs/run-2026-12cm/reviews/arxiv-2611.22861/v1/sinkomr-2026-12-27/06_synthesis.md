# Review of "Engineering antiferromagnetic (LaVO3)m/(PrVO3)n superlattices"

| | |
|---|---|
| Paper | arXiv:2611.22861, v1 |
| Notices on the paper | none found (arXiv landing page and Crossref record of the published version, ACS Appl. Mater. Interfaces 18, 66559, which was not opened) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows (LaVO3)m/(PrVO3)n superlattices on SrTiO3 and reports sharp interfaces, a composition-tunable single magnetic ordering temperature, layer-modulated rare-earth displacements, and an O K-edge peak shift that it reads as showing coupling to oxygen octahedral rotations. The growth and structural characterisation largely hold: satellite positions give periods within about 2-4% of design, the films are strained, and the displacement modulation is visible. The coupling claims hold only as an indirect consistency: no rotation is measured, La/Pr chemistry is not separated from geometry, and the two samples disagree at the substrate interface. The "single, tunable" transition temperature also holds only in a narrower form: each sample shows one onset plus a second lower feature of unassigned origin, and only the n = 5 series changes monotonically.

**In plain language.** The researchers stacked two materials a few atomic layers at a time, and the pictures show that the stacking largely worked. The magnetic data suggest the stacks can be tuned, but less regularly than stated. The measurements fit the idea that oxygen atoms rotate in step with the metal atoms' shifts, but they do not show it directly, because the oxygen rotations were not measured.

## 2. What the paper establishes

- Coherent, strained superlattices with periods close to design (A-01, A-02, A-04), with interfaces about one unit cell wide in the imaged [5/9] sample (A-06, E-02). Interface widths were read from EELS profiles, not from XRD.
- Narrowing of the in-plane reciprocal-space width as m rises (A-09).
- A rare-earth displacement modulation in phase with the stacking, suppressed next to SrTiO3 and recovering over several unit cells (C-01, C-04, C-05). The unmoved SrTiO3 region is a useful internal reference.
- A low-temperature feature near 20 K that grows with PrVO3 content and is absent in the LaVO3 film (B-08), and a straight n = 5 trend in onset temperature (B-10).
- An O K-edge peak position that differs between La and Pr layers in both samples (D-01), with within-scan energy-stability checks, and runs opposite to the displacement, as the paper's rotation picture expects (D-04).

## 3. Main problems

No finding is rated Critical: each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Coupling to octahedral rotations is inferred, not measured (D-03, D-04, D-05, D-06)

No rotation angle is measured or calculated. HAADF sees the cations; half-order peaks are used for domain orientation. The fitted O K-edge peak alternates with La and Pr, and La and Pr 5d states need not sit at the same energy even in identical octahedra (the reviewer's physical argument), so element identity is not excluded. Structure can move such a peak: in [5/5] it falls by about 0.27 eV within the first LaVO3 layer as the displacement recovers from the substrate, and ref. 21 reports Pr 5d shifts with cell volume. In [9/5], however, the displacement rises from 12 to 32 pm between unit cells 2 and 5 while the peak stays at 535.35-535.45 eV. What is established is a layer-resolved shift consistent with the rotation modulation expected from the La and Pr radii. "Directly correlated" rotations, a shift "driven by" rotation amplitude and an observed trilinear coupling are not. Resolution: oxygen-sensitive imaging or refinement of rotation angles, plus LaVO3 and PrVO3 reference spectra or DFT at fixed element.

![Fig. 5d,e crop](figures/fig5de_crop.png)

*Peak energy (grey) and R displacement (open) for [9/5] (d) and [5/5] (e). Compare the first LVO layer at the left of each panel. From Fig. 5d,e of Benedit-Cárdenas et al., arXiv:2611.22861v1; CC BY 4.0; cropped.*

#### I-2: The interface cross-check for the EELS holds in one sample only (D-07, D-08)

The text says the [9/5] peak moves to lower energy over 5-6 unit cells from SrTiO3. Only the first point is high; from unit cell 2 to 8 no trend is resolved. The STEM half of the cross-check stands and [5/5] shows the EELS counterpart, but [9/5] does not clearly. Fit uncertainties and the second dataset would settle it.

#### I-3: A single ordering temperature is not shown (B-02, B-03)

M(T) gives one onset per sample. A second feature, T'SO, sits 9-21 K lower in the superlattices and is assigned to V spins without a discriminating measurement. The film values differ by 18 K, so separately ordering layers are one candidate; T'SO also appears in the PrVO3 film, so it may be intrinsic to a film. Layer- or element-resolved magnetic data, or heat capacity and neutrons, would settle it.

#### I-4: Tuning with composition is irregular (B-04, B-05)

With n = 5 the onset rises 135, 137, 140, 142, 145 K for m = 1-9. With m = 5 it is 152, 129, 140, 134, 135 K for n = 1-9. The nine superlattices tend to rise with LaVO3 fraction, but neighbouring samples differ by 13-16 K in the reverse direction, more than the drawn (undefined) error bars. One sample per composition is shown, and the film-to-film range is about 19 K. The paper notes the m = 5 scatter (p. 5) but its conclusions do not carry it. The [5/1] sample with the highest value is also the one off the lattice-parameter line (A-05).

![Fig. 3b crop](figures/fig3b_crop.png)

*Open circles (TSO) and the inset's m (red) and n (blue) series. From Fig. 3b of Benedit-Cárdenas et al., arXiv:2611.22861v1; CC BY 4.0; cropped.*

#### I-5: Tuning magnetism through structure is a proposal (E-04)

Displacement profiles and ordering temperatures are never compared, so composition alone could account for the temperature changes. The paper words this as an outlook ("offering a pathway"), and it stands as that. A plot of onset against measured distortion at fixed average composition would test the link.

## 4. Minor and cosmetic points

- XRD satellites show periodicity, not atomic sharpness (A-03).
- The [5/1] point is well off the calculated lattice-parameter line and is not discussed (A-05).
- The "odd m and n" condition for sharp interfaces has no even-layer comparison (A-08).
- Layering alone does not break inversion symmetry; rotations and a suitable orientation are also needed (A-10, against ref. 13 of the paper).
- The inference from a short coupling length to an expected double transition assumes the method would show one; it opens only a hedged third mechanism (E-03).
- The text's O K-edge energies (533, 534, 537, 547.5 eV) disagree with Fig. 5c-e and with the 543.50 eV V 4sp value (D-02).
- The two samples' fitted energies differ by about 0.7 eV despite a stated reference (D-09).
- Extraction rule and error bars for TSO, T'SO and TS are not given; magnetization curves are offset without saying so in the caption (B-01). The 20 K minimum is weak in some La-rich samples, and one symbol is crossed without explanation (B-07).
- The abstract of ref. 29 does not mention Pr1-xLaxVO3; the full text was not reached, so the citation should be checked (E-01).
- Displacement values lack uncertainties and have a noise floor of 5-10 pm (C-02); the 4 u.c. coupling length is read from guide lines (C-03).
- No solid-solution control for "beyond simple solid solutions" (B-13); interface quality as the cause of scatter is untested (B-12).
- Text gives 6-8 and 5-6 u.c. for the relaxation length.
- Reference list: venues of refs. 11 and 12 are swapped; ref. 6 is Nature 405; ref. 36 is Phys. Rev. B 77. The arXiv listing abstract differs from the PDF abstract.

## 6. References

Ref. 21 supports the 40 K statement (its film orders at 81 K). Ref. 30 supports its use. Ref. 31 supports only general sensitivity of O K spectra to local structure, in LuFeO3. Ref. 16 (abstract) supports the ordering scheme, not the numbers. Ref. 13 shows that layering needs rotations to break inversion. The abstract of ref. 29 does not mention the Pr-La phase diagram; its full text was not reached. Ref. 18, source of the film values, could not be judged (abstract only; a correction is registered on it and was not read). Ref. 28 was not opened.

## 7. Methods

XRD and RSM practice is sound for the structural claims. Magnetometry lacks a ZFC protocol, a transition criterion, replicates and a second probe. STEM displacement analysis has a good internal reference but single regions and no stated distortion correction. EELS has within-scan stability checks but no fit uncertainties, no reference spectra and an unexplained inter-sample offset. No data statement was found.

## 8. What would settle the open questions

1. Rotation angles layer by layer from oxygen-sensitive STEM or XRD refinement, compared with peak energy at fixed chemistry. (Resolves I-1.)
2. La and Pr reference spectra, or DFT separating element identity from rotation. (Resolves I-1.)
3. A magnetic or calorimetric probe able to resolve two transitions in a long-period sample.
4. Replicate growths at m = 5, n = 1 and 3 with defined error bars.
5. EELS fit errors and near-interface spectra for both samples.

The first two form the smallest set that resolves the coupling findings (I-1).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: precise layer-by-layer control | established |
| A-02: strain and crystalline quality | established |
| B-03: single transition temperature | established in part |
| B-04: tunable by composition | established in part |
| C-01: modulated antipolar displacements | established |
| C-04: quenched and relaxing near interface | established |
| C-05: connectivity influences distortions | established |
| D-03: hybridization modulated | established in part |
| D-04: correlated with octahedral rotations | established in part (consistency only; rotations not measured) |
| D-05: trilinear coupling visualised | established in part (indirect, theory-dependent) |
| E-04: route to tune magnetism | established in part (outlook) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Our work achieved a precise layer-by-layer control | 2 | Supported | none | Medium |
| A-02 | X-ray diffraction and reciprocal space mapping confirm both the epi... | 1 | Supported | none | High |
| A-03 | with satellite peaks indicating atomically sharp interfaces between... | 2 | Partially Supported | Minor | High |
| A-04 | the SL and substrate peaks are vertically aligned at the same q// v... | 1 | Supported | none | High |
| A-05 | The very good agreement between the calculated and experimental dat... | 1 | Partially Supported | Minor | High |
| A-06 | the EELS elemental maps from the same region reveal that these inte... | 2 | Supported | none | Medium |
| A-07 | This holds true throughout the SL thickness (see Fig. S4 in SI) | 1 | Cannot Evaluate | Minor | High |
| A-08 | the interfaces between the m LVO and n PVO layers are well defined ... | 2 | Unsupported | Minor | High |
| A-09 | as m increases, the width decreases, indicating an improved lateral... | 1 | Supported | none | Medium |
| A-10 | the alternate stacking of the LVO and PVO layers breaks the inversi... | 2 | Partially Supported | Minor | Medium |
| B-01 | By analyzing the high temperature onset in the magnetization curves... | 1 | Partially Supported | Minor | Medium |
| B-02 | TSO and T′SO, albeit separated by ∼20 K, follow the same trend and ... | 2 | Unsupported | Major | Medium |
| B-03 | The designed alternate stackings of LaVO3 and PrVO3 yield a unique ... | 2 | Partially Supported | Major | Medium |
| B-04 | which can be tuned by adjusting their relative proportions | 2 | Partially Supported | Major | High |
| B-05 | the antiferromagnetic transition temperature scales with the compos... | 2 | Partially Supported | Major | High |
| B-06 | the same TSO is observed for the [5/5]22 and [3/3]36 superlattices | 2 | Cannot Evaluate | Minor | High |
| B-07 | TS remains at 20 K for all periodicities and compositions, except i... | 1 | Partially Supported | Minor | Medium |
| B-08 | This feature is attributed to changes in the magnetic properties of... | 1 | Supported | none | Medium |
| B-09 | consistent with a remanent magnetic signal of Pr3+ observed by XMCD... | 1 | Supported | none | High |
| B-10 | while the data points for n = 5 align nearly perfectly along a stra... | 1 | Supported | none | High |
| B-11 | the blue case corresponds to SLs, whose lateral correlation in RSMs... | 1 | Cannot Evaluate | Minor | High |
| B-12 | This probably emphasizes the importance of the interfacial quality | 2 | Unsupported | Minor | Medium |
| B-13 | we show here that the RVO3-based SL can be designed beyond simple s... | 2 | Unsupported | Minor | Medium |
| C-01 | where La3+ and Pr3+ exhibit antipolar motions modulated by the supe... | 2 | Supported | none | Medium |
| C-02 | the cation displacements gives around 35 pm for La3+ and 48 pm for ... | 2 | Partially Supported | Minor | Medium |
| C-03 | the interfacial coupling length scale is around 4 unit cells betwee... | 2 | Partially Supported | Minor | Medium |
| C-04 | These distortions, initially almost quenched near the interface, re... | 2 | Supported | none | Medium |
| C-05 | the interfacial oxygen octahedra connectivity between cubic SrTiO3 ... | 2 | Supported | none | Medium |
| C-06 | A minor fraction of the SL exhibits a long orthorhombic axis parall... | 1 | Cannot Evaluate | Minor | High |
| D-01 | we observed that the R 5d peak shifts to lower (higher) energy in t... | 2 | Supported | none | Medium |
| D-02 | The broad peak around 547.5 eV and the peaks around 537 eV correspo... | 1 | Contradicted | Minor | High |
| D-03 | the hybridization of La and Pr 5d orbitals with O 2p orbitals is al... | 2 | Partially Supported | Major | Medium |
| D-04 | and directly correlated to the oxygen octahedra rotations | 3 | Partially Supported | Major | Medium |
| D-05 | we can visualize indirectly the trilinear coupling between oxygen o... | 3 | Partially Supported | Major | Medium |
| D-06 | These shifts arise from changes in the O 2p − R 5d hybridization, d... | 2 | Unsupported | Major | Medium |
| D-07 | As the oxygen octahedra rotations are released in LVO, the peak shi... | 2 | Unsupported | Major | High |
| D-08 | This behavior is indeed observed in Fig. 4(c), (f) and (i) and in F... | 2 | Partially Supported | Major | Medium |
| D-09 | we excluded energy instabilities or offsets by determining the posi... | 1 | Partially Supported | Minor | Medium |
| D-10 | the fine structures at the V-L2,3 are consistent with the V3+ valen... | 1 | Supported | none | Medium |
| E-01 | The phase diagram of the spin ordering temperature for bulk Pr1−x L... | 1 | Cannot Evaluate | Minor | Medium |
| E-02 | we can exclude any chemical origin as the intermixing region is les... | 2 | Supported | none | Medium |
| E-03 | we should see two magnetic transition temperatures for Λ > 4. On th... | 2 | Unsupported | Minor | Medium |
| E-04 | illustrates how artificial superlattices can be engineered to contr... | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rondinelli and Fennie 2012 | full_text | confirmed |
| C-002 | Copie et al. 2025 | full_text | confirmed |
| C-003 | Fujioka et al. 2010 | abstract | confirmed |
| C-004 | Cao et al. 2016 | full_text | confirmed |
| C-005 | Miyasaka et al. 2003 | abstract | corrected |
| C-006 | Domínguez et al. 2020 | abstract | confirmed |
| C-007 | Masset et al. 2020 | abstract | confirmed |
| C-008 | Sawicki et al. 2011 | abstract | confirmed |
| C-009 | Yankovich et al. 2014 | abstract | confirmed |
| C-010 | Tan et al. 2012 | metadata | unverified |

## Appendix C: Limits of this review

- Supporting Information (Figs. S1-S7) was not obtained: the publisher refused the fetch and two repository hosts are blocked in this session.
- The published version was not opened; this review is of arXiv v1.
- Ref. 18 was read only as an abstract (its HAL copy is on a blocked host), and its registered correction was not read. Refs. 26-28 and 32 were not opened.
- Sources 13, 21, 31 and 30 were read as arXiv preprints.
- Fig. 3b and Fig. 1 values were read by eye; Fig. 5d,e point positions were taken from the vector drawing in Phase 7. Fit errors and raw data are not available.
- The point that La and Pr 5d energies can differ for chemical reasons is a physical argument of this review, not taken from an opened source.
