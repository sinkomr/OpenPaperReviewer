# Review of "Low-Temperature Synthesis of Graphene-Confined Two-Dimensional Metal Iodides"

| | |
|---|---|
| Paper | arXiv:2612.09210v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that reducing graphene oxide with HI in the presence of eight different metal chlorides or nitrate yields eight metal iodides as two-dimensional crystals between graphene layers. The microscopy carries this well: each material has an atomic-resolution image, metal and iodine signals and a lattice constant within 2.5% of the computed value. The wording that the crystals form during the low-temperature reduction is established only in part, mainly because the paper states that microscopy samples need a 10 h bake at 180 °C and shows no structure before it. The claim that encapsulation largely preserves electronic properties is shown by a free-versus-encapsulated comparison for only two compounds, and the higher film conductance cannot yet be assigned to the 2D crystals. Smaller points include a Cr X-ray absorption assignment that the spectrum does not settle and a charge-transfer explanation that the calculations shown do not establish.

**In plain language.** The authors make very thin crystals of metal iodides sandwiched between sheets of graphene, using a simple liquid recipe. The pictures of atoms show that eight such crystals are there. It is less clear that they formed at low temperature, because the samples were heated before imaging. The films with these salts conducted better, but why is not yet shown.

## 2. What the paper establishes

- Eight iodide lattices in multilayer reduced graphene oxide, with metal and iodine detected (B-01, B-02, B-03), and lattice constants close to computed values (B-04), measured with the graphene lattice as an internal calibration.
- Encapsulation between layers for the imaged crystals (A-05, G-02), and crystallite sizes (B-05).
- EELS and XANES used for chemical characterisation as the Abstract states; compound identity rests on STEM and EELS (C-06).
- Metal valence and coordination consistent with the iodides for Mn (C-02) and, in part of the sample, Fe (C-03, C-04); Ni (C-08) and Cu (C-09) spectra agree with published iodide spectra.
- Raman: the authors ran an HI-reduced rGO reference and conclude cautiously that iodine species contribute much of the signal (D-01, D-04).
- The calculations for CuI keep its gap (E-02) and give metal states near E_F for Co, Ni and Fe iodides in the ferromagnetic setup (E-03).
- The four transport films conduct 31-55% more than the rGO film at 300 K, with similar temperature dependence, and Eq. 2 fits the curves (F-01, F-02, F-04, F-05).
- A-03 and A-06 (background statements) hold.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Formation "during reduction" at low temperature is not observed (A-01, G-01)

Sec. 8.1 describes a synthesis near 0 °C. Supplement S1.2 says that a 10 h vacuum bake at 180 °C is needed to introduce STEM samples into the vacuum system, and the structural evidence is STEM. The bake is not in the Methods, and no diffraction or image from unheated material is shown. Crystallisation or coarsening during the bake is therefore an open alternative. This is not evidence that it happened; the authors' earlier CuI paper states that CuI forms during reduction [C-004], without a time-resolved measurement. The narrower statement that stands: the wet route followed by the sample treatment gives encapsulated 2D iodides. Diffraction on as-reduced, unheated films would settle it.

#### I-2: "Electronic properties largely preserved" is shown for two compounds (E-01)

Free and encapsulated bands are compared only for CuI and AgI (Figs. 5, 6). Fig. 7 has no free-layer reference. For CoI2 the graphene DOS minimum sits near +0.7 eV, a large doping, and ferromagnetic order is assumed although Table 1 lists CoI2 as antiferromagnetic. Free-layer pDOS with the predicted magnetic order for all eight would settle it.

#### I-3: The conductance difference cannot yet be assigned to the 2D heterostructures (F-03)

Transport films were made by HI vapour on chips, not by the filtration route that was imaged, and are not characterised. One conductance curve is shown per composition, with no replicate, film thickness or spread reported. Sec. 8.6 states that all films used the same GO deposition and HI reduction, differing only in the salt, but film-to-film differences in thickness, or residual dopants, could still produce part or all of the 31-55% difference. Replicate films, a dopant control and structural checks on the same films are needed.

## 4. Minor and cosmetic points

- C-01 (Unsupported): In Fig. 3a the two features assigned to CrI3 (575.4, 576.6 eV) are shoulders, and the maximum (577.6 eV) is the one the paper says may come from impurities. One cited study puts the CrI3 main peak at 576.4 eV and CrCl3, the precursor, at 577.7 eV [C-001]; another shows CrI3 powder peaking near 574.3 and 575.3 eV and confined CrI3 with a broad maximum near 577 eV [C-002]. Positions therefore settle neither the species nor its share. CrI3 is still identified by STEM and EELS. Same-beamline references would settle it.
- F-07 (Unsupported): Fig. 7 has no reference against which a DOS is "enhanced", and Figs. 5c, 6c and 7 show no resolvable shift of the graphene Dirac minimum for CuI, AgI, NiI2 or BiI3 (read to about 0.1 eV). A smaller transfer is not excluded. The paper itself leaves the origin open (Secs. 4, 5).
- A-02 (Unsupported): Stated as a proposal; no experiment tests it, and Sec. 6 says the role of contraction remains to be established.
- A-04 (Partially Supported): Shown for AgI (and one FeI2 trilayer region) without counts for the other materials.
- B-06 (Unsupported): No pore statistics; Ref. 3 ties NiI2 pores to high electron dose and reports no vacancy clustering otherwise.
- B-07 (Partially Supported): The only AgI image quantified shows about 50% and 30%, not above 50%.
- B-08 (Unsupported): No CuI dose series or defect counts are shown.
- B-09 (Partially Supported): A growing Bi-like crystal and a Bi EELS edge are shown; neither BiI3 loss nor elemental iodine is.
- C-05 (Partially Supported): The cited source concludes tetrahedral Co2+ (in ZnO); octahedral high-spin Co2+ is supported instead by Ref. 29.
- C-07 (Unsupported): No overlay or numbers beyond an L3/L2 ratio; Ref. 29 has no CoI2, and the dihalides include the CoCl2 precursor.
- D-02 (Contradicted): Table 5 shows BiI3 and CrI3 differing by about a factor of two (A1g 36.8 vs 76.0; top Eg 108.5 vs 225.0 cm-1).
- D-03 (Unsupported): The same peaks occur in the iodide-free rGO reference, those near 110 and 170 cm-1 lie near reported polyiodide bands; the one reference cited is on MnI2.
- F-06 (Partially Supported): The fitted values are lower, but they carry no uncertainty and the barrier term varies little above 20 K.

![Cr L2,3 XANES of the CrI3-rGO sample](figures/fig3a_Cr.png)

*C-01: peak c is the maximum; a and b are shoulders. From Fig. 3a of Skákalová et al., arXiv:2612.09210v2; CC BY-NC-SA 4.0; cropped.*

## 6. References

- Support their use: Ref. 14 (earlier CuI route), Ref. 37 (polyiodide masking), Ref. 30 (NiI2 XAS).
- Support in part: Refs. 19, 20 (CrI3 XAS), 29 (cobalt dihalides, not CoI2), 3 (pores, as a high-dose effect), 38 (tunnelling model).
- Does not support: Ref. 28, cited for octahedral Co2+, reports tetrahedral Co2+ in ZnO [C-003].
- Could not be judged: Refs. 16, 18, 33, 35.
- All 51 references with DOIs checked matched their records. Ref. 25 has a correction and Ref. 30 lists one.

## 7. Methods

Sound: graphene as an internal length calibration with repeat statistics; two-yield multiplet fitting for Fe; an rGO reference in Raman and transport; four-probe measurement with current reversal. Gaps: specimen history (bake, preparation) not in the Methods; no same-beamline XANES references or stated calibration at Diamond; one transport curve per composition, from films made by a different route than the imaged ones; DFT with assumed ferromagnetism and no free-layer pDOS; data DOI still a placeholder.

## 8. What would settle the open questions

1. Diffraction or imaging of as-reduced films never heated (I-1).
2. Free-layer pDOS with the predicted magnetic order for all eight (I-2).
3. Replicate, structurally verified transport films with a dopant control and Hall data (I-3).
4. Same-beamline CrI3, CrCl3, Cr(OH)3 and CoI2, CoCl2 references; Cl 2p and I 3d spectra (C-01, C-07).
5. Computed charge transfer (F-07).
6. Smaller items: low-dose pore statistics, coverage statistics, fit uncertainties, deposited data.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: 2D iodides formed between graphene layers during low-temperature reduction | established in part |
| B-01: eight graphene-confined metal iodides | established |
| B-02: STEM establishes their structures | established |
| C-06: EELS and XANES chemical characterization | established |
| G-01: general low-temperature route | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Formation during reduction, at low temperature | 2 | Partially Supported | Major | Medium |
| A-02 | Contraction as the confining mechanism | 2 | Unsupported | Minor | Medium |
| A-03 | Interlayer contraction by about 2.5 | 1 | Supported | none | Medium |
| A-04 | Location almost exclusively in multilayer regions | 1 | Partially Supported | Minor | Medium |
| A-05 | Crystals are confined between graphene layers | 2 | Supported | none | Medium |
| A-06 | Prior CuI demonstration | 1 | Supported | none | High |
| B-01 | Eight graphene-confined iodides | 2 | Supported | none | Medium |
| B-02 | STEM establishes distinct structures | 2 | Supported | none | Medium |
| B-03 | EELS from the same crystallites | 1 | Supported | none | Medium |
| B-04 | Lattice constants agree with DFT | 1 | Supported | none | High |
| B-05 | Crystallite sizes | 1 | Supported | none | Medium |
| B-06 | Pores as a general characteristic | 2 | Unsupported | Minor | Medium |
| B-07 | Coverage of AgI and FeI2 | 1 | Partially Supported | Minor | High |
| B-08 | CuI vacancies rarely form | 1 | Unsupported | Minor | Medium |
| B-09 | BiI3 decomposes to iodine and α-Bi | 2 | Partially Supported | Minor | Medium |
| C-01 | Cr L3 assigned mainly to CrI3 | 2 | Unsupported | Minor | Medium |
| C-02 | Mn is high-spin Mn2+ | 1 | Supported | none | Medium |
| C-03 | Fe2+ component in the FeI2 lattice | 2 | Supported | none | Medium |
| C-04 | Fe2+ predominant in the bulk | 1 | Supported | none | Medium |
| C-05 | Co multiplet of octahedral Co2+ | 1 | Partially Supported | Minor | High |
| C-07 | Co spectrum resembles dihalides more than CoO | 2 | Unsupported | Minor | Medium |
| C-08 | Ni spectrum agrees with NiI2 | 2 | Supported | none | Medium |
| C-09 | Cu spectrum typical of CuI | 1 | Supported | none | Medium |
| C-06 | XANES as chemical characterization | 2 | Supported | none | Medium |
| D-01 | Shift of the 170 cm-1 feature | 1 | Supported | none | Medium |
| D-02 | DFT predicts small variations across compounds | 1 | Contradicted | Minor | High |
| D-03 | Consistency with pristine iodide Raman spectra | 2 | Unsupported | Minor | Medium |
| D-04 | Signal partly from iodine species | 1 | Supported | none | Medium |
| E-01 | Encapsulation preserves electronic properties | 2 | Partially Supported | Major | Medium |
| E-02 | CuI stays semiconducting | 1 | Supported | none | Medium |
| E-03 | Metal states at or near E_F | 1 | Supported | none | Medium |
| F-01 | Films with iodides conduct better | 1 | Supported | none | Medium |
| F-02 | Enhancement for all investigated films | 1 | Supported | none | Medium |
| F-03 | Enhanced conductance of MIx-rGO heterostructures | 2 | Partially Supported | Major | Medium |
| F-04 | Transport remains network-dominated | 1 | Supported | none | Medium |
| F-05 | Model describes the curves | 1 | Supported | none | High |
| F-06 | Lower tunnelling barrier energy | 2 | Partially Supported | Minor | Medium |
| F-07 | Charge transfer inferred from enhanced DOS | 2 | Unsupported | Minor | Medium |
| G-01 | A general low-temperature route | 2 | Partially Supported | Major | Medium |
| G-02 | Graphene gives reaction space and stabilization | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Pathiraja CS: doi:10.1103/jdxn-5lw4 | full_text | confirmed |
| C-002 | Çaha I: doi:10.1038/s42004-025-01550-x | full_text | confirmed |
| C-003 | Singh AP: doi:10.1088/0953-8984/21/18/185005 | abstract | confirmed |
| C-004 | Mustonen K: doi:10.1002/adma.202106922 | full_text | confirmed |
| C-005 | Wang W: doi:10.1021/acsnano.5c19196 | full_text | confirmed |
| C-006 | Chen Z: doi:10.1038/s41467-025-56621-3 | full_text | confirmed |
| C-007 | Occhialini CA: doi:10.1103/PhysRevX.14.031007 | full_text | confirmed |
| C-008 | Wang RP: doi:10.1021/acs.jpcc.7b06882 | full_text | confirmed |
| C-009 | Generalov AV: doi:10.1134/S1063783411030097 | abstract | unverified |
| C-010 | Xie H: doi:10.1103/PhysRevB.79.165419 | abstract | confirmed |
| C-011 | Kim SG: doi:10.1016/j.carbon.2017.09.054 | metadata | unverified |
| C-012 | Zhuo L: doi:10.1088/2053-1591/ab1a93 | metadata | unverified |
| C-013 | Shao YC: doi:10.1021/acs.jpclett.0c03476 | abstract | unverified |
| C-014 | Mellin M: doi:10.1039/d3ma90086j | metadata | unverified |

## Appendix C: Limits of this review

- Preprint versions were read for Refs. 3, 14, 19, 20 and 30; published versions were not compared. The findings on Cr XANES (C-01) rest on the preprints of Refs. 19 and 20.
- Refs. 16 and 35 were confirmed only as records; Refs. 18, 28, 33 and 38 were read as abstracts. Refs. 22-27, 31, 32, 34, 36 and 17 were not read, and the database values of Table 1 and Table 2 (Refs. 1, 2) were not checked against the databases.
- No raw data, structure files or code are available.
- Values read from figures carry about ±0.3 eV (XANES) and ±3 cm-1 (Raman).
- The fit-identifiability statement (F-06) uses curves regenerated from Table 6, not the measured data.
