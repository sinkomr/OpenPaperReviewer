# Review of "Epitaxial stabilization of magnetic GdAuSb/LaAuSb superlattices"

| | |
|---|---|
| Paper | arXiv:2603.06500v1 |
| Notices on the paper | none found on the arXiv abstract page (2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports MBE growth of GdAuSb films and GdAuSb/LaAuSb superlattices on sapphire, their electronic structure, and two resistivity anomalies in a superlattice, read as tuned magnetic exchange. Epitaxial growth of doubled-cell GdAuSb and of periodic superlattices is well supported. The quantitative and interpretive layer is much weaker. The most important reason: the superlattice period is given as 6.33 nm, while the paper's own XRD satellites and STEM layer labels give about 13 nm, and the transport sample on which the magnetic argument rests has no structural characterization. The rigid 0.9 eV band shift, the −2 eV topological crossing and the exchange-range estimates also do not hold as written.

**In plain language.** The authors made thin layered crystals containing gadolinium, a magnetic element, and the layering is real. The layers appear to be about twice as thick as one number in the text says. The explanation of how the magnetism changes when layers are separated rests on a single sample and on estimates that do not work.

## 2. What the paper establishes

- An epitaxial gadolinium film with the doubled, Au–Au dimerized cell along c (A-01, A-02, A-05, A-07), with thickness fringes (A-06) and very narrow rocking-curve cores (A-09). To this review's knowledge from Ref. [10] and one search, it had not been made before (A-03).
- Periodic superlattices with XRD satellites to second order and flat layers in STEM (C-01).
- A Gd 4f peak near 9 eV and qualitatively similar valence bands near EF (B-03, B-01, B-04).
- A magnetic transition near 18 K in the GdAuSb film seen in resistivity and magnetization (D-02, D-03), and metallic LaAuSb (D-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The superlattice period is about twice the stated value (C-02)

Satellite spacings of 0.68° at 0004 and 0006 in Fig. 3a give Λ = 0.15406/(cos θ·Δ(2θ)) = 13.2 and 13.5 nm; a 6.33 nm period would need 1.42°. Fig. 3c itself labels 6.2 nm + 6.5 nm. The nominal 6.66 nm (8 + 8 formula units) is therefore also about half of what was grown, unless "formula unit" means two. This matters for the transport sample: its quoted 2.52 nm spacer is the nominal value and was not measured. Resolution: correct Λ, simulate the pattern, and measure the transport sample.

![Fig. 3a and 3c of the paper](figures/fig3_period.png)

*Compare the satellite spacing in (a) and the layer labels in (c) with the stated 6.33 nm. From Fig. 3 of Strohbeen et al., arXiv:2603.06500v1; panel (b) removed, panels rescaled.*

#### I-2: Interface sharpness and mixing are stated beyond the images (C-03, C-06)

"Atomically precise" and "minimal chemical intermixing" rest on LAADF images without spectroscopy. Layers are flat and distinct, but an averaged profile of Fig. 3c changes level over roughly 1 nm at each interface (this review's estimate from the published image). EELS or EDS profiles would decide it. Epitaxial, coherent multilayers stand.

#### I-3: The rigid band shift is not established (B-02)

The 0.9 eV figure rests on two hand-placed guide lines 0.8 eV apart. The angle-integrated spectra of Fig. 2a show feature differences of both signs, at most 0.5 eV; cross-correlation over 0–4 eV peaks at zero shift. Different photon energies limit this test, so the shift is not excluded for individual bands.

#### I-4: The −2 eV feature is not the crossing predicted in the cited work (B-09)

Ref. [10] places the LaAuSb bulk Dirac cone about 0.1 eV below EF along Γ–A [C-001], and Ref. [11] repeats that it is near EF [C-002]. The paper assigns the "expected" crossing to −2 eV in a Γ–M cut.

#### I-5: Two resistivity features are not yet two tunable magnetic transitions (D-04, E-01, E-05, F-01, B-11, E-03, E-04)

One m = 6, n = 2 superlattice, with no XRD, STEM or magnetometry shown, has dρ/dT maxima near 6 and 18 K; the GdAuSb film also has a step near 6 K. Finite layer thickness, La/Gd mixing and strain are not excluded, and no spacer series exists. The supporting estimates fail: "15.7 %" is 1/2.52² with no defined reference distance (E-04); the 1/R² law for cylindrical Fermi surfaces applies across the cylinder, whereas the layers are separated along its axis, by the calipering rule in [C-003] (read as abstract; the directional argument is this review's derivation); and GdAuSb was not shown to have a cylindrical Fermi surface (B-11). Hence control of magnetic or topological order is not demonstrated (F-01). A series in spacer thickness with magnetometry would resolve it.

## 4. Minor and cosmetic points

- The in-plane relation of GdAuSb to sapphire is not shown (no pole figure, φ scan or RHEED pattern); the STEM lattice, narrow rocking curve and Ref. [11] still support epitaxy (A-01, Supported).
- GdAuSb "does not exist in bulk" should read "was not obtained" (A-04).
- The expected c = 16.18 Å omits the reported Sm point and states no fit variable (A-08).
- Narrow rocking-curve cores do not by themselves show minimal mosaic spread (A-10).
- LaAuSb bands do disperse with kz in places (B-05); 0.1 Å⁻¹ is 0.54 π/c, not 0.27 π/c, and A is plotted at about 2π/c (B-06).
- No broadened calculation is shown for the "excellent agreement" (B-07); the surface-state attribution is unconfirmed, as stated (B-08); the guide lines differ by 0.8, not 0.9 eV (B-10).
- Interface sharpness is compared without a measure (C-04); Gd-rich lines are not chemically identified (C-05).
- TN values lack uncertainties and fit details (D-05); normalization does not remove interface scattering (D-07).
- exp(−ik·r) does not decay (E-02).
- LaAuSb magnetism is not measured (F-02); Ref. [11] is a film study, not single crystals (F-03, cosmetic); Refs. [6]–[8] concern rock-salt monopnictides (F-04).
- Outside the claim list: Refs. [1] and [9] are duplicates; "GaAuSb" (p. 6); the high-temperature magnetization is not Curie–Weiss like (Methods, Topic 4).

## 6. References

[10] and [11] support the background facts but not the −2 eV assignment or "single crystals". [12] supports the difficulty of sharp interfaces at high temperature; [16] could not be judged from its abstract. [17] gives 1/R² for cylindrical regions, not the interlayer use made of it. [5]–[8] support the Weyl statement only in part.

## 7. Methods

Sound: flux calibration by RBS, monochromated XRD, fringes, direct imaging, two probes of the film transition. Gaps: in-plane XRD, superlattice metrology and chemistry, like-for-like ARPES, substrate subtraction, fit details, sample replication, and no data statement.

## 8. What would settle the open questions

Smallest set for the main problems: (1) XRD simulation of the imaged superlattice and XRD/STEM of the transport sample; (2) spacer-thickness series with magnetometry. Then: EELS/EDS interface profiles; GdAuSb pole figure; matched-energy ARPES with GdAuSb DFT; symmetry labels for the calculated crossings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Epitaxial stabilization | established |
| A-02: YPtAs-type structure | established |
| B-01: Similar near-EF bands | established |
| B-02: Rigid band shift | established in part |
| B-03: Gd 4f at ~9 eV | established |
| C-01: Sharp XRD superlattice fringes | established |
| C-03: Atomically precise interfaces | established in part |
| D-02: Single Néel transition in film | established |
| D-04: Two transitions in superlattices | established in part |
| F-01: Platform for control of order | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epitaxial stabilization | 2 | Supported | none | Medium |
| A-02 | YPtAs-type structure | 2 | Supported | none | Medium |
| A-03 | No previous synthesis | 1 | Supported | none | Medium |
| A-04 | Does not exist in bulk | 1 | Partially Supported | Minor | High |
| A-05 | No secondary phases | 1 | Supported | none | Medium |
| A-06 | Film thickness | 1 | Supported | none | Medium |
| A-07 | c-axis parameter | 1 | Supported | none | High |
| A-08 | Expected c from extrapolation | 2 | Partially Supported | Minor | High |
| A-09 | Rocking widths | 1 | Supported | none | Medium |
| A-10 | Minimal mosaic spread | 2 | Partially Supported | Minor | Medium |
| B-01 | Similar near-EF bands | 2 | Supported | none | Medium |
| B-02 | Rigid band shift | 2 | Partially Supported | Major | Medium |
| B-03 | Gd 4f at 9 eV | 1 | Supported | none | High |
| B-04 | No 4f hybridization expected | 1 | Supported | none | Medium |
| B-05 | Quasi-2D LaAuSb bands | 2 | Partially Supported | Minor | Medium |
| B-06 | kz broadening in zone units | 1 | Contradicted | Minor | High |
| B-07 | Agreement with broadened DFT | 2 | Unsupported | Minor | Medium |
| B-08 | Surface state | 2 | Unsupported | Minor | Medium |
| B-09 | Dirac crossing near −2 eV | 2 | Contradicted | Major | High |
| B-10 | Size of the shift | 1 | Partially Supported | Minor | Medium |
| B-11 | GdAuSb cylindrical Fermi surface | 2 | Unsupported | Major | Medium |
| C-01 | XRD superlattice fringes | 1 | Supported | none | High |
| C-02 | Superlattice period | 2 | Contradicted | Major | High |
| C-03 | Atomically precise interfaces | 2 | Partially Supported | Major | Medium |
| C-04 | Sharper than earlier Heusler superlattices | 2 | Partially Supported | Minor | Medium |
| C-05 | Gd build-up at stacking fault | 2 | Unsupported | Minor | Medium |
| C-06 | Minimal intermixing | 2 | Unsupported | Major | Medium |
| C-07 | Relaxed smooth buffer | 1 | Supported | none | Low |
| D-01 | LaAuSb resistivity | 1 | Supported | none | High |
| D-02 | Single Néel transition in thick film | 1 | Supported | none | Medium |
| D-03 | Antiferromagnetic transition in M(T) | 1 | Supported | none | Medium |
| D-04 | Two transitions in superlattices | 2 | Partially Supported | Major | Medium |
| D-05 | Transition temperatures | 2 | Partially Supported | Minor | Medium |
| D-06 | Asymmetry not from superlattice | 1 | Supported | none | Medium |
| D-07 | Normalization removes interface scattering | 1 | Unsupported | Minor | High |
| E-01 | TN2 as suppressed interlayer order | 2 | Unsupported | Major | Medium |
| E-02 | Exponential 4f decay | 1 | Contradicted | Minor | High |
| E-03 | Slow 1/R² falloff across the spacer | 2 | Unsupported | Major | Medium |
| E-04 | 15.7 % of interaction strength | 2 | Unsupported | Major | High |
| E-05 | Suppression of global order | 2 | Unsupported | Major | Medium |
| F-01 | Platform for control of order | 2 | Partially Supported | Major | Medium |
| F-02 | Essential ingredients | 2 | Partially Supported | Minor | Medium |
| F-03 | Single crystals in Ref. 11 | 1 | Contradicted | Cosmetic | High |
| F-04 | Weyl semimetals within this family | 1 | Partially Supported | Minor | Medium |
| F-05 | Alloy formation limits | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | E. M. Seibel et al., Gold-gold bonding: The key to stabilizing the 19-electron ternary phases LnAuSb, J. Am. Chem. Soc. 137, 1282 (2015) | full_text | confirmed |
| C-002 | P. J. Strohbeen et al., Electronically enhanced layer buckling and Au-Au dimerization in epitaxial LaAuSb films, Phys. Rev. Materials 3, 024201 (2019) | full_text | confirmed |
| C-003 | L. M. Roth, H. J. Zeiger, T. A. Kaplan, Generalization of the Ruderman-Kittel-Kasuya-Yosida interaction for nonspherical Fermi surfaces, Phys. Rev. 149, 519 (1966) | abstract | confirmed |
| C-004 | P. F. Miceli, C. J. Palmstrøm, X-ray scattering from rotational disorder in epitaxial films: An unconventional mosaic crystal, Phys. Rev. B 51, 5506 (1995) | abstract | confirmed |
| C-005 | T. L. Brown-Heft et al., Epitaxial Heusler superlattice Co2MnAl/Fe2MnAl with perpendicular magnetic anisotropy and termination-dependent half-metallicity, Phys. Rev. Materials 2, 034402 (2018) | full_text | confirmed |
| C-006 | F. B. Mancoff et al., Growth and characterization of epitaxial NiMnSb/PtMnSb C1b Heusler alloy superlattices, J. Mater. Res. 14, 1560 (1999) | abstract | confirmed |
| C-007 | D. Du et al., Tunable polar distortions and magnetism in GdxLa1-xPtSb epitaxial films, Phys. Rev. Mater. 8, 104413 (2024) | full_text | confirmed |
| C-008 | K. Manna et al., Heusler, Weyl and Berry, Nat. Rev. Mater. 3, 244 (2018) | full_text | confirmed |
| C-009 | X. Duan et al., Tunable electronic structure and topological properties of LnPn, Commun. Phys. 1, 71 (2018) | full_text | confirmed |
| C-010 | Y. Kushnirenko et al., Rare-earth monopnictides: Family of antiferromagnets hosting magnetic Fermi arcs, Phys. Rev. B 106, 115112 (2022) | full_text | confirmed |
| C-011 | D. Q. Ho et al., Emerging nontrivial topology in ultrathin films of rare-earth pnictides, ACS Nano 17, 20991 (2023) | abstract | confirmed |
| C-012 | R. D. Shannon, Revised effective ionic radii and systematic studies of interatomic distances in halides and chalcogenides, Acta Cryst. A 32, 751 (1976) | none | unverified |

## Appendix C: Limits of this review

- [10], [11], [12] and several others were read as arXiv versions; [17], Miceli and Palmstrøm, [16] and [7] as abstracts only (no open copy found). The directional RKKY argument (E-03) is this review's derivation.
- Shannon radii (C-012) were recalled, not opened; they enter one illustrative fit only.
- [14] (binding-energy table) and [1], [3], [4], [13]–[15], [18]–[20] were not read.
- Values from figures were read or digitized from the published PDF images; no raw data were available. The paper refers to no supplementary material.
- Checklist items P-14 to P-16 are unverified judgement.
