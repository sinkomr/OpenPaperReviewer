# Review of "Electronic structure and anisotropic magnetotransport in the topological kagome ferromagnet MgMn6Sn6"

| | |
|---|---|
| Paper | arXiv:2609.23699, version v1 |
| Notices on the paper | none found on the arXiv abstract page (2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

A version of this paper was registered with Physical Review Research on 2026-12-24 (doi:10.1103/h3jq-t1pz). It could not be opened in this run. This review covers arXiv v1 only, and some points may have changed in the published text.

## 1. Summary

The paper reports magnetization, magnetoresistance (MR), X-ray magnetic circular dichroism (XMCD), photoemission (ARPES) and density-functional results on MgMn6Sn6 crystals. The magnetic basics hold: ordering near 295 K, clear easy-plane anisotropy, and positive MR of about 41% (field in plane) and 28% (field along c) at 12 T (B-01, B-02, D-03, D-04). Much of what is built on them does not hold as written. The most important reason is that nothing measured or calculated links the transport to the kagome electronic structure (G-02): ARPES resolves no individual bands, no transport calculation or Fermi pocket is shown, and the theory cited for the linear-MR reading supports only that such bands exist, not that they cause the MR (D-10). Several statements also disagree with the paper's own figures: the XMCD moments against its magnetization, the angle-scan amplitude against its field sweeps, and the rotation axis against its data.

**In plain language.** The team measured how a layered magnetic metal responds to magnetic fields and took pictures of its electron energies. The magnetic measurements are convincing. The claim that the field-dependent resistance is explained by special "kagome" electron bands is not shown. Some numbers in the paper also do not agree with each other.

## 2. What the paper establishes

- Ferromagnetic order near 295 K with easy-plane anisotropy larger than shape alone can explain (B-01, B-02, B-03). Independent neutron, magnetization and resonance work agrees.
- Metallic crystals with a resistivity ratio of about 34 (A-03).
- Positive, unsaturated MR to 12 T of about 41% and 28% for the two field directions, consistent between two figures (D-03, D-04), and nearly linear for field angles 90° to 45° (D-09).
- A 180°-periodic angular MR that is not a pure cos 2θ, with a sign change by 50 K (E-02, E-09).
- A calculated band crossing at K (F-01). No earlier ARPES on this compound was found (G-04, weak negative search).

Sound practice shown: MR is symmetrized and the formula given; two field geometries and four temperatures are compared; DFT settings are stated; the paper says plainly that its ARPES cannot assign individual bands.

## 3. Main problems

### 3.1 Critical

#### I-1: No demonstrated link to the kagome electronic structure (G-02)

The abstract says the results "establish the connection" to the kagome-derived electronic structure. The only bridge offered is an argument that the linear MR comes from Dirac-like states (I-3), which fails. The paper itself says the linear crossing and van Hove singularity cannot be established by its ARPES (Sec. VIII). Magnetization, transport, ARPES and DFT are reported side by side. A Boltzmann MR calculation from the computed Fermi surface, or quantum oscillations identifying the carriers, would test the link. The Conclusion (Sec. IX) does not repeat the electronic-structure link, which makes the fix simple: remove the clause from the Abstract. What remains of that sentence, anisotropy and transport, is judged separately (G-01).

### 3.2 Major

#### I-2: Abstract's description of the low-field MR and anisotropy link (D-01, D-02, G-01)

Fig. 3(a) shows no negative in-plane MR at 2 or 5 K; only the 9 K curve dips, by about 2% below roughly 1 T. "Predominantly negative" therefore does not describe the data at low temperature. The narrower statement, a small negative in-plane MR at 9 K, stands, and an independent study sees negative MR only below saturation [C-001]. Out of plane, Fig. 4(b) is curved below 2 T but Fig. 3(b), nominally the same configuration, is nearly linear to its kink near 2.3 T. That kink does track the saturation field. The 12 T anisotropy is not shown to be magnetic in origin, since the moments are then aligned with the field in every direction.

#### I-3: The linear-MR explanation (D-07, D-08, D-10)

A resistivity ratio of 34 does not test for inhomogeneity, and the paper itself suggests Sn inclusions. Quantum linear MR needs small, light pockets near the quantum limit [C-011, C-012]; none is shown. Reviewer's estimate, assuming a carrier density of 1e28 per m3 (range 3e27 to 3e28) and ρ = 5 µΩ·cm: mobility about 0.0125 m2/Vs, so ωcτ at 12 T is about 0.15 (0.05 to 0.5), which is semiclassical. A small high-mobility pocket could escape this average; Hall data or oscillations would show it. Ref. [15], cited as support, shows Mn kagome Dirac-like bands largely independent of the rare earth, but does not treat MR; it concludes that "the most pronounced 2D kagome-derived topological band features bear little relevance to transport in RMn6 Sn6" [C-007], arguing about the anomalous Hall effect in related rare-earth compounds.

#### I-4: Angle-dependent MR amplitude against the field sweeps (E-03)

The 12 T ends of the Fig. 4(b) sweeps imply ρ(θ)/ρ(0°) − 1 of about 10% at 90° and 7% at 30°. Fig. 4(c) shows 7% and 3.4%. The paper defines neither the angular MR nor whether the two data sets come from one mounting.

![ADMR computed from field sweeps against the rotation scan](figures/admr_vs_sweeps.png)

*The two data sets should coincide. Redrawn by the reviewer from values digitized from Fig. 4(b) and 4(c) of Swain et al., arXiv:2609.23699v1; error bars are the reading uncertainty of the sweeps.*

Raw ρ(θ) with ρ(H) points from one mounting, and a stated definition of the angular MR, would settle this. Two related points on the same data are Minor (section 4).

#### I-5: XMCD moments and what they say about spin-orbit coupling (C-01, C-02, C-03, C-04)

At H∥c and 1.1 T, XMCD gives 0.41 µB/Mn (253 K) where Fig. 2(c) reads 1.29 ± 0.1 µB/Mn (250 K), and 0.26 against 0.66 at 300 K. The paper says the first is "slightly less" and that the moments agree with magnetization. The L3 and L2 lines show multiplet structure, which surface MnO-like layers also produce in another Mn material [C-015]; no surface preparation is described. Correction for the 0.7 polarization is not stated (if missing, moments rise by 1.4, still under half of bulk). The sum-rule arithmetic itself reproduces. A role for spin-orbit coupling is independently supported by the anisotropy [C-002], but the 9.6% ratio is not a secure measure of it. Surface oxidation is a hypothesis here: an O K-edge spectrum and an in-situ cleaved surface would confirm or refute it.

#### I-6: ARPES agreement with theory and bulk origin (F-03, F-04, F-05, F-07)

Maps near the Fermi level show a six-lobed, very uneven intensity envelope. Calculated contours and bands are far denser than anything resolved, and the calculation's strongest contour at Γ falls where the data are weak. No k⊥ value, extracted dispersion or overlay is given [C-023]. What stands is hexagonal symmetry and a matching momentum and energy window. Bulk origin is not tested.

## 4. Minor and cosmetic points

- Geometry (E-01, E-04): the 90° and 0° sweeps reproduce the H∥y and H∥z data, so the field turned about the current axis, not "about the y-axis". The field is then perpendicular to the current at every angle, and the current-field angle cannot be the source of the twofold term. The paper's other reading, magnetic anisotropy, carries its conclusion.
- Harmonics (E-05): rotating from c into the ab plane, symmetry requires only ρ(θ) = ρ(180° − θ) = ρ(180° + θ), so a cos 4θ term is allowed. The curves are close to |sin θ|, whose series has fourth and sixth harmonics of 0.20 and 0.086 times the second; the plotted fit has 0.23 and 0.07. No separate fourfold mechanism is needed, although why the curve has this shape is open.
- The drop in Fig. 1(f) below 5 K is about 70%, not "weak" (A-04). If it applied to the MR crystals, the 2 K MR would be several hundred percent; it is not, so the crystal or the zero-field reference differs. Residual Sn is plausible but untested (A-05).
- Fig. 2(c) saturates by about 2.5 T, so H∥c does not "remain unsaturated" (B-04).
- 50 and 100 K are not close to TC (D-05). The below-saturation mechanism is not separated (D-06).
- The sixfold angular term cannot be tied to in-plane anisotropy from this rotation (E-06). A0 is the angle average, not a zero-field quantity (E-07). The minima in Fig. 4(c) are cusps, not "broad".
- Refs. [9] and [44] do not report the fourfold term they are cited for in the text searched (E-08).
- The van Hove singularity is not identified in the DFT plot (F-02). The ARPES band bottom is not located by a line-shape analysis (F-06). A short unexplained line near −0.85 eV appears in Fig. 6(a,b).
- SOC's effect on the bands is not shown (G-03). The paper's own Ref. [16] adds four compounds to the ARPES list (G-05).
- Structure type should read HfFe6Ge6 (A-01). Single-image phase purity is limited (A-02). The Fig. 5 caption calls the calculated panels "(b)"; they are (f–j). The reference list titles Ref. [40] "HoMn6Sn6"; it is HoMn6Ge6.
- Supplement-only results could not be judged (A-06, C-05).
- The Note added cites work finding non-collinear in-plane order in this compound [C-001]; how it bears on the DFT's collinear moments is not discussed.

## 6. References

Support their use: [46], [22], [12], [16], [42], [43], [32]. In part: [15], [40], [39], [41], [38]. Does not support: [9], [44]. Could not access well enough: [21], [23], [33], [37], [45]. Other references were checked for their records only, not their content.

## 7. Methods

Magnetometry is sound. Resistivity: crystals are not identified per measurement. XMCD: surface, polarization correction, dipole term and uncertainties are missing. Transport: symmetrization is stated and 12 T values agree across figures, but geometry, angular-MR definition and carrier data are lacking. ARPES: no k⊥ or extracted dispersions. DFT: settings stated; no calculated moment or feature identification. Data are "on request"; no code; no uncertainties.

## 8. What would settle the open questions

1. A transport calculation from the DFT Fermi surface, or quantum oscillations (needed for I-1).
2. Raw ρ(θ) and ρ(H) from one mounting with the rotation plane stated.
3. Hall data, Kohler analysis and MR on several crystals.
4. XMCD on a cleaved surface with O K edge, polarization correction and uncertainties.
5. Photon-energy-dependent ARPES with extracted dispersions and a kz-resolved overlay.
6. ρ(T) at 0 and 0.1 T on the MR crystal.

Item 1 is the smallest set for the Critical finding; the alternative is to remove the clause.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Curie temperature | established |
| B-02: easy plane | established |
| C-02: sum-rule moments | established in part |
| C-03: SOC from the orbital ratio | established in part |
| D-01: negative in-plane low-field MR | established in part |
| D-02: quadratic out-of-plane MR | established in part |
| D-03: 41% in plane | established |
| D-04: 28% out of plane | established |
| E-02: twofold ADMR | established |
| F-01: crossing at K | established |
| F-03: sixfold Fermi surface | established in part |
| F-04: agreement of contours | established in part |
| F-05: agreement of dispersions | established in part |
| G-01: magnetic anisotropy and transport | established in part |
| G-02: link to kagome electronic structure | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | structure type | 1 | Partially Supported | Cosmetic | High |
| A-02 | no twinning or second phase | 1 | Partially Supported | Minor | Medium |
| A-03 | RRR | 1 | Supported | none | High |
| A-04 | size of the downturn | 1 | Contradicted | Minor | High |
| A-05 | residual Sn | 1 | Partially Supported | Minor | Medium |
| A-06 | heat capacity | 1 | Cannot Evaluate | Minor | High |
| B-01 | Curie temperature | 1 | Supported | none | High |
| B-02 | easy plane | 1 | Supported | none | High |
| B-03 | saturation moment | 1 | Supported | none | High |
| B-04 | H∥c saturation | 1 | Contradicted | Minor | High |
| C-01 | origin of XAS multiplets | 2 | Unsupported | Major | Medium |
| C-02 | sum-rule moments | 2 | Partially Supported | Major | High |
| C-03 | SOC from the orbital ratio | 2 | Partially Supported | Major | Medium |
| C-04 | XMCD against magnetization | 1 | Contradicted | Major | High |
| C-05 | 0.3 T and 300 K data | 1 | Cannot Evaluate | Minor | High |
| D-01 | negative in-plane low-field MR | 2 | Partially Supported | Major | High |
| D-02 | quadratic out-of-plane MR | 2 | Partially Supported | Major | Medium |
| D-03 | 41% in plane | 2 | Supported | none | High |
| D-04 | 28% out of plane | 2 | Supported | none | High |
| D-05 | 50 and 100 K | 1 | Partially Supported | Minor | High |
| D-06 | mechanism below saturation | 2 | Unsupported | Minor | Medium |
| D-07 | excluding disorder | 2 | Unsupported | Major | Medium |
| D-08 | linear MR from Dirac states | 3 | Unsupported | Major | Medium |
| D-09 | linear to 45° | 1 | Supported | none | Medium |
| D-10 | what Ref. 15 supports | 2 | Partially Supported | Major | High |
| E-01 | rotation axis | 1 | Contradicted | Minor | High |
| E-02 | twofold ADMR | 2 | Supported | none | Medium |
| E-03 | ADMR against field sweeps | 2 | Contradicted | Major | Medium |
| E-04 | origin of the twofold term | 1 | Contradicted | Minor | High |
| E-05 | symmetry of the fourfold term | 2 | Contradicted | Minor | High |
| E-06 | sixfold term | 2 | Unsupported | Minor | High |
| E-07 | meaning of A0 | 1 | Contradicted | Minor | High |
| E-08 | fourfold precedents | 1 | Partially Supported | Minor | Medium |
| E-09 | 50 K sign change | 2 | Supported | none | High |
| F-01 | crossing at K | 1 | Supported | none | Medium |
| F-02 | VHS at M | 1 | Unsupported | Minor | Medium |
| F-03 | sixfold Fermi surface | 2 | Partially Supported | Major | Medium |
| F-04 | agreement of contours | 2 | Partially Supported | Major | Medium |
| F-05 | agreement of dispersions | 2 | Partially Supported | Major | Medium |
| F-06 | band bottom | 2 | Partially Supported | Minor | Medium |
| F-07 | bulk origin | 2 | Unsupported | Major | Medium |
| G-01 | magnetic anisotropy and transport | 2 | Partially Supported | Major | Medium |
| G-02 | link to kagome electronic structure | 3 | Unsupported | Critical | High |
| G-03 | SOC in bands | 2 | Unsupported | Minor | Medium |
| G-04 | novelty of ARPES | 2 | Supported | none | Low |
| G-05 | prior ARPES | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Deb et al., Anomalous magnetotransport in a non-collinear correlated kagome ferromagnet MgMn6Sn6 (2026) | full_text | confirmed |
| C-002 | Pal et al., Ferromagnetic resonance spectroscopy on the kagome magnet MgMn6Sn6, Appl. Magn. Reson. 56, 1507 (2025) | full_text | confirmed |
| C-003 | Yin et al., Quantum-limit Chern topological magnetism in TbMn6Sn6, Nature 583, 533 (2020) | full_text | confirmed |
| C-004 | Gu et al., Robust kagome electronic structure in the topological quantum magnets XMn6Sn6, Phys. Rev. B 105, 155108 (2022) | full_text | confirmed |
| C-005 | Low et al., Anisotropic nonsaturating magnetoresistance observed in HoMn6Ge6, Phys. Rev. B 109, 195104 (2024) | full_text | confirmed |
| C-006 | Ghosh et al., Extremely large and angle-dependent magnetoresistance in kagome Dirac semimetal RFe6Sn6, J. Alloys Compd. 1040, 183506 (2025) | full_text | confirmed |
| C-007 | Lee et al., Interplay between magnetism and band topology in the kagome magnets RMn6Sn6, Phys. Rev. B 108, 045132 (2023) | full_text | corrected |
| C-008 | Li et al., Field-linear anomalous Hall effect in Mn3Sn, Nat. Commun. 14, 1642 (2023) | full_text | confirmed |
| C-009 | Xiang et al., Twofold symmetry of c-axis resistivity in CsV3Sb5, Nat. Commun. 12, 6727 (2021) | full_text | confirmed |
| C-010 | Zhang et al., Spin waves and orbital contribution to ferromagnetism in a topological metal, Nat. Commun. 15, 8905 (2024) | full_text | confirmed |
| C-011 | Abrikosov, Quantum linear magnetoresistance, Europhys. Lett. 49, 789 (2000) | abstract | confirmed |
| C-012 | Abrikosov, Quantum magnetoresistance, Phys. Rev. B 58, 2788 (1998) | abstract | confirmed |
| C-013 | Song et al., In-plane anisotropic magnetoresistance and planar Hall effect in Mn3Ga, Appl. Phys. Lett. 125, 102403 (2024) | abstract | confirmed |
| C-014 | Yang, Chang, Parkin, Large planar Hall effect in bismuth thin films, Phys. Rev. Research 2, 022029 (2020) | abstract | confirmed |
| C-015 | Edmonds et al., Surface effects in Mn L3,2 x-ray absorption spectra from (Ga,Mn)As, Appl. Phys. Lett. 84, 4065 (2004) | abstract | confirmed |
| C-016 | Khoury et al., SOC-induced charge-transport anisotropy in Sm3ZrBi5, Adv. Mater. 36, 2404553 (2024) | abstract | confirmed |
| C-017 | Pokharel et al., Highly anisotropic magnetism in the vanadium-based kagome metal TbV6Sn6, Phys. Rev. Materials 6, 104202 (2022) | full_text | confirmed |
| C-018 | Goering, X-ray magnetic circular dichroism sum rule correction for the light transition metals, Philos. Mag. 85, 2895 (2005) | abstract | confirmed |
| C-019 | Biswas et al., Tuning magnetic ground states of RMn6Sn6 (R = Lu, Mg) kagome metals by dimensionality reduction, Phys. Rev. Materials 9, 104205 (2025) | abstract | confirmed |
| C-020 | Edmonds et al., Ferromagnetic moment and antiferromagnetic coupling in (Ga,Mn)As thin films, Phys. Rev. B 71, 064418 (2005) | abstract | confirmed |
| C-021 | Ma et al., Anomalous Hall effect in kagome ferromagnet MgMn6Sn6 single crystal, Chin. Phys. B 35, 027302 (2026) | none | unverified |
| C-022 | Chen et al., Experimental confirmation of the x-ray magnetic circular dichroism sum rules for iron and cobalt, Phys. Rev. Lett. 75, 152 (1995) | abstract | confirmed |
| C-023 | Damascelli, Hussain, Shen, Angle-resolved photoemission studies of the cuprate superconductors, Rev. Mod. Phys. 75, 473 (2003) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary material (refinement, Figs. S3–S7) was not available: not in the arXiv files; the APS supplemental page returned 403.
- The published version was not opened.
- Ref. [21] was not read. Refs. [23], [33], [37], [41], [43], [45] and several outside sources were read as abstracts only; most full texts were read as preprints.
- Values from plots were digitized by the reviewer from the PDF; uncertainties are reading estimates.
- No raw data were available.
- Surface oxidation, carrier density and the missing polarization correction are assumptions or hypotheses, marked as such where used.
