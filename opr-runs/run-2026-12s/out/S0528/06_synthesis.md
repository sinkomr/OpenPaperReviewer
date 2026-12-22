# Review of "Interfacial origin of magnetic compensation and topological-like Hall effect in crystalline lutetium iron garnet thin films."

| | |
|---|---|
| Paper | arXiv:2610.25965, v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that Gd diffuses from an SGGG substrate into pulsed-laser-deposited Lu3Fe5O12 (LuIG) films, that this produces magnetic compensation near 50 K, and that humps in the Hall signal of Pt/LuIG, which change with film thickness, may reflect Dzyaloshinskii-Moriya interaction (DMI). What holds: an interfacial region containing Gd (B-02), a Hall sign reversal with a coercivity maximum near 50 K in the 3 nm device (D-04), and clear humps in the Hall loops of several films (E-01). What is not shown: that the humps come from a Gd composition gradient and DMI (E-11), because nothing measured connects them; this stands only as a possibility. Some summary plots also disagree with each other or with the raw loops (E-07, E-03), and the samples used for Hall transport were never structurally characterised.

**In plain language.** The authors grew very thin magnetic films and found that atoms from the underlying crystal leak into the bottom few nanometres. In the thinnest film the electrical signal flips near 50 K, as expected when two opposing magnetic contributions cancel. Unusual bumps in the signal at room temperature are real, but the paper does not show what causes them. Some summary graphs disagree with the raw curves they are drawn from.

## 2. What the paper establishes

- Coherent epitaxy of the 20 nm film on SGGG with in-plane lattice matching and no visible dislocations (A-07, A-09), and strain values that follow from Table 1 relative to bulk (A-08).
- Gd accompanies Fe a few nm above the interface, consistent with published interdiffusion on Gd garnets (B-02).
- Room-temperature Ms of 90 kA/m for 20 nm (C-02), g = 1.99 (C-05), a net perpendicular anisotropy by FMR in Pt/7 nm (C-07), and a damping upper bound for 20 nm (C-09). The FMR analysis states fit uncertainties and says where it gives only a bound.
- In the 3 nm device, Hall sign reversal between 40 and 60 K together with a coercivity peak (D-04).
- Non-monotonic Hall features well above noise (E-01), with an onset temperature that rises with thickness (E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The humps are not shown to come from a Gd-gradient DMI (E-11)

No DMI value, chiral texture or image is measured, and no film with the Gd profile removed or altered is compared at fixed thickness. Thickness changes Gd fraction, compensation behaviour, anisotropy and Curie behaviour together. Similar Hall anomalies arise in Pt/garnet structures with buffer layers [C-017] and from inhomogeneous or multi-component anomalous Hall signals [C-018, C-019]; non-collinear states near compensation are another route [C-012]. A composition gradient does break inversion symmetry, but the AHE data do not show that it matters here. The text in Sec. 2.4 asks for imaging and further study, yet the abstract says the measurements "reveal" the link. Narrower statement established: the films have a Gd gradient that could in principle contribute to DMI. Resolution: equal-thickness films with and without Gd diffusion, a direct DMI measurement and magnetic imaging.

#### I-2: Summary plots disagree with the raw Hall loops (E-07, E-06)

With the 3 nm Pt layer, 1 mOhm is 0.3 nOhm cm. For 3 nm at 290 K this reproduces Fig. 5c (0.35 against 0.38). For 8 nm at 300 K the hump in Fig. S4a is 3.3±0.3 mOhm above saturation, or 1.0 nOhm cm, where Fig. 5c plots 3.2; the full swing gives only 2.5. Fig. 4e shows a 3 nm hump at 240 K where Fig. 5c plots zero. The ordering 8 nm > 3 nm survives (factor about 3), but the size of the thickness trend and the 15 nm point do not. A mislabelled scale bar in Fig. S4a would also explain the 8 nm mismatch. The conversion used is not stated. Resolution: publish raw loops for all temperatures, the conversion, and the residuals.

#### I-3: Compensation is measured in one device and its general cause is inferred (D-02, D-06, D-01)

The 3 nm Hall device shows the signature, but has no structural or compositional data, and no Gd-free control exists. The 8 and 15 nm Hall devices show no coercivity anomaly at 50 K. In the 20 nm magnetometry, Ms has a minimum and then recovers; a Gd layer rigidly exchange-coupled to the LuIG would instead give a monotonic fall on cooling (calculation in D-02, with an assumed exchange stiffness). The paramagnetic substrate signal is estimated at about 200 times the film signal at 20 K and 20 mT (assumed 0.5 mm substrate), and the subtraction is not described, so the depth of the minimum cannot be checked. Narrower statement established: a compensation-like reversal in the 3 nm device, plausibly Gd-related, and a coercivity maximum near 50 K in the 20 nm film. Resolution: bare-substrate data and raw loops; PNR or XMCD depth profiles; a Gd-free control.

#### I-4: Perpendicular anisotropy is not shown to be strain-enhanced (C-04, F-01)

Table 2 gives positive Meff (no net perpendicular anisotropy) for the bare 20 nm film, against the statement that strain is stronger than shape anisotropy. The strain is nearly the same in all three FMR samples, while adding Pt changes Hu from about 97 to 152 mT. The anisotropy is measured; its strain origin is untested. Resolution: a strain series.

#### I-5: No damping data exist for a 3 nm film (F-02)

FMR covers 7 and 20 nm only. The conclusion's "down to 3 nm" has no measurement behind it. Resolution: FMR on a 3 nm film, or limit the statement to 7 nm.

## 4. Minor and cosmetic points

- The 3 nm layer thickness is not shown by a profile; Sec. 2.1 itself gives 3 to 4 nm from XRR (B-03).
- The 3 nm phase map (Fig. 5b) shows signal out to 1 T at 340-350 K where Fig. 5c gives zero at 350 K (E-03).
- The thickness data do not exclude an interfacial mechanism (E-09).
- 7 nm XRD shows no clear fringes or resolved peak, against text and caption (A-05); its c value cannot be read (A-06).
- RHEED caption names a 7 nm pattern that is the substrate panel (A-01); AFM roughness not quoted (A-02); only the (444) window shown (A-04).
- Atom counts are per primitive cell; Fig. 1a labels Fe(d) as 2+ (A-10).
- Composition formula and Ga content not determined (B-04); XRR parameters missing (B-01).
- The Gd layer alone cannot plausibly explain the 20 nm Ms deficit: even a zero-moment 3.5 nm layer leaves about 115 kA/m against 90 measured (C-03).
- 19.4/113 is 17 %, not 15 % (C-06). Loops do not clearly support the FMR anisotropy for Pt/7 nm (C-01, C-08). The doubling of damping with Pt is about 1.8 standard uncertainties (C-10).
- Fig. 4f at 240 K disagrees with the loop in Fig. 4e (D-09).
- Ding et al. exclude compensation as the cause of their sign change, opposite to the use made of ref 5, and ref 12's films are on Gd-free Nd3Ga5O12 (D-07). Ref 25 concerns bulk garnets (D-08).
- Gaussian curves have no parameters (E-05); the single-tanh residual is not by itself topological (E-02); the DMI hypothesis is labelled speculation (E-10).
- Pt evaporation rate printed as "xx"; refs 29, 32, 40 are web-page titles; stray "Guo PRM 2022" citation; data only on request.

## 5. Concerns raised at intake

None (standard review; the run was not interactive).

## 6. References

Supports the use made: 4, 21, 22 (interdiffusion), 32 (g), 39, 45 (thickness trend). Supports in part: 12, 35 (different cause of compensation), 25 (bulk), 26, 28 (attributes low Ms to Ga), 36, 40, 46, 47. Contradicts: 5. Could not be settled from the abstract: 18. Sources read only as abstracts: 4, 5, 18, 21, 25, 26, 37, 38, 40, 46, 47.

## 7. Methods

Structural work on 7 and 20 nm and the FMR analysis are sound within their scope. Gaps: no overlap between Hall samples and characterised samples; undescribed substrate subtraction; no stated R-to-resistivity conversion or fit parameters; no controls or replicates; no multi-component AHE analysis.

## 8. What would settle the open questions

1. Raw and residual Hall curves for every device and temperature with the conversion formula (smallest set, with item 2, for the Gd-DMI finding and the plot conflicts).
2. Films of equal thickness with and without Gd diffusion, with a direct DMI measurement and imaging.
3. XRR, EELS profile and magnetometry on the Hall samples.
4. Bare SGGG magnetometry under the same protocol.
5. Strain series; FMR on 3 nm.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: Gd-containing interfacial layer | established |
| D-01: Ms dip and Hc peak, 20 nm | established in part |
| D-02: layer gives compensation near 50 K | established in part |
| D-04: Hall sign change, 3 nm | established |
| D-06: direct proof of Gd origin | established in part |
| E-01: non-monotonic AHE features | established |
| E-06: magnitude falls with thinner films | established in part |
| E-11: Gd gradient breaks symmetry, DMI | established in part (as a possibility only) |
| F-01: strain-induced PMA | established in part |
| F-02: low damping down to 3 nm | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | RHEED growth mode | 1 | Partially Supported | Minor | Medium |
| A-02 | AFM flatness | 1 | Partially Supported | Minor | Medium |
| A-03 | XRR roughness | 1 | Supported | none | Medium |
| A-04 | Only (hhh) reflections | 1 | Partially Supported | Minor | High |
| A-05 | Laue fringes | 1 | Contradicted | Minor | High |
| A-06 | OOP lattice parameter below bulk | 1 | Partially Supported | Minor | Medium |
| A-07 | Pseudomorphic growth | 1 | Supported | none | High |
| A-08 | Strain signs | 1 | Supported | none | Medium |
| A-09 | No dislocations | 1 | Supported | none | Medium |
| A-10 | Atoms per unit cell | 1 | Partially Supported | Cosmetic | Medium |
| B-01 | XRR interfacial layer | 1 | Partially Supported | Minor | Medium |
| B-02 | Gd-containing layer from diffusion | 2 | Supported | none | Medium |
| B-03 | 3 nm thickness | 2 | Partially Supported | Minor | Medium |
| B-04 | Composition (Lu,Gd)3Fe5O12 | 2 | Partially Supported | Minor | Medium |
| C-01 | Loop similarity shows PMA | 2 | Partially Supported | Minor | High |
| C-02 | Ms below bulk | 1 | Supported | none | Medium |
| C-03 | Ms deficit from the Gd layer | 2 | Partially Supported | Minor | Medium |
| C-04 | PMA owed to strain, stronger than shape anisotropy | 2 | Contradicted | Major | High |
| C-05 | g factor | 1 | Supported | none | High |
| C-06 | Meff as fraction of Ms | 1 | Partially Supported | Cosmetic | High |
| C-07 | Net PMA with Pt | 2 | Supported | none | Medium |
| C-08 | FMR agrees with loops | 1 | Unsupported | Minor | Medium |
| C-09 | Damping upper bound, 20 nm | 1 | Supported | none | High |
| C-10 | Spin pumping doubles damping | 2 | Partially Supported | Minor | Medium |
| D-01 | Ms dip and Hc peak at 50 K, 20 nm | 2 | Partially Supported | Major | Medium |
| D-02 | Gd layer gives rise to compensation near 50 K | 2 | Partially Supported | Major | Medium |
| D-03 | Bulk LuIG keeps total Ms finite | 2 | Partially Supported | Minor | Medium |
| D-04 | Hall sign change and Hc peak, 3 nm | 2 | Supported | none | High |
| D-05 | No sign change in 15 nm | 2 | Partially Supported | Minor | Medium |
| D-06 | Direct proof of Gd-induced compensation | 2 | Partially Supported | Major | High |
| D-07 | Cited reports of unexpected compensation | 1 | Contradicted | Minor | High |
| D-08 | Gd content tunes compensation | 1 | Partially Supported | Cosmetic | Medium |
| D-09 | Fig. 4f amplitude versus loops | 1 | Contradicted | Minor | Medium |
| E-01 | Non-monotonic features in AHE loops | 1 | Supported | none | High |
| E-02 | Residual from tanh fit | 2 | Partially Supported | Minor | High |
| E-03 | Phase diagram of Fig. 5b | 2 | Contradicted | Minor | High |
| E-04 | Onset shifts up with thickness | 2 | Supported | none | Medium |
| E-05 | Gaussian fits | 1 | Partially Supported | Minor | Medium |
| E-06 | Magnitude falls with decreasing thickness | 2 | Partially Supported | Major | Medium |
| E-07 | Plotted maxima in Fig. 5c | 2 | Contradicted | Major | Medium |
| E-08 | Previous inverse dependence | 1 | Supported | none | Medium |
| E-09 | Not purely interfacial | 2 | Unsupported | Minor | Medium |
| E-10 | Strain and inhomogeneity may stabilise DMI | 2 | Unsupported | Minor | Medium |
| E-11 | AHE reveals Gd-gradient inversion-symmetry breaking and DMI | 2 | Partially Supported | Major | Medium |
| E-12 | No previous DMI observation in LuIG | 2 | Supported | none | Low |
| F-01 | Strain-induced PMA enhancement | 2 | Partially Supported | Major | Medium |
| F-02 | Low damping down to 3 nm | 2 | Partially Supported | Major | High |
| F-03 | Appealing for applications | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ding et al., Anomalous Hall effect in magnetic insulator heterostructures: contributions from spin-Hall and magnetic-proximity effects, Phys. Rev. B 104, 224410 (2021) | abstract | confirmed |
| C-002 | Shao et al., Exploring interfacial exchange coupling and sublattice effect in heavy metal/ferrimagnetic insulator heterostructures, Phys. Rev. B 99, 104401 (2019) | full_text | confirmed |
| C-003 | Soares et al., Compensation-like temperature and spin-flip switch in strained thulium iron garnet thin films, ACS Appl. Nano Mater. 8, 14567 (2025) | full_text | confirmed |
| C-004 | Yamagishi et al., Ferrimagnetic order in the mixed garnet (Y1-xGdx)3Fe5O12, Philos. Mag. 85, 1819 (2005) | abstract | confirmed |
| C-005 | Roos et al., Magnetization and antiferromagnetic coupling of the interface between a 20 nm Y3Fe5O12 film and Gd3Ga5O12 substrate, Phys. Rev. Mater. 6, 034401 (2022) | abstract | confirmed |
| C-006 | Mitra et al., Interfacial origin of the magnetisation suppression of thin film yttrium iron garnet, Sci. Rep. 7, 11774 (2017) | full_text | confirmed |
| C-007 | Kumar et al., Positive exchange bias and inverted hysteresis loop in Y3Fe5O12/Gd3Ga5O12, Phys. Rev. B 103, 064421 (2021) | abstract | confirmed |
| C-008 | Gomez-Perez et al., Synthetic antiferromagnetic coupling between ultrathin insulating garnets, Phys. Rev. Applied 10, 044046 (2018) | full_text | confirmed |
| C-009 | Jermain et al., Low-damping sub-10-nm thin films of lutetium iron garnet grown by molecular-beam epitaxy, Appl. Phys. Lett. 109, 192408 (2016) | full_text | confirmed |
| C-010 | Shao et al., Topological Hall effect at above room temperature in heterostructures composed of a magnetic insulator and a heavy metal, Nat. Electron. 2, 182 (2019) | full_text | confirmed |
| C-011 | Ahmed et al., Spin-Hall topological Hall effect in highly tunable Pt/ferrimagnetic-insulator bilayers, Nano Lett. 19, 5683 (2019) | full_text | confirmed |
| C-012 | Loyal et al., Emergence of a spin Hall topological Hall effect in the noncollinear phase of terbium-iron garnet, Phys. Rev. Materials 10, 054417 (2026) | full_text | confirmed |
| C-013 | Ahamed et al., Strain-induced reduction of centrosymmetry in rare-earth iron garnet thin films, Adv. Electron. Mater. 11, 2400735 (2025) | abstract | confirmed |
| C-014 | Ahamed et al., Spin wave perturbation in rare-earth iron garnet thin films with epitaxial strain relaxation, APL Mater. 13, 041114 (2025) | abstract | corrected |
| C-015 | Krishnia et al., Spin-orbit coupling in single-layer ferrimagnets, Phys. Rev. Applied 16, 024040 (2021) | abstract | confirmed |
| C-016 | Liang et al., Gradient-induced Dzyaloshinskii-Moriya interaction, Nano Lett. 22, 10128 (2022) | abstract | confirmed |
| C-017 | Lee et al., Investigation of the role of rare-earth elements in spin-Hall topological Hall effect in Pt/ferrimagnetic-garnet bilayers, Nano Lett. 20, 4667 (2020) | abstract | confirmed |
| C-018 | Kimbell et al., Challenges in identifying chiral spin textures via the topological Hall effect, Commun. Mater. 3, 19 (2022) | full_text | confirmed |
| C-019 | Gerber, Interpretation of experimental evidence of the topological Hall effect, Phys. Rev. B 98, 214440 (2018) | full_text | confirmed |
| C-020 | Xu et al., Tailoring Dzyaloshinskii-Moriya interaction and spin-Hall topological Hall effect in insulating magnetic oxides by interface engineering, Adv. Sci. 11, 2403852 (2024) | abstract | confirmed |
| C-021 | Lee et al., Probing the source of the interfacial Dzyaloshinskii-Moriya interaction responsible for the topological Hall effect in metal/Tm3Fe5O12 systems, Phys. Rev. Lett. 124, 107201 (2020) | abstract | confirmed |
| C-022 | Erratum to Phys. Rev. Lett. 124, 027203 (2020), Phys. Rev. Lett. 128, 049902 (2022) | abstract | confirmed |

## Appendix C: Limits of this review

Values read from figures are from the embedded images (about 180-220 dpi), with the reading uncertainties stated. The substrate-signal and exchange estimates use assumed substrate thickness, Gd content and exchange stiffness. Several sources were read as abstracts only (section 6); the Ding et al. repository copy was blocked by network settings. Ref 29 (title only) and background references were not read. Raw data were not available. Statements marked recalled (crystallography of the garnet cell, sign of magnetoelastic anisotropy) rest on no opened source.
