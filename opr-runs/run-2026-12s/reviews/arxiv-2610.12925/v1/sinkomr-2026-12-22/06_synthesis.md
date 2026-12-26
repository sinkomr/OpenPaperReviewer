# Review of "Symmetry-Enforced Topology and Van Hove Saddle Points in Hexagonal TiAs"

| | |
|---|---|
| Paper | arXiv:2610.12925v1 |
| Notices on the paper | none found on https://arxiv.org/abs/2610.12925 |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports hexagonal TiAs crystals, a Raman study, ARPES, DFT and magnetotransport, and claims topological indices, a Van Hove saddle point seen near -0.5 eV, and uncompensated hole-dominated transport. The crystals, the four Raman modes and a Ti 3d metallic band structure with zone-boundary degeneracies stand. The main headline claims about transport, the topological indicator and the experimental saddle point do not. The most important reason is that the transport numbers are mutually incompatible: the fitted carrier densities and mobilities give a Hall resistivity of the wrong sign and several hundred per cent magnetoresistance, against a measured negative slope and 13 %, and the plotted angular magnetoresistance is about 60 times the zero-field resistance.

**In plain language.** The authors grew crystals of titanium arsenide and measured them. The crystal structure and vibrations look as expected. Several of the more striking statements about how electrons behave in it are not supported by the paper's own figures. In particular, the electrical measurements disagree with each other.

## 2. What the paper establishes

- Hexagonal TiAs single crystals grown by iodine vapour transport, with XRD, Laue and lattice parameters in good order (A-01, A-04, A-05, A-06).
- The four Raman-active modes, with frequencies close to DFPT and no imaginary phonons (B-01, B-02).
- A sixfold multisheet Fermi surface in ARPES, photon-energy dependence indicating bulk states, and kz modulation at depth (C-01, C-02, C-08).
- A calculated Ti 3d-dominated band structure, a DOS maximum near -0.50 eV and an in-plane saddle there (D-06, E-03, E-01).
- A smooth metallic R(T) and a near-quadratic MR of about 13 % at 9 T and 2 K (F-01, F-07).

## 3. Main problems

### 3.1 Critical

#### I-1: The transport analysis contradicts the measured curves (F-11, F-13, F-12, F-14)

Fig. 6c,d give a negative ρxy slope for H∥c. Eq. (2) with the 2 K values of Fig. 6e,f (ne 7.67e21, nh 8.13e21 cm-3; μe 2340, μh 2440 cm2/Vs) gives +0.07 μΩ cm at 9 T, against about -3 measured, and MR of about 460 % against 13 %. The stated 6 % density imbalance therefore neither makes transport hole-dominated nor explains the small MR; the data point to mobilities of a few hundred cm2/Vs (estimate for equal densities). The sentence assigning electrons and holes to field directions rests on a sign change the figure does not show. Resolution: the fit overlaid on ρxx(B) and ρxy(B), with geometry and sign convention.

#### I-2: The angular magnetoresistance, its size and its origin (F-05, F-04, F-03)

R(2 K) is 0.19 Ω and the MR 13 %, so angle-dependent changes should be at most a few hundredths of an ohm; Fig. 5 shows 11.5 Ω. Fig. 6a gives only 10 to 13 % between H∥I and H⊥I. A twofold dependence on rotating from parallel to perpendicular field is expected in ordinary metals, so it does not identify open orbits. Resolution: define the plotted quantity, give raw R(θ) and R(0 T) on the same crystal, and test open orbits with a second rotation plane and a Boltzmann calculation.

#### I-3: The symmetry indicator is wrongly normalized (D-01, D-02, D-03)

The quoted parity counts are of states, for which the indicator is one quarter of the sum of (n+ - n-) [C-003], or half that of pairs [C-001]. They give 19, so Z4 = 3 (or 1), not 2. Z4 = 2 would in any case mean ν0 = 0, whereas the corrected odd value agrees with the paper's ν0 = 1. The parity product for the 108-band set is odd, but the paper also says no isolated filled set exists along Γ-A, so an index of that set is not a bulk invariant of the metal [C-004]. The irreducible representations behind the compatibility statement are not shown.

#### I-4: The experimental saddle point and contour pinch-off are not shown (C-03, E-05, C-04, C-05, C-06, E-04)

The arrow marking the extremum in Fig. 3b sits near -0.67 eV, not -0.5 eV, over a region with no traceable flat band. No dispersions are extracted, the photon-energy series shows no persistent extremum, and the constant-energy maps show no pinch-off. The calculated saddle does imply a contour reconnection, so the Lifshitz statement holds in part, for the calculation only (E-05, Major). The cut was taken at 130 eV, not at the kz = π/c (160 eV) where the calculated point lies. Resolution: EDC/MDC fits through the calculated point in two directions.

#### I-5: The quasi-two-dimensional Fermi cylinders (C-07)

The paper's own calculation gives different Fermi surfaces at kz = 0 and π/c and shifts of 0.14-0.60 eV for bands crossing EF, and the text invokes corrugated open orbits. The 0 eV map in Fig. 3f shows arcs that follow the sampling boundary, not sheets along kz. Resolution: MDC positions at EF against kz.

### 3.2 Major

#### I-6: Degeneracy and saddle point protection stated too widely (D-04, E-01, E-02)

With spin-orbit coupling, P63/mmc protects fourfold states at A, L and along A-L, not over the whole kz = π/c face [C-002]; a numerical check in this review agrees. The saddle point, described as along Γ-K at π/c, would lie on A-H, where the degeneracy is twofold. Along kz the plotted bands cross with finite slope, so the point is an in-plane saddle, not shown to be a smooth 3D critical point (the branch minima lie about 15 meV lower).

#### I-7: Calculation and ARPES compared without a common variable (C-10, C-11)

Fig. 4c,d compare two kz values at EF; they are matched to a binding-energy series at one photon energy. The apex shift is quoted from theory with no measured values.

#### I-8: Hall angle dependence (F-09, F-08)

The 0° and 90° slopes are both negative, contrary to the stated sign reversal; only 45° and 60° are positive. A sizeable signal at H∥I and a non-monotonic angle dependence are unexplained.

#### I-9: Composition and overall framing (A-02, G-01)

EDS gives 48.4:51.6, so stoichiometry is not shown. The platform conclusion holds only for the crystals, Raman modes and calculated band structure.

## 4. Minor and cosmetic points

- A-03: priority of growth cannot be judged.
- A-07: core-level shifts are asserted without reference values; As 3d appears several eV high (unverified reference [C-007]).
- B-03: 87 % Ti for E2g(2) conflicts with 48 % for the orthogonal E2g(1).
- B-04: mean deviation is 4.0, not 4.2 cm-1.
- B-05: E1g parallel-channel data do not follow the tensor form.
- B-06: resonant Raman intensities do not mirror experiment; a band gap is invoked for a metal.
- B-07: extra Raman features assigned without test.
- C-09: V0 = 5 eV is not determined in the paper.
- C-12: broadened spectral function not compared on common axes.
- D-05: the A-point node is not the lowest crossing.
- D-07: band inversion not identified.
- E-06, E-07: the -47 meV point is not shown; the no-instability explanation is untested.
- F-02: RRR of 1.8 is low.
- F-06: coherent orbits not demonstrated.
- F-10: nonlinearity up to 100 K not visible.
- Fig. 2 caption letters do not match the panels; A1g appears as 274 and 276 cm-1; Fig. 6e density axis reads cm-1; Fig. 6a calls H∥I transverse in the caption.
- Methods name SSRF for ARPES while affiliations and acknowledgements also name SOLARIS; the role of each is not stated.

## 6. References

[15] supports the indicator concept, not the normalization or value used. [17] reports Dirac points and does not support a fourfold face. [11] could be read only as a preprint, which gives no two-carrier formula. [35] supports a similar size of Raman deviation in another material. Refs. [14], [21], [26] and [42]-[46] were not opened.

## 7. Methods

Structural characterization and phonon symmetry analysis are sound. Transport lacks geometry, sample identity and a shown fit, and its panels disagree. ARPES lacks extracted dispersions, a stated smoothing and a V0 determination. The parity counts are given, which allowed the indicator to be recomputed. There is no data or code statement.

## 8. What would settle the open questions

1. (Critical set) Raw ρxx(B), ρxy(B) and R(θ) with geometry for one crystal, symmetrized, with the two-carrier fit overlaid (I-1, I-2).
2. (Critical set) Recomputed indicator with irreps and a statement of the band set (I-3).
3. (Critical set) EDC/MDC dispersions through the calculated saddle at the matching photon energy, V0 fit, and Fermi crossings against kz (I-4, I-5).
4. SOC bands along A-H and L-H; gradients at the saddle (I-6).
5. Calibrated composition analysis (I-9).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Crystal growth | established |
| A-02: Stoichiometry | established in part |
| B-01: Four Raman modes | established |
| C-03: Band extremum at -0.5 eV | not established |
| C-07: Quasi-2D sheets at EF | contradicted |
| D-01: Z4 = 2 | contradicted |
| D-02: Strong index | established in part |
| D-03: Symmetry-enforced semimetal | not established |
| D-04: Fourfold zone-boundary plane | established in part |
| E-01: 3D saddle point | established in part |
| E-05: Lifshitz transition | established in part |
| F-03: Pronounced twofold AMR | established in part |
| F-05: Open-orbit origin | not established |
| F-09: Orientation-dependent Hall | established in part |
| F-11: Hole-dominated transport | contradicted |
| F-13: Absence of XMR | contradicted |
| G-01: Platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal growth | 2 | Supported | none | High |
| A-02 | Stoichiometry | 2 | Partially Supported | Major | Medium |
| A-03 | Priority of growth | 2 | Cannot Evaluate | Minor | Low |
| A-04 | Phase purity | 1 | Supported | none | Medium |
| A-05 | Lattice parameters | 1 | Supported | none | High |
| A-06 | Single crystallinity | 1 | Supported | none | High |
| A-07 | Core-level shifts | 1 | Unsupported | Minor | Low |
| B-01 | Four Raman modes | 1 | Supported | none | High |
| B-02 | Dynamical stability | 1 | Supported | none | High |
| B-03 | Eigenvector weights | 1 | Contradicted | Minor | Medium |
| B-04 | Mean deviation | 1 | Contradicted | Cosmetic | High |
| B-05 | Polarization selection rules | 2 | Partially Supported | Minor | Medium |
| B-06 | Resonant Raman intensities | 2 | Contradicted | Minor | High |
| B-07 | Extra Raman features | 2 | Unsupported | Minor | Medium |
| C-01 | Sixfold multisheet Fermi surface | 1 | Supported | none | Medium |
| C-02 | Bulk origin | 1 | Supported | none | Medium |
| C-03 | Band extremum at -0.5 eV | 2 | Unsupported | Critical | Medium |
| C-04 | Direction contrast | 2 | Unsupported | Major | Medium |
| C-05 | Persistence across photon energy | 2 | Unsupported | Major | Medium |
| C-06 | Contour reconfiguration | 2 | Unsupported | Major | Medium |
| C-07 | Quasi-2D sheets at EF | 2 | Contradicted | Critical | Medium |
| C-08 | kz modulation at depth | 1 | Supported | none | Medium |
| C-09 | Inner potential | 2 | Unsupported | Minor | Medium |
| C-10 | Apex shift reproduced | 2 | Unsupported | Major | Medium |
| C-11 | Hexagon-to-star agreement | 2 | Unsupported | Major | Medium |
| C-12 | Broadened spectral function | 2 | Unsupported | Minor | Medium |
| D-01 | Z4 = 2 | 2 | Contradicted | Critical | High |
| D-02 | Strong index | 2 | Partially Supported | Major | Medium |
| D-03 | Symmetry-enforced semimetal | 2 | Cannot Evaluate | Major | Low |
| D-04 | Fourfold zone-boundary plane | 2 | Partially Supported | Major | High |
| D-05 | Node at A | 1 | Partially Supported | Minor | High |
| D-06 | Ti 3d dominance | 1 | Supported | none | High |
| D-07 | Band inversion | 2 | Unsupported | Minor | Medium |
| E-01 | 3D saddle point | 2 | Partially Supported | Major | Medium |
| E-02 | Screw protection of the saddle | 2 | Contradicted | Major | Medium |
| E-03 | DOS peak | 1 | Supported | none | Medium |
| E-04 | Saddle explains ARPES | 2 | Unsupported | Major | Medium |
| E-05 | Lifshitz transition | 2 | Partially Supported | Major | Medium |
| E-06 | Saddle near K | 2 | Cannot Evaluate | Minor | Low |
| E-07 | No instability | 2 | Unsupported | Minor | Medium |
| F-01 | Metallic resistance | 1 | Supported | none | Medium |
| F-02 | High RRR | 1 | Contradicted | Minor | High |
| F-03 | Pronounced twofold AMR | 1 | Partially Supported | Major | Medium |
| F-04 | AMR amplitude | 1 | Contradicted | Major | High |
| F-05 | Open-orbit origin | 2 | Unsupported | Critical | Medium |
| F-06 | Orbit breakdown above 150 K | 1 | Unsupported | Minor | Medium |
| F-07 | Transverse MR | 1 | Supported | none | High |
| F-08 | Hall sign reversal | 1 | Contradicted | Major | High |
| F-09 | Orientation-dependent Hall | 1 | Partially Supported | Major | Medium |
| F-10 | Nonlinearity to 100 K | 1 | Unsupported | Minor | Medium |
| F-11 | Hole-dominated transport | 2 | Contradicted | Critical | High |
| F-12 | Fitted mobilities | 2 | Contradicted | Major | High |
| F-13 | Absence of XMR | 2 | Contradicted | Critical | High |
| F-14 | Carriers by direction | 2 | Contradicted | Major | High |
| G-01 | Platform | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Z. Song, T. Zhang, Z. Fang, C. Fang, Quantitative mappings between symmetry and topology in solids, arXiv 2017; Nat. Commun. 9, 3530 (2018) | full_text | confirmed |
| C-002 | Y. Yanase, K. Shiozaki, Möbius topological superconductivity in UPt3 (2017) | full_text | corrected |
| C-003 | E. Khalaf, H. C. Po, A. Vishwanath, H. Watanabe, Symmetry indicators and anomalous surface states of topological crystalline insulators (2017) | full_text | confirmed |
| C-004 | H. C. Po, A. Vishwanath, H. Watanabe, Symmetry-based indicators of band topology in the 230 space groups, Nat. Commun. 8, 50 (2017) | full_text | confirmed |
| C-005 | J. Zhang, Y.-H. Chan, C.-K. Chiu, M. G. Vergniory, L. M. Schoop, A. P. Schnyder, Topological band crossings in hexagonal materials (2018) | full_text | confirmed |
| C-006 | Extremely large magnetoresistance and chiral anomaly in the nodal-line semimetal ZrAs2 (2025) | full_text | confirmed |
| C-007 | NIST X-ray Photoelectron Spectroscopy Database, As 3d entries for elemental arsenic | none | unverified |
| C-008 | S. M. Young et al., Dirac semimetal in three dimensions, Phys. Rev. Lett. 108, 140405 (2012) | full_text | confirmed |
| C-009 | Z. Muhammad et al., Chiral Phonons and Giant Anisotropic Photoresponse in Quasi-1D van der Waals Semiconductor ZrSnS3 (2026) | full_text | confirmed |
| C-010 | A. Damascelli, Z. Hussain, Z.-X. Shen, Angle-resolved photoemission studies of the cuprate superconductors, Rev. Mod. Phys. 75, 473 (2003) | metadata | unverified |
| C-011 | M. N. Ali et al., Large, non-saturating magnetoresistance in WTe2, Nature 514, 205 (2014) | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data, supplement or code exists to check; values were read from figures at 300 dpi or more.
- NIST XPS and other XPS reference pages were blocked; C-007 and C-010 are unverified.
- Refs. [14], [21], [26], [42]-[46] were not opened.
- The degeneracy check is a representation calculation made for this review, not a DFT run.
- The Raman angle data were compared by eye, not refitted.
