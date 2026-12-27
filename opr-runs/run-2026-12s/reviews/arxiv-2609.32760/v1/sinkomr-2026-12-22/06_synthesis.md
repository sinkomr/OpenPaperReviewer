# Review of "Phase-selective growth of water-soluble strontium aluminate via sputtering deposition for freestanding oxide membranes"

| | |
|---|---|
| Paper | arXiv:2609.32760v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports sputter growth of cubic Sr3Al2O6 and tetragonal Sr4Al2O7 from one target, their dissolution in water, and transfer of ferromagnetic Sm2NiMnO6 membranes to Si. The growth, phase selection and release are established. The statements about the membranes' quality go further than the data: "comparable to epitaxial films" holds for spectra, high-field moment and coercivity but not for low-field magnetization, pure Mn4+ and long-range Ni/Mn order in the membrane are not shown, and the part of the growth study that concerns quality rather than phase and thickness is left to a supplement that was not supplied. The most important single reason is that the membranes were never compared with the same film before release. Separately, the quoted cubic lattice parameter disagrees with the paper's own diffraction data.

**In plain language.** The team made two dissolvable layers with a common deposition method and used one to lift very thin magnetic oxide films onto silicon. That works. The lifted films are similar to ordinary ones in some measurements and clearly weaker in others. Some finer statements about their atomic-scale order need more evidence.

## 2. What the paper establishes

- Epitaxial cubic and tetragonal aluminate films from one target, selected by the sputtering atmosphere (A-01, A-02), with layer-by-layer RHEED behaviour (A-04), coherent strain for Sr4Al2O7 (A-12) and smooth surfaces and sharp interfaces (A-16, A-18). The reciprocal space maps and low-dose STEM are strengths.
- Both layers dissolve, the tetragonal one much faster, as in films grown by laser ablation (B-01, B-02).
- Millimetre-scale ferromagnetic membranes on Si, with cracks that the paper discloses (C-01, C-03).
- Ni is 2+ (D-02); saturation moment and coercivity match the epitaxial reference (E-02); the lower low-field magnetization is reported openly in the paper (E-03).
- A sputtering route to releasable heterostructures (F-02); no earlier systematic sputtering study was found (F-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Comparable to epitaxial films" is broader than the data (E-04)

Remanence at 1.8 K is about 0.5 against 1.2 μB/f.u. and the field-cooled value at 15 K is 30% lower (Fig. 5). The compared films differ in thickness and substrate. Spectra, 7 T moment and coercivity are similar. Measuring one film before and after release, including diffraction, would resolve it.

#### I-2: Purity of Mn4+ is not shown (D-03)

The Mn L3 spectra of both films have a sharp peak at 640.4 eV (Fig. 4f). An air-exposed manganite shows such a peak from Mn2+ [C-002]; a La2NiMnO6 study shows a similar feature and assigns Mn4+ [C-001]. The data therefore support predominantly Mn4+, unchanged by transfer, but not purity. No fit or reference is shown. A reference decomposition would decide it.

#### I-3: Long-range order in the membrane is not measured (D-04)

XAS probes local valence, and the EDS maps come from a film that had not been released. The strongest reply from the paper is that the membrane's 7 T moment (about 4.45 of 5 μB/f.u.) equals that of the epitaxial film, which points to substantial order, but a moment does not measure how far the order extends. A half-order reflection or EDS on the membrane would show it.

## 4. Minor and cosmetic points

- Fig. 1e maps phase (single or mixed) and thickness against pressure and Ar/O2 at one temperature and power. Quality metrics against conditions are not in the main text; the paper defers the fuller study to Supplementary Section A, which was not available, so the claim cannot be judged (A-03).
- c = 15.724 Å for the cubic phase is contradicted by Fig. 1d (15.83 Å), Fig. 2a (15.93 Å) and Fig. 2c (15.98 Å) (A-05).
- In Fig. 2c the main cubic film peak sits at the substrate Qx; only weak diffuse intensity towards bulk could show the stated relaxation (A-13).
- Mismatch values use inconsistent reference cells and signs (A-14, C-04); Fig. 1a prints c* = 4.32 Å against c_t/6 = 4.289 Å.
- Tetragonal peaks are offset 0.3-0.5° from the simulated lines (A-11); phase purity is not tested beyond specular XRD (A-10).
- The pressure and Ar/O2 summaries are simpler than the map (A-07, A-08).
- Laue fringes after transfer are hardly visible, though peak widths support coherence (C-02).
- Tc near 170 K has no criterion; steepest slopes are near 142 and 154 K, and another study gives bulk Tc = 158 K [C-005] (E-01).
- EDS ordering evidence is one smoothed area (D-01).
- The statement that layers thinner than 10 nm do not dissolve has no data (B-03).
- Evidence for reproducibility, symmetry and other substrates is only in the missing supplement (A-09, A-15, A-17).
- "4000 rps" is presumably 4000 rpm; "950 kg/mol" is a molecular weight, not a concentration (methods topic 6).
- Reference [9] resolves to a 2013 paper on argon-plasma damage, not 2023.

## 6. References

[12], [16] and [17] support their use. [26] supports the Mn4+ and Ni2+ references in part, and also shows the low-energy Mn feature discussed in I-2. [9] supports only in part and has a wrong year. [11], [13], [21], [23] and [29] could not be read well enough to judge; in particular, whether [11] used an acid-etched La0.7Sr0.3MnO3 layer should be checked.

## 7. Methods

Sound: reciprocal space maps, low-dose STEM with drift correction, substrate-signal subtraction, like-for-like XAS conditions. Gaps: single-reflection lattice parameters without uncertainty, no XAS decomposition, undescribed EDS processing, unmatched samples in the membrane comparison, no replicate counts for dissolution, no data statement.

## 8. What would settle the open questions

There are no Critical findings. In order of weight:

1. One Sm2NiMnO6 film measured by XRD, XAS and SQUID before and after release, with and without the 420 °C step.
2. Mn L-edge decomposition against Mn2+, Mn3+ and Mn4+ references.
3. Half-order reflection or EDS on the membrane.
4. Posting the supplement with quality metrics against growth conditions.
5. Refitting the cubic lattice parameter and strain state.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: high-quality epitaxial aluminate films by sputtering | established |
| A-02: both phases from one target | established |
| A-03: systematic study of quality against conditions | cannot be evaluated: phase map shown, quality study deferred to the missing supplement |
| C-01: ferromagnetic freestanding membranes | established |
| E-04: properties comparable to epitaxial films | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | High-quality epitaxial growth | 2 | Supported | none | High |
| A-02 | Phase selection from one target | 2 | Supported | none | High |
| A-03 | Systematic study of structural quality | 2 | Cannot Evaluate | Minor | Medium |
| A-04 | RHEED oscillations and bundles | 1 | Supported | none | High |
| A-05 | Cubic lattice parameter | 1 | Contradicted | Minor | High |
| A-06 | Tetragonal lattice parameter | 1 | Supported | none | Medium |
| A-07 | Pressure regimes | 2 | Partially Supported | Minor | High |
| A-08 | Ar/O2 window | 2 | Partially Supported | Minor | Medium |
| A-09 | Reproducibility in a second system | 2 | Cannot Evaluate | Minor | High |
| A-10 | Phase purity | 2 | Partially Supported | Minor | Medium |
| A-11 | Agreement with simulated powder pattern | 1 | Partially Supported | Minor | High |
| A-12 | Sr4Al2O7 strained on NdGaO3 | 1 | Supported | none | High |
| A-13 | Relaxation of the cubic film | 1 | Partially Supported | Minor | Medium |
| A-14 | Lattice mismatch values | 1 | Partially Supported | Minor | High |
| A-15 | Tetragonal symmetry retained | 2 | Cannot Evaluate | Minor | High |
| A-16 | Smooth surfaces | 1 | Supported | none | High |
| A-17 | Growth on various substrates | 2 | Cannot Evaluate | Minor | High |
| A-18 | STEM structure and interfaces | 2 | Supported | none | Medium |
| B-01 | Water solubility and speeds | 1 | Supported | none | High |
| B-02 | Agreement with PLD films | 1 | Supported | none | High |
| B-03 | Thickness dependence below 10 nm | 2 | Unsupported | Minor | Medium |
| C-01 | Ferromagnetic freestanding membranes | 2 | Supported | none | High |
| C-02 | Coherence after transfer | 2 | Partially Supported | Minor | Medium |
| C-03 | Millimetre-scale membranes with cracks | 1 | Supported | none | High |
| C-04 | Lattice matching of the NSAT heterostructure | 1 | Partially Supported | Minor | High |
| D-01 | Ni/Mn alternation by STEM-EDS | 2 | Partially Supported | Minor | Medium |
| D-02 | Ni2+ valence | 1 | Supported | none | Medium |
| D-03 | Pure Mn4+ valence | 2 | Partially Supported | Major | Medium |
| D-04 | Long-range order after transfer | 2 | Partially Supported | Major | Medium |
| E-01 | Curie temperature | 1 | Partially Supported | Minor | Medium |
| E-02 | Coercivity and saturation | 1 | Supported | none | Medium |
| E-03 | Lower low-field magnetization | 1 | Supported | none | High |
| E-04 | Properties comparable to epitaxial films | 2 | Partially Supported | Major | High |
| F-01 | Gap in sputtering studies | 2 | Supported | none | Low |
| F-02 | Foundation for in-situ fabrication | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | De Luca et al., Robust ferromagnetism in insulating La2NiMnO6 thin films, arXiv preprint (2021) | full_text | confirmed |
| C-002 | Valencia et al., Mn valence instability in La2/3Ca1/3MnO3 thin films, arXiv preprint (2009) | full_text | confirmed |
| C-003 | Zhang et al., Super-tetragonal Sr4Al2O7: a versatile sacrificial layer, arXiv preprint (2023) | full_text | confirmed |
| C-004 | Nian et al., Sr4Al2O7: a new sacrificial layer with high water dissolution rate, arXiv preprint (2023) | full_text | corrected |
| C-005 | Ali et al., Rare-earth tuned magnetism and magnetocaloric effects in double perovskites R2NiMnO6, arXiv preprint (2021) | full_text | confirmed |
| C-006 | Lu et al., Synthesis of freestanding single-crystal perovskite films, Nat. Mater. 15, 1255 (2016) | full_text | confirmed |
| C-007 | Chen et al., Self healing of defected graphene, Appl. Phys. Lett. 102, 103107 (2013) | abstract | confirmed |
| C-008 | Spring et al., Paramagnetic Nd sublattice and thickness-dependent ferromagnetism in Nd2NiMnO6, Phys. Rev. Mater. 7, 104407 (2023) | abstract | unverified |
| C-009 | Asai et al., Magnetic properties of REMe0.5Mn0.5O3, J. Phys. Soc. Jpn. 67, 4218 (1998) | abstract | confirmed |
| C-010 | Pryds et al., Roadmap on freestanding oxide membranes, J. Phys. Mater. 9, 032502 (2026) | metadata | unverified |
| C-011 | Wu et al., Electrode effect on ferroelectricity in free-standing membranes of PbZr0.2Ti0.8O3, ACS Nanosci. Au 3, 482 (2023) | abstract | unverified |
| C-012 | Puebla et al., Combining freestanding ferroelectric perovskite oxides with two-dimensional semiconductors, Nano Lett. 22, 7457 (2022) | abstract | unverified |
| C-013 | Booth et al., An investigation of structural, magnetic and dielectric properties of R2NiMnO6, Mater. Res. Bull. 44, 1559 (2009) | metadata | unverified |

## Appendix C: Limits of this review

The supplementary material (Sections A and D, Figures B1 and C1-C3) was not available. No raw data exist publicly. Values read from figures carry the stated reading uncertainty. The publisher pages for [11] and [21] refused access, [29] is closed, and [13] was not read verbatim. Published versions of [16], [17] and [26] were not opened; their preprints were. Retraction screening covered records with identifiers found by lookup.
