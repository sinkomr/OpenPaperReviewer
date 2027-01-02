# Review of "Imaging Quantum Well States of Dirac Electrons in Exfoliated 3D Topological Insulators"

| | |
|---|---|
| Paper | arXiv:2511.19581v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports exfoliated (Bi0.1Sb0.9)2Te3 flakes, a Raman thickness indicator, and room-temperature tunnelling spectra of 3-10 QL flakes with peaks read as quantum-well states (QWS) of Dirac electrons, analysed by a phase accumulation model and compared with DFT. The flakes, step heights and thickness-dependent peaks are shown, and the peak energies are consistent with quantum confinement. The published dispersion is not: its slope is at least three times smaller than the same peak energies give when analysed together, it is assigned to Γ-L although confinement along the stacking axis probes Γ-Z, and so the claimed agreement with DFT is not established. The states are described in the paper itself as bulk valence-band states, not Dirac surface states.

**In plain language.** The authors peeled very thin flakes of a special material and saw ripples in its electrical response that change with thickness. That is the expected sign of electrons trapped between the two faces of a thin sheet. The energy-momentum relation the paper derives from the ripples, and its agreement with computer calculations, do not follow from the data as analysed.

## 2. What the paper establishes

- Dry transfer gave flakes from about 3 to 96 nm, measured by AFM (A-02); XRD shows c-axis oriented parent crystals (A-05).
- An atomically resolved, Te-terminated surface area exists on a 10 QL flake (A-06), with spectra continuous across two point defects (F-01). STM step heights document 3-10 QL terraces.
- Raman modes are seen at the expected positions, with an A1g shift in the thinnest flakes (B-02, B-03).
- Room-temperature STS shows thickness-dependent QWS (C-01, C-04), as in earlier low-temperature STS of epitaxial films (G-06) [C-003, C-004]. Raw spectra and a zero level are not given, so the contrast of the 0.1 eV oscillations at 8-10 QL cannot be checked against thermal broadening [C-002].
- Calculated slab subbands approach the bulk bands (E-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The dispersion and phase-accumulation analysis do not stand as presented (D-02, D-03, D-04, D-05)

Thickness quantizes momentum along c, that is Γ-Z; L in this zone is about 83 degrees from c (calculation from the zone definition in [C-001] and lattice constants a = 0.426, c = 3.04 nm). The paper states Γ-L throughout and compares with a band along Γ-L. The 14 points of Fig. 5f give a slope of 0.108 ± 0.059 eV nm (1 sigma, R^2 = 0.22). This scatter comes largely from pairing states two at a time: one linear fit of all 32 energies of Fig. 5c under the paper's Eq. 2 gives an rms residual of 0.04-0.06 eV and a slope of 0.44-0.52 eV nm (calculation by this review). So the phase-accumulation picture largely holds (D-02), but the published velocity of 1.6x10^5 m/s does not (D-04), and no calculated velocity along Γ-Z is quoted for comparison (D-03, D-05). The paper calls Fig. 5f qualitative but still uses it to claim agreement with DFT. To resolve it: a global fit of all states to one E(k) along Γ-Z, overlaid on the calculated band.

### 3.2 Major

#### I-2: Agreement with DFT fails for thin flakes as labelled (D-07)

Across the 32 states in Fig. 5c the rms difference is 0.17 eV and the maximum 0.39 eV (rms 0.27 eV for 3-5 QL, 0.05 eV for 9-10 QL). Renumbering the calculated states by one for 3-6 QL would reduce the 3-5 QL differences to about 0.1 eV, but the paper does not say the top state is missing. Resolve with an overlay, a stated assignment and alignment.

#### I-3: "Dirac electrons" (C-02)

The paper calls the states bulk-derived and in the valence band; no Dirac-state signature is measured. What remains is quantization of bulk valence states.

#### I-4: Defect insensitivity does not show Dirac origin (F-02)

Extended bulk subbands, and also instrumental features, are insensitive to a surface point defect. The observation stands; the inference does not.

#### I-5: Clean ultrathin flakes (A-01)

One atomically resolved 10 QL area is shown (a 3 QL image is said to be in the unavailable supplement); ambient AFM and Raman preceded transfer; no yield or surface chemistry.

#### I-6: Raman thickness identification (B-01)

One series, no uncertainties; adjacent ratios mostly differ by a few percent against an estimated noise of order 10%.

## 4. Minor and cosmetic points

- The particle-in-a-box curves are empirical: per-curve offsets -0.20 to -0.01 eV, implied masses about 0.08 to 0.28 m0, and even spacing at 10 QL (D-01).
- AFM resolution as the cause of 3 QL multiples is not shown (A-03); no colour chart behind ±2 nm (A-04).
- Annealing "no change" (A-07) and Eg shift (B-04) lack data; the "linear" ratio is curved (B-05).
- The 11 QL disappearance rests on an unavailable supplement (C-05); the Bi-doping test likewise (E-02).
- Klein tunnelling is not what makes thickness QWS rare, and they are not rare (C-03); resolution does not explain the missing peaks (C-06).
- δk = 0.2 nm^-1 applies only to one-layer pairs (D-06); spacings agree only roughly (D-08).
- 1 QL PDOS peak disagrees with Fig. 6a (E-03); van der Waals attribution from charge plots (E-04); protection wording (F-03); no step-edge data (F-04).
- Priority (G-01), substrate independence (G-02), thickness methodology (G-03), scalability (G-04), reference [45] (G-05).
- Reference [59] is a magnetism paper cited for WSxM [C-009]. "Conduction-band" on p. 11 should presumably be valence band. Fig. 1 caption (toluene) and Sec. 2 (anneal) differ on PC removal. "Thinner than 10 QLs" against data at 10 QL.

## 6. References

[43], [44] support the existence of valence-band QWS in epitaxial films [C-003, C-004]. [45] concerns bulk crystals, not films [C-005]. [82] writes the box formula but argues for tight binding in oxides [C-006]. [19] (abstract only) concerns MoS2 [C-007]. [46] supports its sentence [C-008]. [59] is unrelated to its sentence [C-009].

## 7. Methods

Dry glovebox transfer with marker relocation, atomic-resolution imaging and a spatial line test are sound elements. Gaps: unreported spectrum processing and settings, no spectroscopic control, no replication counts, per-index and pairwise fitting, wrong comparison direction, no stated theory alignment.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) E(k) along Γ-Z from a single global fit; (2) its overlay on the DFT Γ-Z band. Then: an overlay of all measured and calculated energies with a stated state assignment and alignment; raw 8-10 QL spectra with zero level and modulation, and a thick-crystal control with the same tip; repeated flakes per thickness; the supplement, including 11 QL; low-temperature spectra.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: atomically clean ultrathin flakes | established in part |
| B-01: Raman identifies thickness | established in part |
| C-01: STS reveals QWS | established |
| C-02: QWS of Dirac electrons | established in part (bulk states only) |
| D-02: PAM captures the QWS | established in part |
| D-03: dispersion extracted, agrees with DFT | contradicted |
| D-07: energies agree with DFT | established in part (9-10 QL as labelled) |
| F-02: defect robustness confirms Dirac origin | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Atomically clean ultrathin flakes | 2 | Partially Supported | Major | Medium |
| A-02 | Flake thickness range from AFM | 1 | Supported | none | High |
| A-03 | AFM resolution as cause of 3 QL multiples | 1 | Unsupported | Minor | Medium |
| A-04 | Optical colour chart | 1 | Partially Supported | Minor | Medium |
| A-05 | Crystal quality from XRD | 1 | Supported | none | High |
| A-06 | Te-terminated surface, atomic resolution | 1 | Supported | none | Medium |
| A-07 | Annealing cleans without altering properties | 1 | Unsupported | Minor | Medium |
| B-01 | Raman intensity identifies thickness | 2 | Partially Supported | Major | Medium |
| B-02 | Mode assignment | 1 | Supported | none | Medium |
| B-03 | A1g red shift in thin flakes | 1 | Supported | none | Medium |
| B-04 | Eg blue shift and lattice contraction | 1 | Unsupported | Minor | Medium |
| B-05 | Linear ratio for 3-15 nm | 1 | Partially Supported | Minor | High |
| C-01 | QWS resolved by STS in flakes | 2 | Supported | none | Medium |
| C-02 | The states are QWS of Dirac electrons | 2 | Partially Supported | Major | High |
| C-03 | Rarely observed because of Klein tunnelling | 2 | Unsupported | Minor | High |
| C-04 | Peak number and spacing follow thickness | 2 | Supported | none | High |
| C-05 | QWS vanish at 11 QL | 2 | Cannot Evaluate | Minor | Medium |
| C-06 | Resolution limits the number of peaks | 1 | Unsupported | Minor | Medium |
| D-01 | Particle-in-a-box fit of QWS energies | 2 | Partially Supported | Minor | High |
| D-02 | PAM captures the QWS | 2 | Partially Supported | Major | Medium |
| D-03 | Dispersion extracted along Γ-L | 2 | Contradicted | Critical | High |
| D-04 | Group velocity 1.6e5 m/s | 2 | Contradicted | Major | High |
| D-05 | Velocity agreement validates PAM | 2 | Contradicted | Major | High |
| D-06 | Wave-vector uncertainty 0.2 nm^-1 | 1 | Partially Supported | Minor | High |
| D-07 | Agreement of QWS energies with DFT | 2 | Partially Supported | Major | High |
| D-08 | Agreement of level spacings with theory | 1 | Partially Supported | Minor | Medium |
| E-01 | Thicker slabs approach bulk bands | 1 | Supported | none | Medium |
| E-02 | Bi doping negligible near band edges | 1 | Cannot Evaluate | Minor | Medium |
| E-03 | PDOS sharpens and shifts with thickness | 1 | Partially Supported | Minor | Medium |
| E-04 | Interlayer coupling predominantly van der Waals | 1 | Unsupported | Minor | Medium |
| F-01 | Spectra unchanged across two defects | 1 | Supported | none | Medium |
| F-02 | Defect robustness confirms Dirac confinement | 2 | Partially Supported | Major | High |
| F-03 | Consistent with topological protection | 2 | Unsupported | Minor | High |
| F-04 | No edge states at step edges | 1 | Cannot Evaluate | Minor | Medium |
| G-01 | First STM/STS evidence in exfoliated flakes | 2 | Cannot Evaluate | Minor | Low |
| G-02 | Independent of strain and substrate | 2 | Partially Supported | Minor | Medium |
| G-03 | Reliable thickness methodology | 1 | Partially Supported | Minor | Medium |
| G-04 | Scalable platform | 2 | Unsupported | Minor | High |
| G-05 | Prior STM work on epitaxial TI films | 1 | Partially Supported | Minor | High |
| G-06 | Consistency with epitaxial-film reports | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | W. Zhang, R. Yu, H.-J. Zhang, X. Dai and Z. Fang, First Principles Studies on 3-Dimentional Strong Topological Insulators: Bi2Te3, Bi2Se3 and Sb2Te3, arXiv:1003.5082 (2010) | full_text | confirmed |
| C-002 | C. R. Ast, B. Jäck, J. Senkpiel, M. Eltschka, M. Etzkorn, J. Ankerhold and K. Kern, The energy resolution function of a tunnel junction, arXiv:1510.08449 (2015) | full_text | confirmed |
| C-003 | Y. Jiang et al., Fermi-Level Tuning of Epitaxial Sb2Te3 Thin Films on Graphene by Regulating Intrinsic Defects and Substrate Transfer Doping, Phys. Rev. Lett. 108, 066809 (2012) | full_text | confirmed |
| C-004 | C.-L. Song et al., Probing Dirac Fermion Dynamics in Topological Insulator Bi2Se3 Films with the Scanning Tunneling Microscope, Phys. Rev. Lett. 114, 176602 (2015) | full_text | confirmed |
| C-005 | Z. Alpichshev et al., STM Imaging of Electronic Waves on the Surface of Bi2Te3: Topologically Protected Surface States and Hexagonal Warping Effects, Phys. Rev. Lett. 104, 016401 (2010) | full_text | confirmed |
| C-006 | Z. Zhong, Q. Zhang and K. Held, Quantum confinement in perovskite oxide heterostructures: Tight binding instead of a nearly free electron picture, Phys. Rev. B 88, 125401 (2013) | full_text | confirmed |
| C-007 | Z. Wang et al., Real-space detection and manipulation of two-dimensional quantum well states in few-layer MoS2, Phys. Rev. B 105, L081404 (2022) | abstract | confirmed |
| C-008 | C. Chen et al., Robustness of topological order and formation of quantum well states in topological insulators exposed to ambient environment, Proc. Natl. Acad. Sci. 109, 3694 (2012) | full_text | confirmed |
| C-009 | Q. L. He et al., Exchange-biasing topological charges by antiferromagnetism, Nat. Commun. 9, 2767 (2018) | abstract | confirmed |

## Appendix C: Limits of this review

The supplementary material was not available. Raw data are on request only and were not requested. Values were read from plotted figures (about ±0.02 eV); the global fit of the peak energies is this review's own and takes the paper's peak indices as given. Sources C-001 to C-006 and C-008 were read as preprints; C-007 and C-009 as abstracts. References on the phase accumulation method ([29], [52], [53]), [42], [81] and most background references were not opened. No human has checked this review.
