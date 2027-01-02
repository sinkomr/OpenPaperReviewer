# Review of "Epitaxial growth of β-bismuthene on Sb2Te3"

| | |
|---|---|
| Paper | arXiv:2605.07700v4 (listing gives Phys. Rev. Materials 10, 094006; published version not opened) |
| Notices on the paper | none found on the arXiv listing or the Crossref record |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports STM images of Bi deposited on cleaved Sb2Te3 at several coverages and temperatures, and of one anneal. Growth of oriented, bilayer-height, hexagonal Bi islands is supported, as are the qualitative shape changes with temperature. The quantitative and interface statements are much weaker: the two atomic line profiles labelled 0.43 nm show periods of about 0.49 and 0.52 nm on their own axes, the stated coverage definition is off by a factor of two as written, lattice registry is asserted without a measurement, and the abstract's statement that substrate-induced defects were found throughout the bismuthene rests on one faint feature in one image.

**In plain language.** The pictures do show that bismuth forms small, flat, aligned islands on this crystal. Several numbers and stronger statements about how perfectly the two materials fit together are not shown by the data presented. Some labels and definitions need correcting.

## 2. What the paper establishes

- The cleaved surface is flat with single-quintuple-layer steps (A-01).
- Bi forms small islands at a nominal 0.2 BL (B-01), which partly coalesce at 0.5 BL (B-03).
- At RT and a nominal 1 BL the islands are triangular and share an orientation over two terraces (C-01, C-02).
- At 200 K, at the same flux, they are rounded (C-03).
- Island apparent heights are 0.47–0.55 nm (C-09).
- Together these support an oriented, β-like bismuth bilayer overlayer (D-06). The images are a clear and useful growth survey.

## 3. Main problems

### 3.1 Critical

#### I-1: Substrate-induced defects "throughout" the lattice are not shown (D-07)

The abstract states that such defects were identified throughout the bismuthene lattice. The evidence is one dashed triangle on the bismuthene side of one image (Fig. 3(c)), compared with a triangle at a different place on the substrate. No defect under an island, no count and no second image is given. The marked triangle runs off the edge of the image, and a defect native to Bi, an adsorbate or noise would look the same at this quality. This is a secondary statement of the abstract, not repeated in the Conclusions; it is rated Critical because neither "substrate-induced" nor "throughout" survives, and the growth result (D-06) does not depend on it. The dependent hypothesis that defect states propagate into the film (D-08) is Minor. Imaging the same region before and after deposition, or mapping a known substrate defect beneath an island, would settle it. Confidence: Medium.

### 3.2 Major

#### I-2: The lattice profiles do not show the labelled 0.43 nm (D-02)

Fig. 3(e) has maxima from about 1.07 to 5.77 nm: nine periods, 0.52 ± 0.02 nm, about 22 % above 0.43 nm. The profile also spans 5 nm while the line drawn in Fig. 3(d) is about 3.6 nm long (image 4.0 × 1.9 nm2, diagonal 4.4 nm), which would be explained if (d) were a crop of a larger frame; the period would not. The image itself suggests roughly 0.41–0.47 nm, so a hexagonal lattice near the expected spacing is plausible, but the quoted value is not demonstrated. The same problem affects the substrate profile, Fig. 1(g): 12 periods in 5.9 nm, 0.49 nm, against a = 0.426 nm [C-001] (claim A-02, Minor, because the substrate constant is known). Since the scanner is said to be calibrated on this surface, the profiles or the calibration need checking.

![Fig. 3(e) of the paper: atomic line profile](figures/fig3e.png)

*What to look at: count the maxima against the distance axis; the spacing is about 0.52 nm, not the labelled 0.43 nm. From Fig. 3(e) of Sementilli et al., arXiv:2605.07700v4, CC BY-NC-ND 4.0; cropped from the page for comment, not otherwise altered.*

#### I-3: Registry, coherence and sharpness of the interface are asserted (D-03, D-04, D-05)

"Perfect registry with the Te layer" is read from an image that contains no substrate. "Perfect lattice matching" is read from a boundary the paper itself calls not definite, with no period or phase measured on either side. "Atomically sharp and fully epitaxial" is not tested: STM sees the top surface only. The common triangle orientation supports a fixed in-plane orientation, not lateral lock-in; a mismatch of a few per cent would not be seen. LEED on the film, a calibrated image spanning both materials with Fourier peaks, or cross-sectional or core-level data would settle it.

#### I-4: The coverage scale is inconsistent (A-06, B-04)

The paper gives 6.54e14 cm-2 as "2 Bi atoms" per surface cell. With a = 0.427 nm the cell is 1.58e-15 cm2, so two atoms are 1.27e15 cm-2 and 6.54e14 cm-2 is one. Consistently, islands cover only about 0.4–0.7 of the terraces at a nominal 1 BL (about half at RT) and about 0.3–0.45 at 0.5 BL (threshold estimate from the printed images; step-edge Bi not counted). Every quoted coverage, including the 0.5 BL "minimum", may be off by up to a factor of two. The "minimum" and "onset of bismuthene" (B-04) also rest on two coverages with no structural data at either.

#### I-5: The temperature series changes flux at 150 K (C-08)

RT and 200 K use 0.06 Å/min; 150 K uses 0.7 Å/min. The change in island size and density at 150 K cannot be assigned to temperature, and none of the three is quantified. The results section mentions the higher rate; the conclusion does not. A 150 K run at 0.06 Å/min would separate them.

#### I-6: Lattice images do not cover all temperatures (D-01)

The text says Fig. 3(d), labelled 150 K, is representative at all temperatures. Faint RT atomic contrast appears in Fig. 3(c); nothing is shown for 200 K.

#### I-7: "Prototypical van der Waals heterostructure" (E-04)

No measurement addresses bonding or electronic coupling. A calculation the paper cites reports strong hybridization between a Bi bilayer and this family of substrates, Sb2Te3 included [C-006] (abstract only).

## 4. Minor and cosmetic points

- A-02: substrate profile period (see I-2).
- A-03: Auger spectra are in an unavailable supplement; ref. [39] still has a placeholder URL.
- A-04: the species are not established. The cited defect study, on MBE films rather than bulk crystals, did not observe Te vacancies, and finds Sb vacancies and Sb-on-Te antisites dark at positive bias [C-001].
- A-05: the bias comparison uses two different areas.
- B-02: the 0.4 BL data are not shown.
- B-05, B-06: after annealing most of the former island Bi is not visibly accounted for; desorption or exchange is not excluded. The upper terrace in Fig. 2(f) reads 0.85 nm, not about 1 nm.
- C-04, C-06, C-07: the kinetic and templating explanations are plausible but untested; the 150 K first-layer islands are irregular, which sits awkwardly with templating by their edges.
- C-05: on Bi2Se3 a cited study could not grow triangular bilayer islands at all [C-004].
- C-10: 0.39 nm is the bulk bilayer repeat in ref. [55], not a free-standing bilayer height [C-007].
- C-11: ref. [27] reports at least 0.63 nm [C-004].
- D-08: defect propagation is a hypothesis.
- E-01: ref. [10] reports a planar Bi monolayer, not β-bismuthene [C-002]; Bi bilayers on Bi2Te3 were reported in 2011 [C-003].
- E-02: priority on Sb2Te3 could not be checked. A 2016 conference abstract appearing to report such growth surfaced in search and was **not opened** [C-013, unverified]; the authors should look at it.
- E-03: "almost perfect match" needs numbers: bulk Bi is about 7 % larger than Sb2Te3 [C-001, C-007].
- E-05: "optimal conditions" has no criterion.
- Profiles and drawn lines also differ in length in Figs. 1(b/f), 3(b/l) and 3(h/m).

## 6. References

Supports: [30], [23] (abstract), [22] (abstract). Supports in part: [47], [27]. Contradicts or does not support its use: [47] (Te vacancies), [10] (β phase and priority), [55] (free-standing height). Could not be judged: [25], [28], [32] (abstracts only). [57] was not checked.

## 7. Methods

Cleaving, UHV handling, QCM-calibrated dosing, a disclosed derivative filter and a multi-temperature survey are sound. The gaps are the profile lengths and periods, the coverage definition, the mixed flux at 150 K, no statistics on preparations or islands, no film diffraction or spectroscopy, and no data statement.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) same-area or under-island imaging of substrate defects, with counts.

Then: (2) re-extract Figs. 1(g) and 3(e) from calibrated, drift-corrected images; (3) correct the coverage definition and report covered areas; (4) LEED or a calibrated two-material image for registry; (5) 150 K at 0.06 Å/min and a 200 K atomic image; (6) island density and size statistics; (7) STS or ARPES with DFT for the coupling; (8) AES before and after annealing.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-06: epitaxial β-bismuthene on Sb2Te3 | established |
| B-04: 0.5 BL minimum and onset | established in part |
| C-01: triangular islands at 1 BL, RT | established |
| C-08: temperature changes morphology, size, density | established in part |
| D-01: hexagonal structure at all temperatures | established in part |
| D-07: substrate-induced defects throughout | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Clean flat surface with QL steps | 1 | Supported | none | High |
| A-02 | Unreconstructed lattice and 0.43 nm spacing | 1 | Partially Supported | Minor | High |
| A-03 | No oxide by AES | 1 | Cannot Evaluate | Minor | High |
| A-04 | Defects are Sb antisites and Te vacancies | 2 | Unsupported | Minor | Medium |
| A-05 | Defect visibility depends on bias | 2 | Unsupported | Minor | High |
| A-06 | Coverage definition | 1 | Contradicted | Major | High |
| A-07 | Rate calibration and uncertainty | 1 | Supported | none | Medium |
| B-01 | Small islands at 0.2 BL | 1 | Supported | none | High |
| B-02 | Island density rises to 0.4 BL | 2 | Cannot Evaluate | Minor | High |
| B-03 | Coalescence around 0.5 BL | 1 | Supported | none | High |
| B-04 | 0.5 BL threshold and onset of bismuthene | 2 | Partially Supported | Major | Medium |
| B-05 | Annealing drives Bi to step edges | 2 | Partially Supported | Minor | Medium |
| B-06 | No disruption or segregation | 2 | Partially Supported | Minor | Medium |
| C-01 | Triangular islands at 1 BL, RT | 2 | Supported | none | High |
| C-02 | Triangles from epitaxy and edge energy | 1 | Supported | none | Medium |
| C-03 | Rounded islands at 200 K | 1 | Supported | none | High |
| C-04 | Reduced mobility causes rounding | 2 | Partially Supported | Minor | Medium |
| C-05 | Comparison with Bi2Se3 | 2 | Contradicted | Minor | Medium |
| C-06 | Small 1 BL and 2 BL islands at 150 K | 2 | Partially Supported | Minor | Medium |
| C-07 | Second layer triangular by templating | 2 | Partially Supported | Minor | Medium |
| C-08 | Temperature controls morphology, size and density | 2 | Partially Supported | Major | High |
| C-09 | Island height about 0.5 nm | 1 | Supported | none | High |
| C-10 | Height against free-standing bilayer | 1 | Partially Supported | Minor | Medium |
| C-11 | Height close to literature | 1 | Partially Supported | Minor | Medium |
| D-01 | Hexagonal bismuthene at all temperatures | 2 | Partially Supported | Major | High |
| D-02 | Bismuthene period of 0.43 nm | 2 | Contradicted | Major | High |
| D-03 | Registry with the Te layer | 2 | Unsupported | Major | High |
| D-04 | Coherent lattice match at the boundary | 2 | Unsupported | Major | High |
| D-05 | Atomically sharp, fully epitaxial interface | 2 | Unsupported | Major | High |
| D-06 | Epitaxial bismuthene realised | 2 | Supported | none | Medium |
| D-07 | Defects throughout the lattice | 2 | Unsupported | Critical | Medium |
| D-08 | Defect signature propagates into adlayer | 2 | Unsupported | Minor | Medium |
| E-01 | First β-bismuthene on SiC | 1 | Contradicted | Minor | High |
| E-02 | No earlier growth on Sb2Te3 | 2 | Cannot Evaluate | Minor | Low |
| E-03 | Almost perfect lattice match | 1 | Partially Supported | Minor | Medium |
| E-04 | Van der Waals heterostructure | 2 | Unsupported | Major | Medium |
| E-05 | Optimal conditions identified | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Jiang et al., Fermi-level tuning of epitaxial Sb2Te3 thin films on graphene by regulating intrinsic defects and substrate transfer doping, Phys. Rev. Lett. 108, 066809 (2012) | full_text | confirmed |
| C-002 | F. Reis et al., Bismuthene on a SiC substrate: a candidate for a high-temperature quantum spin Hall material, Science 357, 287 (2017) | full_text | confirmed |
| C-003 | T. Hirahara et al., Interfacing 2D and 3D topological insulators: Bi(111) bilayer on Bi2Te3, Phys. Rev. Lett. 107, 166801 (2011) | abstract | confirmed |
| C-004 | A. Eich et al., Intra- and interband electron scattering in a hybrid topological insulator: bismuth bilayer on Bi2Se3, Phys. Rev. B 90, 155414 (2014) | full_text | confirmed |
| C-005 | K. Zhang et al., Strongly compressed Bi(111) bilayer films on Bi2Se3 studied by scanning tunneling microscopy, Appl. Phys. Lett. 107 (2015) | abstract | confirmed |
| C-006 | K.-H. Jin, H. W. Yeom, S.-H. Jhi, Band structure engineering of topological insulator heterojunctions, Phys. Rev. B 93, 075308 (2016) | abstract | confirmed |
| C-007 | C. Rodríguez-Fernández et al., Raman signal reveals the rhombohedral crystallographic structure in ultra-thin layers of bismuth, Mater. Sci. Eng. B 270, 115240 (2021) | full_text | confirmed |
| C-008 | S. H. Kim et al., Edge and interfacial states in a two-dimensional topological insulator: Bi(111) bilayer on Bi2Te2Se, Phys. Rev. B 89, 155436 (2014) | full_text | confirmed |
| C-009 | M. Chen et al., Molecular beam epitaxy of bilayer Bi(111) films on topological insulator Bi2Te3, Appl. Phys. Lett. 101 (2012) | abstract | confirmed |
| C-010 | F. Yang et al., Spatial and energy distribution of topological edge states in single Bi(111) bilayer, Phys. Rev. Lett. 109, 016801 (2012) | abstract | confirmed |
| C-011 | C.-L. Gao et al., Topological edge states and electronic structures of a 2D topological insulator: single-bilayer Bi(111), Chin. Phys. B 22, 067304 (2013) | abstract | confirmed |
| C-012 | E. Aktürk, O. Ü. Aktürk, S. Ciraci, Single and bilayer bismuthene, Phys. Rev. B 94, 014115 (2016) | abstract | confirmed |
| C-013 | Y. Li, S. Rajput, D. Tomer, L. Li, One-dimensional edge states in Bi(111) bilayer grown on Sb2Te3, APS March Meeting abstract (2016) | none | unverified |
| C-014 | H. Mönig et al., Structure of the (111) surface of bismuth, Phys. Rev. B 72, 085410 (2005) | abstract | confirmed |

## Appendix C: Limits of this review

- The supplement (ref. [39]) and the published journal version were not available (publisher page HTTP 403).
- Periods, lengths and covered areas were measured from the figures as printed, not from raw data. Covered areas come from a single threshold and include tip broadening.
- Refs. [25], [28], [32], [37], [22], [23], [5], [56] were read as abstracts only; others of those read are arXiv versions.
- C-013 was not opened. Ref. [57] and many background references were not checked.
- STM expertise of a human reader has not been applied.
