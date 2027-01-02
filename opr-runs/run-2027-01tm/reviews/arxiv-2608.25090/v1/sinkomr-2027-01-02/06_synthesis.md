# Review of "Intercalation of Alkali Metal into WTe2, the Crystal Structure of A0.5WTe2 and Observation of a Metal-to-Semiconductor Transition"

| | |
|---|---|
| Paper | arXiv:2608.25090v1 |
| Notices on the paper | none found in the Crossref record of the published version (doi:10.1039/d5dt02775f); publisher page not opened |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports K, Rb and Cs intercalates A0.5WTe2, their monoclinic structures from powder X-ray diffraction, and evidence that they are narrow-gap semiconductors. The synthesis and structural results largely stand: I recomputed the interatomic distances from the tabulated coordinates and they reproduce the paper's tables, and the layer expansion and tungsten clustering are clear. The electronic conclusions are narrower than written. Temperature-dependent transport was measured only on Rb0.5WTe2, and the optical gaps of 0.43-0.45 eV depend on assuming a direct transition, although the paper's own DFT predicts indirect gaps and its cited fitting method gives 0.30 eV (Rb) and 0.09 eV (Cs) under that assumption.

**In plain language.** The authors put potassium, rubidium or caesium atoms between the layers of a metal-like material and worked out where the atoms sit; that part looks solid. They say all the new materials are semiconductors. That is shown directly for the rubidium one only. Several numbers and descriptions in the text do not match the paper's own tables and figures.

## 2. What the paper establishes

- K, Rb and Cs intercalate WTe2 to about A0.5WTe2 (A-01; ICP-OES for K and Rb, C-01; EDX for Rb, C-02).
- Layer spacing rises with cation size (B-01).
- Monoclinic P21/m structural models with rearranged layers and W4 clustering (B-02, B-05, B-07, B-10, B-11); the distortion follows from electron doping according to DFT on charged layers (B-12, F-03).
- The Li-phase cell agrees with published work (B-03).
- Rb0.5WTe2 crystals show linear I-V and thermally activated conduction (D-03).
- DFT (PBE-D3) gives gaps of 0.35-0.4 eV and gap closure under ±2 % interlayer strain for the K phase (F-01, F-04).
- Layered morphology and the crystal-growth observations (C-04, A-04), and WTe2 as a semimetal (G-05).

The handling of strongly air-sensitive solids, the instrument-resolution calibration for Rietveld refinement and the reported DFT settings are useful strengths.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Semiconducting" is measured by transport for Rb only (G-01, G-02)

The abstract says "All synthesized compounds display semiconducting behavior", meaning the K, Rb and Cs phases it names. Temperature-dependent conductivity was measured only for Rb0.5WTe2 (p7). K and Cs rest on an optical absorption edge and DFT gaps, which point the same way but do not measure conduction behaviour. The semimetallic starting state is established literature [C-004] and agrees with the paper's own DFT for neutral WTe2, so the metal-to-semiconductor change is credible for Rb; a pristine control would strengthen it but is not required for that. A similar change on lithiation was observed in situ [C-002]. A study the paper does not cite reports metallic, superconducting K_xWTe2 made in liquid ammonia [C-006]; that product keeps the parent cell without expanding, so it is a different material, but it shows that potassium uptake alone does not decide the electronic class. A narrower statement stands: Rb0.5WTe2 crystals conduct by an activated process, unlike reported WTe2; K and Cs phases are predicted and optically indicated to be gapped. Resolution: R(T) on K and Cs samples.

#### I-2: The optical gap values rest on an assumed transition type (E-02, E-03)

The text says both analyses fail for an indirect transition because of limits in the formalisms (p9). The cited method defines indirect gaps too, Eg = E0 - n·dE with n = 4.3 [C-003]. With the paper's own parameters that is 0.459 - 4.3×0.036 = 0.30 eV for Rb and 0.454 - 4.3×0.086 = 0.085 eV for Cs. The authors could reply that the factor 4.3 magnifies a width that varies between samples, and p10 does say that any rigid direct or indirect assignment is challenging. Yet p9 presents the direct values as the gaps and compares them with transport and DFT. The constants were calibrated on Si, Ge and GaAs, so neither assignment is secure here, and the direct gaps have no uncertainties and no pristine-WTe2 reference spectrum. What stands is an absorption edge centred near 0.45 eV. Resolution: a reference spectrum, all fit parameters and Tauc plots, and an independent test of edge character.

## 4. Minor and cosmetic points

Internal numerical and descriptive errors:
- The 0.476 eV "activation barrier" is 2Ea; my refit of Fig. 12 gives Ea = 0.238 ± 0.010 eV (read-off and fit scatter only), and 2Ea ranges 0.44-0.58 eV with fit window (D-04).
- Fig. 12 plots log σ ≈ -7.6 "in S·m-1" at 300 K; the text gives 24.3 mS/m, log = -1.6 (D-01). No crystal dimensions are given; the symbol ρ is used for conductivity.
- p8 says DFT significantly overestimates the indirect K gap and invokes charged vacancies, but no experimental indirect K gap is reported and p9 says DFT agrees closely with 0.431 eV (direct) (F-02).
- Cs: 0.4542 - 0.3×0.0859 = 0.428 eV, not 0.440 eV (E-04).
- One alkali site is six-coordinate, not eight (Rb2: next Te after 3.67 Å is at 4.66 Å) (B-08).
- At 2θ = 9.91°, d = 8.918 Å, not 8.9815 Å; the expansion is about 1.96 Å (C-05).
- U(eq) labelled pm2 (values are Å2 scale); some esds implausibly small (B-09).
- Photocurrent bias is 1 V in the methods and 0.2 V in text and caption; temperature range 20-300 K vs 75-300 K.

Evidence gaps:
- The photocurrent fits semiconducting conduction but may not be independent evidence: a temperature rise of about 31 K (250 to 281 K, using Ea = 0.238 eV) would give the whole 3.4-fold rise, and the two time components are not assigned (D-05, D-06). This calculation assumes the activated law holds under illumination.
- "Decreasing currents for decreasing voltages" does not indicate a semiconductor (D-02).
- No data shown for failed direct routes, decomposition above 100 °C, batch reproducibility, strained pristine WTe2 (A-02, A-03, E-01, F-05).
- K and Cs morphology and Cs composition not shown (C-03); water co-intercalation inferred (C-05).
- Strain as the cause of the broad edge (E-06); cluster electron assignment not tested by bonding analysis (B-13).
- Device and storage potential untested (G-03).
- Prior-work statements: Muscher did refine W and Te positions (B-04); the 0.392 eV value was not found in the accepted manuscript read, and Wang computes 0.14 eV (G-04).
- DFT: treatment of spin-orbit coupling is not stated.

## 6. References

Muscher 2021 [C-001] and Wang 2022 [C-002] support their use in part; Zanatta 2019 [C-003] supports the formula but not the stated failure for indirect gaps; Ali 2014 [C-004] supports the semimetal baseline; Mar 1992 [C-005] could not be accessed. Zhu 2018 [C-006] is relevant and uncited. Most other references were not checked: the list prints no identifiers, and they are background.

## 7. Methods

Powder diffraction: sound cells and positions, with reporting errors. Composition: good for K and Rb. Transport: activated behaviour clear; two-probe, no geometry or sample count. Optical analysis: the weakest link. DFT: clearly reported, SOC not stated. Data: crystallography deposited; transport and spectra on request.

## 8. What would settle the open questions

No finding is Critical. In order of decisiveness:
1. R(T) (preferably four-probe) on K0.5WTe2, Rb0.5WTe2, Cs0.5WTe2 and, as a control, pristine WTe2, with phase checks on the measured specimens.
2. DRIFT of pristine WTe2, all fit parameters and Tauc plots, and an independent determination of direct or indirect character.
3. Crystal dimensions and corrected Fig. 12 units; Ea and 2Ea with uncertainties.
4. Modulated or power-dependent photoresponse.
5. CIF-checked Tables S2-S4 and corrected text items in section 4.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: K, Rb, Cs intercalates A0.5WTe2 | established |
| B-01: spacing grows with cation size | established |
| B-02: structures solved and refined | established |
| B-10: symmetry lowering to P21/m | established |
| B-11: W4 chain distortion | established |
| E-03: optical gaps 0.43-0.45 eV | established in part |
| F-01: DFT indirect gaps 0.35-0.4 eV | established |
| G-01: all compounds are narrow-gap semiconductors | established in part |
| G-02: metal-to-semiconductor transition | established in part |
| D-03: Rb0.5WTe2 transport is activated | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Intercalation into A0.5WTe2 | 2 | Supported |  | High |
| A-02 | Direct and vapour routes give mixtures | 1 | Unsupported | Minor | Medium |
| A-03 | Decomposition above 100 °C | 1 | Unsupported | Minor | Medium |
| A-04 | Low-temperature crystal growth conditions | 1 | Supported |  | Medium |
| B-01 | Layer spacing grows with cation size | 1 | Supported |  | High |
| B-02 | Structures of the K, Rb, Cs phases | 2 | Supported |  | Medium |
| B-03 | Li phase cell agrees with Muscher | 1 | Supported |  | High |
| B-04 | Muscher lacked a fully refined structure | 1 | Partially Supported | Minor | Medium |
| B-05 | Layers preserved and shifted | 2 | Supported |  | Medium |
| B-06 | Chains aligned along b | 1 | Supported |  | High |
| B-07 | Honeycomb arrangement of alkali ions | 2 | Supported |  | Medium |
| B-08 | Both alkali sites eight-coordinate | 1 | Contradicted | Minor | High |
| B-09 | Refinement parameters as tabulated | 1 | Partially Supported | Minor | High |
| B-10 | Symmetry lowering to P21/m | 2 | Supported |  | Medium |
| B-11 | Tungsten chain distortion | 2 | Supported |  | High |
| B-12 | Distortion driven by added electrons | 2 | Supported |  | Medium |
| B-13 | Cluster electron counting | 1 | Partially Supported | Minor | Medium |
| C-01 | ICP-OES/TXRF composition of K and Rb | 1 | Supported |  | Medium |
| C-02 | EDX composition of Rb phase | 1 | Supported |  | Medium |
| C-03 | Same morphology and composition for K, Cs | 1 | Partially Supported | Minor | High |
| C-04 | Platelet morphology reflects layers | 1 | Supported |  | High |
| C-05 | Stepwise water co-intercalation | 1 | Partially Supported | Minor | Medium |
| D-01 | Ohmic I-V and conductivity value | 1 | Partially Supported | Minor | High |
| D-02 | I-V shape indicates semiconductor | 1 | Unsupported | Minor | High |
| D-03 | Rb0.5WTe2 crystals are semiconducting | 2 | Supported |  | Medium |
| D-04 | Activation barrier 0.476 eV | 2 | Partially Supported | Minor | High |
| D-05 | Photoresponse proves semiconducting behaviour | 2 | Partially Supported | Minor | Medium |
| D-06 | Two components: carriers then heating | 2 | Unsupported | Minor | High |
| E-01 | Edge energy constant, slope varies by batch | 1 | Unsupported | Minor | High |
| E-02 | Indirect analysis fails for formal reasons | 2 | Contradicted | Major | Medium |
| E-03 | Optical gaps of 0.43-0.45 eV | 2 | Partially Supported | Major | High |
| E-04 | Cs gap value | 1 | Contradicted | Minor | High |
| E-05 | Gaps agree with transport and DFT | 2 | Partially Supported | Minor | Medium |
| E-06 | Broad edge is strain-susceptible band structure | 2 | Unsupported | Minor | Medium |
| F-01 | DFT gaps of the three phases | 1 | Supported |  | Medium |
| F-02 | DFT overestimates K gap; vacancies | 2 | Unsupported | Minor | High |
| F-03 | Charged layers reproduce the distorted structure | 1 | Supported |  | Medium |
| F-04 | Strain drives gap closure | 1 | Supported |  | Medium |
| F-05 | Pristine WTe2 behaves similarly under strain | 1 | Unsupported | Minor | Medium |
| G-01 | All compounds are narrow-gap semiconductors | 2 | Partially Supported | Major | Medium |
| G-02 | Metal-to-semiconductor transition observed | 2 | Partially Supported | Major | Medium |
| G-03 | Potential for devices and storage | 1 | Unsupported | Minor | Medium |
| G-04 | Lithium precedent: gap of 0.392 eV and CDW | 1 | Partially Supported | Minor | Medium |
| G-05 | WTe2 is semimetallic | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Muscher et al., Adv. Mater. 2021 | full_text (accepted manuscript) | confirmed |
| C-002 | Wang et al., Adv. Mater. 2022 | full_text (arXiv) | confirmed |
| C-003 | Zanatta, Sci. Rep. 2019 | full_text | confirmed |
| C-004 | Ali et al., Nature 2014 | full_text (arXiv) | confirmed |
| C-005 | Mar et al., J. Am. Chem. Soc. 1992 | metadata | unverified |
| C-006 | Zhu et al., Nano Lett. 2018 | full_text (arXiv) | confirmed |
| C-007 | Toby, Powder Diffr. 2006 | full_text | confirmed |

## Appendix C: Limits of this review

- Not opened: CCDC entries and CIFs; the publisher's article page and ESI (www.rsc.org refused by the session's network settings); DFT input files; Muscher SI; Wang correction; Mar 1992; most background references, including refs 29-31 and 99-102.
- Sources C-001, C-002, C-004, C-006 were read as repository or preprint versions.
- A web search and a Crossref title query returned titles of records linked to the published version; no review content was opened.
- Values read from Figs 11-13 carry the read-off uncertainties in the extraction.
- Only arXiv v1 was reviewed; the published version may differ.
